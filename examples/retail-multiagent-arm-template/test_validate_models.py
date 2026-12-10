import unittest

from validate_models import check_model


class ModelPreflightTests(unittest.TestCase):
    def setUp(self):
        self.catalog = [{"model": {
            "name": "example-model", "version": "1",
            "lifecycleStatus": "GenerallyAvailable",
            "skus": [{"name": "GlobalStandard"}],
        }}]
        self.usage = [{
            "name": {"value": "OpenAI.GlobalStandard.example-model"},
            "limit": 20, "currentValue": 10,
        }]

    def check(self, capacity=10):
        check_model(self.catalog, self.usage, "example-model", "1", "GlobalStandard", capacity)

    def test_available_capacity_includes_existing_usage(self):
        self.check()
        with self.assertRaisesRegex(ValueError, "only 10"):
            self.check(11)

    def test_deprecated_preview_or_missing_versions_are_rejected(self):
        for status in ("Deprecated", "Retired", "Preview", None):
            with self.subTest(status=status):
                self.catalog[0]["model"]["lifecycleStatus"] = status
                with self.assertRaisesRegex(ValueError, "generally available"):
                    self.check()

    def test_missing_quota_is_not_treated_as_unlimited(self):
        self.usage.clear()
        with self.assertRaisesRegex(ValueError, "unknown"):
            self.check()

    def test_unsupported_sku_is_rejected(self):
        self.catalog[0]["model"]["skus"] = [{"name": "Standard"}]
        with self.assertRaisesRegex(ValueError, "generally available"):
            self.check()


if __name__ == "__main__":
    unittest.main()
