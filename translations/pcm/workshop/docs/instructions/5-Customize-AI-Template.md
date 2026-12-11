# 5. Make Template Your Own

[!TIP]
> **BY THE TIME YOU FINISH THIS MODULE, YOU GO FIT:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Set baseline

Use the initialized [Start with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) repository from the earlier modules. Write down the template revision, AZD version, selected environment, model deployment, and sample questions wey dey work before you change anything.

The sample na chat application wey agent dey run. E **no** go turn to retail system wey get two agents just because you set environment variables or save extra instruction files. Extra agents, tool handlers, routing, authorization, and data access need application code.

Check the instructions and tools of the agent wey don deploy for Foundry. Test one question about fact, one question wey need retrieval, and one question wey sample data no fit answer. Check citations against the real source documents; no just assume say fluent answer dey correct.

## 5.2 Customize knowledge retrieval

The template support file-based retrieval and optional Azure AI Search integration. Follow the [current AI Search guide](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) for indexing and tool configuration.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

To enable the service na only one part of retrieval. Before you upload your own data:

1. Make sure say you get permission to use the documents, and remove sensitive information.
2. Choose embedding model wey your region support, then set the compatible version, deployment type, and vector dimensions.
3. Create/and fill the index using the process wey sample don document.
4. Set the agent retrieval tool make e use that index.
5. Test retrieval, citations, authorization, and wetin go happen when no relevant document dey.

No switch from `text-embedding-3-small` to another embedding model without checking dimensions and rebuilding/or reindexing vectors if e need am. Name like `retail-products` no mean say e be implemented catalog or access-control policy.

## 5.3 Tracing and monitoring

Follow the [sample observability guide](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Make sure say the Application Insights resource and connection wey dem need don already dey; if you dey change infrastructure settings, use `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Send test request, then check the Container App application logs and the agent tracing view for Foundry. Check latency, tool calls, errors, and how the request connect with the trace. No assume say telemetry don connect just because deployment succeed.

Leave `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` disabled unless you don check consent, redaction, retention, and access controls properly. Traces fit contain sensitive tool arguments or document content, even when ordinary application logs look harmless.

## 5.4 Agent evaluation

The evaluation starting point for the sample na now [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), no be `evals/` directory. From the sample root, use Python environment wey meet the requirements wey dem document:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Before you run am, complete the [evaluation prerequisites](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). The tests dey load configuration from the `.azure/<environment>/.env`we recommend; make sure say na the environment wey you intend to use dem don select. Important inputs include:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, using the format wey the current sample require (the version wey dem review dey use `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, as the judge-model deployment

Check the tests to understand evaluator choice, thresholds, required roles, and model costs. Run wey complete no automatically mean say e pass the quality gate; check scores, failed/or errored cases, and the Foundry results wey dem link.

### Separate AZD evaluations extension

The Python test wey dey above na **workflow wey belong to this sample**. The optional `azure.ai.evaluations` extension na another workflow, with its own `evals/azure.eval.yaml` configuration. Dem install am separately; e no dey inside the generally available `microsoft.foundry` 1.0 bundle:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

For full setup of the extension, see [evaluation workflows and migration](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). Since agents extension beta.22, no use the `azd ai agent eval` commands wey dem don remove. Installing the evaluations extension no turn the sample Python tests into something else or automatically create evaluation configuration.

For separate **GA hosted-agent exercise**, use empty folder wey dey outside this workshop sample, then follow the [Foundry local-to-cloud walkthrough](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). E use AZD 1.37.0+, the `microsoft.foundry` bundle, Python 3.13+, and current uv. You go inspect `azure.yaml`, test locally with Agent Inspector, deploy source for remote Foundry build, and generate/and review dataset and rubric before you configure `azd ai eval init --name quality`. No replace this sample tests or assume say installing the bundle go change the way e dey hosted.

## 5.5 AI red teaming and continuous evaluation

The current sample get [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Finish the prerequisites and check the target wey dem intend and the costs before you run am:

```bash
pytest tests/test_red_teaming.py -s
```

Use test deployment wey you get authorization to use, plus synthetic data. Check the attacks and results wey dem generate; this scan no prove say application secure or compliant.

The [observability guide](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) also explain continuous evaluation wey dem configure when container start. E dey evaluate real user interactions, no be generated test traffic, and evaluator support dey differ by region. If no interaction happen, no evaluation entries go show. Check the installed sample version and evaluator configuration; no assume say every deployment get the same defaults.

Authentication dey separate from evaluation. Follow the sample identity/and access setup wey dem document. No documented “basic auth fallback” dey wey you fit rely on to protect public endpoint.

## 5.6 Design exercise: customize retail

> [!WARNING]
> **Na design exercise, no be completed deployment**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Write short plan wey answer these points:

| Area | Decision and evidence to collect |
|------|----------------------------------|
| Agent responsibilities | Start with one agent, or explain why you need separate Shopper and Loyalty agents and routing logic |
| Data | Define synthetic catalog/and rewards dataset, plus who go own updates |
| Tools | Implement read-only handlers first; explain authorization and validation for any writes |
| Models | Choose model wey dey available/version/SKU combinations and check quota; no provision models wey you no go use |
| Retrieval | Define indexing, embedding dimensions, citations, and document-level access controls |
| Evaluation | Add expected-answer, unsupported-question, tool-use, and safety cases, with clear thresholds |
| Operations | Define telemetry, latency/error budgets, cost limits, and who go own cleanup |

Saving `custom-agents/shopper-agent-instructions.md` no make the sample load am. Find the application code wey create/and update the agent, connect your reviewed instructions there, then check the agent version wey result before testing. Instructions no fit give access to data or tools wey you never implement.

Make one change at a time, redeploy the components wey e affect, then run your baseline questions and evaluations again. Keep working revision make you compare am. For architecture ideas, see the [retail blueprint](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), wey no be complete retail application too.

> [!NOTE]
> **BY THE TIME YOU FINISH THIS LAB, YOU SUPPOSE GET**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Continue to [Teardown Infrastructure](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->