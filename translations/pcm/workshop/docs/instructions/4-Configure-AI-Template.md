# 4. Set up Template

> [!TIP]
> **By di end of dis module, you go fit:**

    - [ ] Explain the purpose and structure of `azure.yaml`
    - [ ] Distinguish application services, infrastructure parameters, and lifecycle hooks
    - [ ] Configure the selected environment using inputs supported by the template
    - [ ] **Lab 4:** Review a configuration change before provisioning it

---

## 1. Start wit di actual template

Open di [`azure.yaml` for Start wit AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/azure.yaml) inside di repository wey you initialize. Di upstream template fit change by itself, separate from dis workshop. Di following **excerpt** dem check am on November 4, 2026; e no replace di complete file:

```yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: azd-get-started-with-ai-agents
metadata:
  template: azd-get-started-with-ai-agents@2.5.0
requiredVersions:
  azd: ">=1.14.0"
services:
  api_and_frontend:
    project: ./src
    language: py
    host: containerapp
    docker:
      image: api_and_frontend
      remoteBuild: true
```

- `name` e identify di AZD project; `metadata.template` e record di template version.
- `requiredVersions.azd` na di minimum wey di template need, e no mean say make you stay on old CLI. Use current AZD release wey dem still support.
- `services` e define application deployment targets. Dis template deploys im Python API and frontend as one Container Apps service.
- `project` na relative to `azure.yaml`.
- `remoteBuild` e request remote container build. Your identity still need di required Azure permissions.

Di template Bicep files wey dey under `infra/`, no be di `services` list alone, declare resources like Microsoft Foundry, model deployments, storage, and optional AI Search.

## 2. Sabi how lifecycle hooks dey work

Check di `hooks` section and di scripts wey e reference before you run di template. Di version wey dem review get:

| Hook | Purpose | Important behavior |
|------|---------|--------------------|
| `preup` | Check template environment inputs before di `up` workflow | Shell scripts for different platforms fit stop di workflow if error happen |
| `postdeploy` | Run setup wey dey specific to di template after application deployment | Check `continueOnError` and di script output; deployment wey succeed no prove say every setup task succeed |

Dis version no **get** di older `postprovision` / `write_env` hook wey dem show for earlier workshop material. No copy hook references to scripts wey no dey again.

Hook keys choose lifecycle events; `posix` and `windows` choose platform implementations. `shell`, `run`, `interactive`, and `continueOnError` control how dem run. Dis na executable scripts wey use your permissions, so review dem just as you go review application code.

See di [AZD hooks documentation](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility) for di complete lifecycle.

## 3. Trace environment inputs enter infrastructure

Run dese commands from di sample repository wey you don initialize:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

Check `infra/main.parameters.json` to see which environment variables di template really dey use. If you set any random name with `azd env set` e no go automatically change any Azure resource.

Defaults wey dem review include:

| Input | Default / purpose |
|-------|-------------------|
| `AZURE_AI_AGENT_MODEL_NAME` | `gpt-5-mini` |
| `AZURE_AI_AGENT_MODEL_VERSION` | `2025-08-07` |
| `AZURE_AI_AGENT_DEPLOYMENT_SKU` | `GlobalStandard` |
| `AZURE_AI_AGENT_DEPLOYMENT_CAPACITY` | `80`; quota units depend on di model and deployment type |
| `AZURE_AI_EMBED_MODEL_NAME` | `text-embedding-3-small` |
| `AZURE_AI_EMBED_DIMENSIONS` | `1536` |
| `USE_APPLICATION_INSIGHTS` | `true` |
| `USE_AZURE_AI_SEARCH_SERVICE` | `false` |
| `ENABLE_AZURE_MONITOR_TRACING` | `false` |
| `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` | `false`; leave am off unless dem don review how dem go handle di data |

Dese na inputs for dis sample only, no be global AZD settings. Check di [documentation about model and region support](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support) and your subscription quota before you choose model, SKU, capacity, or location. No think say every capacity unit mean 1,000 tokens per minute.

To choose another chat model, update im compatible **name, version, format, SKU, and capacity together**, as e dey for di [sample customization guide](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md). If you change only di name, di version or deployment type fit no match.

## 4. Lab: enable optional search and tracing

> [!WARNING]
> **Dese settings fit add resources wey go cost money**

    Check the planned resources and current Azure prices first. Provisioning preview is not a cost estimator. Enabling search does not create your custom document index or ingest a product catalog automatically.

```bash
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd env set USE_APPLICATION_INSIGHTS true
azd env set ENABLE_AZURE_MONITOR_TRACING true

# Inspect the infrastructure changes and any configured preview hooks
azd provision --preview

# Apply the resource changes and deploy the application
azd up
```

Infrastructure changes need provisioning; `azd deploy` by itself only deploys application services. To set up search indexing and retrieval options wey dem support, follow di [AI Search guide](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md). To monitor am, follow di [observability guide](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md).

No enable prompt/and response content capture on real customer data without di required consent, access controls, retention policy, and redaction.

## 5. Resources wey already dey and CI/CD

To use Foundry project wey you already get, follow di sample [instructions for existing resources](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md#use-existing-resources). Setting `AZURE_EXISTING_AIPROJECT_RESOURCE_ID` changes di deployment path; for dat situation, di template no go create Application Insights or AI Search for you. Check dependencies, role assignments, and model deployments directly.

Di `pipeline.variables` section controls values wey go enter generated pipeline; e no be secret store and e no create Azure resources. Prefer managed identity for di app and OIDC for CI/CD. AZD environment files na plaintext, so no commit dem.

AZD fit import dotenv file wey dem prepare locally and trust:

```bash
azd env set --file .env
```

Check dat file before you import am, and no print environment files wey get secrets for shared terminals or CI logs.

## 6. Check wetin you understand

- Which `azure.yaml` service dey deploy di application?
- Which infrastructure parameter dey use each value wey you change?
- Which changes need provisioning instead of deployment alone?
- Di region and subscription wey you choose support di model and quota?
- All setup hooks succeed, and you fit verify how di deployed application dey behave?

Continue go [Customize a Template](5-Customize-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->