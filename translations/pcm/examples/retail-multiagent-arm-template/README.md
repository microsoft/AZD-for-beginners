# Retail Multi-Agent Infrastructure Scaffold

**Advanced architecture example — no be working multi-agent application.**

[Course home](../../README.md) ·
[Chapter 5](../../docs/chapter-05-multi-agent/README.md) ·
[Architecture blueprint](../retail-scenario.md)

## Wetin dis one dey deploy

Dis directory get ARM template, parameters, plus Bash deployment script.
E no get **`azure.yaml` or retail application source**.

| Resource | Wetin dey in place afta provisioning |
|---|---|
| Main Azure OpenAI account | `chat` deployment wey dey use `gpt-6.1-sol` version `2026-09-29`, `GlobalStandard` |
| Second OpenAI account (optional) | `inventory` deployment, model `gpt-5.4-mini` version `2026-03-17`, `GlobalStandard` |
| Account for embeddings (optional) | `embedding` deployment, `text-embedding-3-small` version `1`, `GlobalStandard`; no indexing pipeline |
| OpenAI account for grader | `grader` deployment, model `gpt-6.1-sol` version `2026-09-29`, `GlobalStandard`; no evaluator |
| AI Search | Service wey empty; no index or documents |
| Storage | E empty `documents` and `uploads` blob containers |
| Cosmos DB | Serverless account, `chathistory` database, `conversations` container wey dem partition according to `/userId`, TTL for item na 30 days |
| Container Apps | Router and frontend both dey run `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` for port 80 |
| Key Vault (optional) | Vault wey RBAC don enable, e empty; **no secrets or role assignments** |
| Application Insights / Log Analytics (optional) | Log collection for resources and environment; no custom app instrumentation, alerts, or dashboards |
| Document Intelligence | S0 account; no document processing workflow |

Legacy Bing Search v7 retire for August 11, 2025 and e **no provision**.
No replacement web-grounding integration dey.

**No include:** customer/inventory agents, router `/chat` API, frontend chat UI,
search schema or ingestion scripts, Azure Container Registry, private endpoints,
managed identities, RBAC assignments, automatic failover, Front Door, red-team
scanner, evaluation CLI, authentication, or CI/CD.

ARM success message just mean say resource don provision. E no mean say
application dey work well, secure, available, or ready for production.

## Wetin you need and costs

- Bash (Git Bash/WSL for Windows) and
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, available as `python3`, for read-only model lifecycle/SKU/quota
  preflight. E dey use Python standard library only.
