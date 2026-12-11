import os
import runpy
import subprocess
import sys
import textwrap
import unittest
from unittest.mock import Mock, patch

import main


class ProductApiTests(unittest.TestCase):
    def setUp(self):
        self.client = main.app.test_client()

    def test_catalog_and_detail(self):
        response = self.client.get('/products')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json), 5)
        self.assertEqual(self.client.get('/products/1').json, response.json[0])

    def test_missing_and_read_only_routes(self):
        for path in ('/products/999', '/products/not-an-id', '/missing'):
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 404)
                self.assertIn('error', response.json)
        self.assertEqual(self.client.post('/products', json={}).status_code, 405)

    def test_health_and_root(self):
        self.assertEqual(self.client.get('/').json['service'], 'Product Service')
        response = self.client.get('/health')
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json['timestamp'].endswith('+00:00'))

    def test_internal_error_does_not_disclose_details(self):
        with patch.dict(main.app.view_functions, {
            'get_products': Mock(side_effect=RuntimeError('private-details'))
        }):
            response = self.client.get('/products')
        self.assertEqual(response.status_code, 500)
        self.assertEqual(response.json, {'error': 'Internal server error'})

    def test_telemetry_is_opt_in_and_uses_supported_api(self):
        with patch('microsoft.opentelemetry.use_microsoft_opentelemetry') as configure:
            with patch.dict(os.environ, {'APPLICATIONINSIGHTS_CONNECTION_STRING': ''}):
                runpy.run_path(main.__file__, run_name='product_without_telemetry')
            configure.assert_not_called()
            with patch.dict(os.environ, {'APPLICATIONINSIGHTS_CONNECTION_STRING': 'test-only'}):
                runpy.run_path(main.__file__, run_name='product_with_telemetry')
            configure.assert_called_once_with(enable_azure_monitor=True,
                                              logger_name='product_with_telemetry')

    def test_enabled_distro_instruments_the_app_created_by_main(self):
        program = textwrap.dedent("""
            import os
            from unittest.mock import patch
            from microsoft.opentelemetry import use_microsoft_opentelemetry
            from opentelemetry.sdk.trace.export import SimpleSpanProcessor
            from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter
            from opentelemetry.trace import SpanKind

            exporter = InMemorySpanExporter()
            def configure_locally(**options):
                options.update(
                    enable_azure_monitor=False,
                    disable_metrics=True,
                    disable_logging=True,
                    span_processors=[SimpleSpanProcessor(exporter)],
                )
                use_microsoft_opentelemetry(**options)

            os.environ['APPLICATIONINSIGHTS_CONNECTION_STRING'] = 'test-only'
            # Keep the real distro/instrumentors, replacing only the export destination.
            with patch('microsoft.opentelemetry.use_microsoft_opentelemetry',
                       side_effect=configure_locally):
                import main
            response = main.app.test_client().get('/products/1')
            assert response.status_code == 200
            spans = exporter.get_finished_spans()
            assert any(span.kind == SpanKind.SERVER and '/products' in span.name
                       for span in spans), (
                'Expected a Flask SERVER span from the app created by main'
            )
        """)
        result = subprocess.run(
            [sys.executable, '-c', program],
            cwd=os.path.dirname(main.__file__),
            capture_output=True,
            text=True,
            timeout=90,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == '__main__':
    unittest.main()
