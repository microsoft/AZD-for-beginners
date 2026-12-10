const { test } = require('node:test');
const assert = require('node:assert/strict');
const { spawnSync } = require('node:child_process');

test('enabled SDK instruments incoming requests and outgoing dependencies', () => {
  const result = spawnSync(process.execPath, ['-e', `
    const assert = require('node:assert/strict');
    process.env.APPLICATIONINSIGHTS_STATSBEAT_DISABLED_ALL = 'true';
    process.env.APPLICATION_INSIGHTS_NO_STATSBEAT = 'true';
    const key = [8, 4, 4, 4, 12].map(length => '0'.repeat(length)).join('-');
    process.env.APPLICATIONINSIGHTS_CONNECTION_STRING =
      'InstrumentationKey=' + key + ';IngestionEndpoint=http://127.0.0.1:9/';
    process.env.PRODUCT_SERVICE_URL = 'http://127.0.0.1:1';
    const app = require('./app');
    const sdk = require('applicationinsights');
    const { createRequire } = require('node:module');
    const sdkRequire = createRequire(require.resolve('applicationinsights'));
    const monitorRequire = createRequire(sdkRequire.resolve('@azure/monitor-opentelemetry'));
    const exporters = monitorRequire('@azure/monitor-opentelemetry-exporter');
    const spans = [];
    // Capture exports locally while retaining the real SDK's instrumentation.
    exporters.AzureMonitorTraceExporter.prototype.export = (batch, callback) => {
      spans.push(...batch);
      callback({ code: 0 });
    };
    for (const name of ['AzureMonitorMetricExporter', 'AzureMonitorLogExporter']) {
      exporters[name].prototype.export = (batch, callback) => callback({ code: 0 });
    }
    (async () => {
      const server = app.listen(0, '127.0.0.1');
      await new Promise(resolve => server.once('listening', resolve));
      try {
        const base = 'http://127.0.0.1:' + server.address().port;
        const health = await fetch(base + '/health');
        await health.text();
        assert.equal(health.status, 200);
        const sensitive = await fetch(base +
          '/health?sig=test-sas-secret&X-Amz-Signature=test-aws-secret&X-Goog-Signature=test-gcs-secret&view=public');
        await sensitive.text();
        assert.equal(sensitive.status, 200);
        const unavailable = await fetch(base + '/api/products');
        await unavailable.text();
        assert.equal(unavailable.status, 503);
        await sdk.flushAzureMonitor();
        assert.ok(spans.some(span => span.kind === 1), 'Expected incoming SERVER spans');
        assert.ok(spans.some(span => span.kind === 2), 'Expected outgoing CLIENT spans');
        const querySpan = spans.find(span => span.kind === 1 &&
          String(span.attributes['url.query']).includes('view=public'));
        assert.ok(querySpan, 'Expected an incoming span retaining the non-sensitive query parameter');
        const attributes = JSON.stringify(querySpan.attributes);
        for (const secret of ['test-sas-secret', 'test-aws-secret', 'test-gcs-secret']) {
          assert.ok(!attributes.includes(secret), 'Incoming span must not expose ' + secret);
        }
        assert.ok(spans.some(serverSpan => serverSpan.kind === 1 &&
          spans.some(clientSpan => clientSpan.kind === 2 &&
            clientSpan.spanContext().traceId === serverSpan.spanContext().traceId)),
        'Expected a request and its dependency to share a trace ID');
      } finally {
        server.closeAllConnections();
        server.close();
        await sdk.shutdownAzureMonitor();
      }
    })().then(() => process.exit(0)).catch(error => {
      console.error(error);
      process.exit(1);
    });
  `], { cwd: __dirname, encoding: 'utf8', timeout: 60000 });
  assert.ifError(result.error);
  assert.equal(result.status, 0, result.stdout + result.stderr);
});