- One subscription wey get permission to create all the resources wey dem list.
- Check whether **each model/version/SKU for each region wey you select** and
  quota for your subscription. The default settings na examples, no be guarantee.
  Consult [model availability](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Choose one dedicated resource group wey you fit delete after testing.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Default place dem: primary `eastus2`, secondary `westus3`, embeddings `francecentral`;
grader dey use primary region by default unless `graderLocation` dem provide am.
`--no-multi-region` e dey skip secondary and embeddings accounts; e no skip the
grader account.

Search go dey charge as e dey provision even if e empty. Container minimum replicas,
storage redundancy, Cosmos DB requests/storage, model tokens, Document Intelligence
calls, and log ingestion/storage fit add more charges. No **fixed or sure
monthly total** dey. Make you estimate exact SKUs for
[Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/) and
set budget before you deploy.

### Deployment modes

These settings na resource sizes, **no be production or SLA guarantees**:

| Mode | Chat / mini / embedding / grader capacity units | Router replicas | Frontend replicas | Search tier | Storage |
|---|---|---|---|---|---|
| minimal | 10 / 10 / 20 / 5 | 0–3 | 1–2 | basic, 1 replica | Standard_LRS |
| standard | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standard, 1 replica | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 replicas | Standard_GRS |

Model capacity units depend on model/SKU; no add dem up as universal TPM
guarantee. Premium no enable zone-redundant Container Apps: dat one need
extra network design. Basic Search fit support vector search, check
service limits; e no dey clash with vectors as e be.

`GlobalStandard` processing no dey limited to the account's region. If you get
data-residency requirements, choose one supported regional/data-zone SKU and update
both the deployment and its matching preflight checks before you use am.

## 🚀 Quick Deployment

First make you review `azuredeploy.json` and `azuredeploy.parameters.json`. The commands
below go **create billable Azure resources**; no be offline checks dem be.

From repository root:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

Di script dey use paths wey dey relative to im own directory, e dey check login/tools/arguments,
e no gree models wey no dey listed as generally available for their region/SKU, e dey check
total model capacity against quota wey dey available, e create resource group if
e no dey, e validate the deployment, provision am, and
e show outputs wey no be secret. No `jq`, data population, retrieval of secrets, or
setup for application after deployment no be something wey dem require or do am.

Use `--subscription "$SUBSCRIPTION_ID"` to target one subscription without changing
the shared Azure CLI defaults. To check the model without making changes, run
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Run its offline regression tests with
`python3 -m unittest discover -s . -p "test_*.py"`.

Default command-line values for script dey override corresponding values for the
parameters file. Edit parameters file for settings like secondary/tertiary
regions; use direct CLI deployment if you want arbitrary parameter overrides:

```bash
az group create --name retail-learning-rg --location eastus2
az deployment group create \
  --resource-group retail-learning-rg \
  --name retail-learning \
  --template-file azuredeploy.json \
  --parameters azuredeploy.parameters.json \
  --parameters projectName=retail environmentName=dev \
    deploymentMode=minimal enableMultiRegion=false
```

Provisioning fit take 15–45 minutes or pass, fit fail for regional quotas or
model lifecycle rules. No dey retry anyhow; first check operation wey fail.

## Configuration options

| Parameter | Default wey template get | Meaning |
|---|---|---|
| `projectName` | Must provide (`retail` for parameters file) | 3–10 small letters/digits |
| `location` | Location of resource group | Main region (`eastus2` for parameters file) |
| `secondaryLocation` | `westus3` | Region of mini model account |
| `tertiaryLocation` | `francecentral` | Region of embeddings account |
| `graderLocation` | Main region | Region of independent grader account |
| `environmentName` | `dev` | `dev`, `staging`, or `prod`; na the name only, e no turn hardening on or off |
| `deploymentMode` | `standard` | SKU/capacity choice |
| `enableMultiRegion` | `true` | Add secondary and embeddings accounts |
| `enableMonitoring` | `true` | Add Insights/workspace and collection of environment logs |
| `enableSecurity` | `true` | Create only an empty vault wey RBAC don enable |

Confusing `openAiApiVersion` parameter don comot: data-plane API version
no dey control ARM resource versions or model versions. Model name/version pairs
dey inside `variables.modelDeployments`; check dem along with deployment SKU.

## Check say e don provision

Use deployment name from script output or `az deployment group list`.
For direct deployment wey I mention above:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Expected: deployment state `Succeeded`. If e fail, check operation error
details. Just resource-list output no be reliable provisioning-state check.

Test the placeholder **root**, no be agent endpoint wey no dey:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Expected: HTTP 200 hello-world page, **no be chat response**. HTTP error no
mean say e verify finish well.

Make you test all four model deployments with **na synthetic inputs only** (wey cost money),
use di passwordless smoke checker. Di identity wey don sign in need inference
role like **Cognitive Services OpenAI User**, wey get scope for di new accounts or
dia dedicated group. Permission for management plane by itself no give model
inference. Di template no assign dat role for you.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Run am from this sample directory after one **multi-region** deployment. Di
single-region quick start purposely dey skip inventory and embeddings, so e
no fit pass this four-deployment check. Set `SUBSCRIPTION_ID` and `RG` as secret;
no commit dia values or deployment output.

Wetin dem expect: chat wey don complete/stock/grader checks wey get positive token usage and
two finite, nonzero embedding vectors wey get 1,536 dimensions. The inventory check dey use
one product wey dem make up and e verify im SKU. The checker dey use Entra wey no dey last long
tokens for memory, e no ever retrieve API keys, e no gree redirects, and e no
print endpoints, resource identifiers, model text, or embedding values.

Responses requests dey set `store: false`; dis no dey disable Azure wey dey apply
service logging or abuse-monitoring policies. Azure go receive synthetic test
requests, and `GlobalStandard` processing fit happen outside account region.
Reasoning tokens dey count toward output limit; incomplete response na
failed check, no be successful HTTP-only test. Dem na deployment smoke tests,
no be evidence say dem don implement agent, inventory integration, retrieval pipeline,
or cross-region failover.

## 🔧 After Deployment: Next Steps

Dis one na **development backlog**, no be finish work:

1. Make authenticated customer/inventory agents and di router contract.
2. Make di frontend and check if e configuration dey okay.
3. Make and put correct search index wit dimension/profile wey match your
   embedding model, and handle document wahala and updates.
4. Make registry and set image-pull identity/permissions.
5. Build and push real images. Change Container App ingress ports and probes make
   e match those images before you test; port 80 na for placeholders here.
6. Set secrets or managed identities and scoped data-plane roles. No make
   you refer imaginary secret names: dis template no create any application secrets.
7. Make instrumentations for apps, set alerts, test failure/recovery, and check
   results with correct ground truth and human review.

Check [architecture blueprint](../retail-scenario.md) for design boundaries.

## Troubleshooting and security boundaries

- **Model no dey available:** update di model/version/SKU and region together. Di script
  go stop before e create resources if dem no fit confirm lifecycle, SKU, or quota.
  Direct `az deployment` commands dey bypass di script model preflight.
- **Search regional capacity:** `InsufficientResourcesAvailable` fit happen even
  after ARM validation don succeed. Check di failed deployment operation; model
  quota checks no dey reserve Search capacity. Use approved region wey dem support
  or try again only after capacity change, and remove partial test resources.
- **Monitoring off:** di environment log destination na `none`, no be an
  invalid, empty Log Analytics configuration.
- **Na placeholders only:** `/chat`, agent evaluation, and file ingestion no dey exist.
- **Network/identity:** public endpoints and local authentication dey enabled.
  To only enable Key Vault RBAC no mean say e don create role assignments or identities.
- **Production:** add authentication, identities wey get limited scope, secret management,
  private networking where e make sense, availability design, and operational tests.
  Multi-region model accounts by demself no dey provide failover.

## Cleanup

No AZD project dey here; `azd down` no be the cleanup command.
After you don check say di group get only your learning resources:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Wetin you go see after deletion finish: `false`. Key Vault and Cognitive Services
soft-deleted resources fit still get names; if you want purge, you gots get correct permissions.
Make you check Cost Management for any delayed usage charges.

[Report an issue](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->