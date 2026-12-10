# ప్రామాణీకరణ నమూనాలు మరియు నిర్వహిత గుర్తింపు

⏱️ **అంచనా సమయం**: చదవడానికి 45-60 నిమిషాలు; వ్యాయామాలను సమీకరించడానికి అదనపు సమయం కేటాయించండి | 💰 **ఖర్చుపై ప్రభావం**: గుర్తింపు/RBAC ఉచితం; అమలు చేసిన కంప్యూట్, నిల్వ, Key Vault సేవలకు ఛార్జీలు వర్తిస్తాయి | ⭐ **క్లిష్టత**: మధ్యస్థం

> సమీక్షించిన తేదీ `azd 1.37.2` (నవంబర్ 2026). ఈ పాఠంలో ఉన్నాయి **పూర్తిగా డౌన్‌లోడ్ చేసుకోగల `secure-app` టెంప్లేట్ కాదు**. సూచించిన ఫైళ్లను సృష్టించి, సరిపోలే మౌలిక సదుపాయాలను అందించి, అమలుకు ముందు ప్లేస్‌హోల్డర్‌లను భర్తీ చేయండి. సమీక్ష సమయంలో Azure వనరులు ఏవీ ఏర్పాటు చేయలేదు.

**📚 అభ్యాస మార్గం:**
- ← మునుపటి: [కాన్ఫిగరేషన్ నిర్వహణ](configuration.md) - పర్యావరణ వేరియబుల్స్ మరియు రహస్యాలను నిర్వహించడం
- 🎯 **మీరు ఇక్కడ ఉన్నారు**: ప్రామాణీకరణ & భద్రత (నిర్వహిత గుర్తింపు, Key Vault, సురక్షిత నమూనాలు)
- → తదుపరి: [మౌలిక సదుపాయాలు కోడ్‌గా](../chapter-04-infrastructure/README.md) - వనరులను ఏర్పాటు చేసి అమలు చేయడం
- 🏠 [కోర్సు హోమ్](../../README.md)

---

## మీరు ఏమి నేర్చుకుంటారు

ఈ పాఠాన్ని పూర్తి చేసిన తర్వాత, మీరు:
- Azure ప్రామాణీకరణ నమూనాలను అర్థం చేసుకుంటారు (కీలు, కనెక్షన్ స్ట్రింగ్‌లు, నిర్వహిత గుర్తింపు)
- అమలు చేస్తారు **నిర్వహిత గుర్తింపును** పాస్‌వర్డ్‌లేని ప్రామాణీకరణ కోసం
- రహస్యాలను భద్రపరుస్తారు **Azure Key Vault** ఏకీకరణ
- కాన్ఫిగర్ చేస్తారు **పాత్ర-ఆధారిత ప్రాప్యత నియంత్రణను (RBAC)** AZD అమలుల కోసం
- Container Apps మరియు Azure సేవల్లో భద్రతా ఉత్తమ పద్ధతులను అనుసరిస్తారు
- కీ-ఆధారిత ప్రామాణీకరణ నుంచి గుర్తింపు-ఆధారిత ప్రామాణీకరణకు మారతారు

## నిర్వహిత గుర్తింపు ఎందుకు ముఖ్యం

### సమస్య: సాంప్రదాయ ప్రామాణీకరణ

**నిర్వహిత గుర్తింపుకు ముందు:**
```javascript
// ❌ SECURITY RISK: Hardcoded secrets in code
const connectionString = "Server=mydb.database.windows.net;User=admin;Password=P@ssw0rd123";
const storageKey = "xK7mN9pQ2wR5tY8uI0oP3aS6dF1gH4jK...";
const cosmosKey = "C2x7B9n4M1p8Q5w3E6r0T2y5U8i1O4p7...";
```

**సమస్యలు:**
- 🔴 **బహిర్గతమైన రహస్యాలు** కోడ్, కాన్ఫిగరేషన్ ఫైళ్లు, పర్యావరణ వేరియబుల్స్‌లో
- 🔴 **ఆధారాల మార్పిడి** కోడ్ మార్పులు, మళ్లీ అమలు చేయడం అవసరం
- 🔴 **ఆడిట్ సమస్యలు** - ఎవరు దేనిని, ఎప్పుడు చూశారు?
- 🔴 **చెల్లాచెదురైన రహస్యాలు** - అనేక సిస్టమ్‌లలో చెల్లాచెదురుగా ఉన్న రహస్యాలు
- 🔴 **అనుసరణ ప్రమాదాలు** - భద్రతా ఆడిట్‌లలో విఫలమవుతుంది

### పరిష్కారం: నిర్వహిత గుర్తింపు

**నిర్వహిత గుర్తింపు తర్వాత:**
```javascript
// ✅ SECURE: No secrets in code
const credential = new DefaultAzureCredential();
const client = new BlobServiceClient(
  "https://mystorageaccount.blob.core.windows.net",
  credential  // Azure automatically handles authentication
);
```

**ప్రయోజనాలు:**
- ✅ **రహస్యాలేవీ ఉండవు** కోడ్ లేదా కాన్ఫిగరేషన్‌లో
- ✅ **ఆటోమేటిక్ మార్పిడి** - Azure దీన్ని నిర్వహిస్తుంది
- ✅ **పూర్తి ఆడిట్ ట్రయిల్** Microsoft Entra ID లాగ్‌లలో
- ✅ **కేంద్రీకృత భద్రత** - Azure Portalలో నిర్వహించండి
- ✅ **అనుసరణకు సిద్ధం** - భద్రతా ప్రమాణాలకు అనుగుణంగా ఉంటుంది

**ఉదాహరణ**: సాంప్రదాయ ప్రామాణీకరణ అంటే వేర్వేరు తలుపుల కోసం అనేక భౌతిక తాళంచెవులను వెంట తీసుకెళ్లడం లాంటిది. నిర్వహిత గుర్తింపు అంటే మీరు ఎవరో బట్టి ఆటోమేటిక్‌గా ప్రాప్యత ఇచ్చే భద్రతా బ్యాడ్జ్‌లాంటిది—పోగొట్టుకునే, నకలు చేసే లేదా మార్చే తాళంచెవుల అవసరం లేదు.

---

## ఆర్కిటెక్చర్ అవలోకనం

### నిర్వహిత గుర్తింపుతో ప్రామాణీకరణ ప్రవాహం

```mermaid
sequenceDiagram
    participant App as Your Application<br/>(Container App)
    participant MI as Managed Identity<br/>(Microsoft Entra ID)
    participant KV as Key Vault
    participant Storage as Azure Storage
    participant DB as Azure SQL
    
    App->>MI: Request access token<br/>(automatic)
    MI->>MI: Verify identity<br/>(no password needed)
    MI-->>App: Return token for requested audience<br/>(lifetime varies)
    
    App->>KV: Get secret<br/>(using token)
    KV->>KV: Check RBAC permissions
    KV-->>App: Return secret value
    
    App->>Storage: Upload blob<br/>(using token)
    Storage->>Storage: Check RBAC permissions
    Storage-->>App: Success
    
    App->>DB: Query data<br/>(using token)
    DB->>DB: Check SQL permissions
    DB-->>App: Return results
    
    Note over App,DB: Request a separate token for each service audience;<br/>SDK credentials handle caching and renewal
```

### నిర్వహిత గుర్తింపుల రకాలు

```mermaid
graph TB
    MI[Managed Identity]
    SystemAssigned[System-Assigned Identity]
    UserAssigned[User-Assigned Identity]
    
    MI --> SystemAssigned
    MI --> UserAssigned
    
    SystemAssigned --> SA1[Lifecycle tied to resource]
    SystemAssigned --> SA2[Automatic creation/deletion]
    SystemAssigned --> SA3[Best for single resource]
    
    UserAssigned --> UA1[Independent lifecycle]
    UserAssigned --> UA2[Manual creation/deletion]
    UserAssigned --> UA3[Shared across resources]
    
    style SystemAssigned fill:#2196F3,stroke:#1976D2,stroke-width:2px,color:#fff
    style UserAssigned fill:#4CAF50,stroke:#388E3C,stroke-width:2px,color:#fff
```

| లక్షణం | సిస్టమ్-కేటాయించినది | వినియోగదారు-కేటాయించినది |
|---------|----------------|---------------|
| **జీవితచక్రం** | వనరుతో అనుసంధానించబడుతుంది | స్వతంత్రం |
| **సృష్టి** | వనరుతో పాటు ఆటోమేటిక్‌గా | మాన్యువల్ సృష్టి |
| **తొలగింపు** | వనరుతో పాటు తొలగించబడుతుంది | వనరు తొలగించిన తర్వాత కూడా కొనసాగుతుంది |
| **భాగస్వామ్యం** | ఒక వనరుకు మాత్రమే | బహుళ వనరులకు |
| **వినియోగ సందర్భం** | సరళమైన సందర్భాలు | సంక్లిష్ట బహుళ-వనరుల సందర్భాలు |
| **టెంప్లేట్ ఎంపిక** | మౌలిక సదుపాయాల్లో నిర్వచించబడుతుంది | మౌలిక సదుపాయాల్లో నిర్వచించబడుతుంది |

---

## ముందస్తు అవసరాలు

### అవసరమైన సాధనాలు

మునుపటి పాఠాల నుంచి ఇవి ఇప్పటికే ఇన్‌స్టాల్ అయి ఉండాలి:

```bash
# Verify Azure Developer CLI
azd version
# ✅ Expected: azd version 1.0.0 or higher

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher
```

### Azure అవసరాలు

- సక్రియ Azure సబ్‌స్క్రిప్షన్
- ఈ పనులకు అనుమతులు:
  - నిర్వహిత గుర్తింపులను సృష్టించడం
  - RBAC పాత్రలను కేటాయించడం
  - Key Vault వనరులను సృష్టించడం
  - Container Appsను అమలు చేయడం

### అవసరమైన పరిజ్ఞానం

మీరు ఇవి పూర్తి చేసి ఉండాలి:
- [ఇన్‌స్టాలేషన్ మార్గదర్శి](../chapter-01-foundation/installation.md) - AZD సెటప్
- [AZD ప్రాథమికాంశాలు](../chapter-01-foundation/azd-basics.md) - ప్రధాన భావనలు
- [కాన్ఫిగరేషన్ నిర్వహణ](configuration.md) - పర్యావరణ వేరియబుల్స్

---

## పాఠం 1: ప్రామాణీకరణ నమూనాలను అర్థం చేసుకోవడం

### నమూనా 1: కనెక్షన్ స్ట్రింగ్‌లు (పాత పద్ధతి - నివారించండి)

**ఇది ఎలా పనిచేస్తుంది:**
```bash
# Connection string contains credentials
STORAGE_CONNECTION_STRING="DefaultEndpointsProtocol=https;AccountName=myaccount;AccountKey=xK7mN9pQ2wR5..."
COSMOS_CONNECTION_STRING="AccountEndpoint=https://myaccount.documents.azure.com:443/;AccountKey=C2x7..."
SQL_CONNECTION_STRING="Server=myserver.database.windows.net;User=admin;Password=P@ssw0rd..."
```

**సమస్యలు:**
- ❌ పర్యావరణ వేరియబుల్స్‌లో రహస్యాలు కనిపిస్తాయి
- ❌ అమలు సిస్టమ్‌లలో లాగ్ చేయబడతాయి
- ❌ మార్చడం కష్టం
- ❌ ప్రాప్యతకు సంబంధించిన ఆడిట్ ట్రయిల్ ఉండదు

**ఎప్పుడు ఉపయోగించాలి:** లక్ష్య సేవకు కీ-ఆధారిత ప్రామాణీకరణ అవసరమైనప్పుడు. మద్దతు ఉన్న చోట గుర్తింపు-ఆధారిత ప్రామాణీకరణకు ప్రాధాన్యత ఇవ్వండి; లేకపోతే కీలను సురక్షితంగా నిల్వ చేసి, ఉత్పత్తి పరిసరంతో సహా వాటిని మార్చండి.

---

### నమూనా 2: Key Vault సూచనలు (మెరుగైనది)

**ఇది ఎలా పనిచేస్తుంది:**
**పాక్షిక Bicep భాగాలు:** అవసరమైన వాల్ట్ ఫీల్డ్‌లు, Container App గుర్తింపు, అలాగే దాని `configuration.secrets` ఎంట్రీ ఇవ్వబడలేదు. `secretRef` Container App రహస్యానికి పేరు ఇస్తుంది; అది **സ്വయంగా** Key Vault URI కాదు. Key Vaultను ఉపయోగించడానికి, அந்தப் పేరున్న రహస్యాన్ని இதனுடன் నిర్వచించి `keyVaultUrl` అధికారమున్న `identity`.

```bicep
// Store secret in Key Vault
resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: 'mykv'
  properties: {
    enableRbacAuthorization: true
  }
}

// Reference in Container App
env: [
  {
    name: 'STORAGE_KEY'
    secretRef: 'storage-key'  // References Key Vault
  }
]
```

**ప్రయోజనాలు:**
- ✅ రహస్యాలు Key Vaultలో సురక్షితంగా నిల్వ చేయబడతాయి
- ✅ రహస్యాల నిర్వహణ కేంద్రీకృతమవుతుంది
- ✅ కోడ్ మార్పులు లేకుండా మార్చవచ్చు

**పరిమితులు:**
- ⚠️ ఇప్పటికీ కీలు లేదా/పాస్‌వర్డ్‌లను ఉపయోగిస్తున్నారు
- ⚠️ Key Vault ప్రాప్యతను నిర్వహించాలి

**ఎప్పుడు ఉపయోగించాలి:** కనెక్షన్ స్ట్రింగ్‌ల నుంచి నిర్వహిత గుర్తింపుకు మారే మధ్యంతర దశగా.

---

### నమూనా 3: నిర్వహిత గుర్తింపు (ఉత్తమ పద్ధతి)

**ఇది ఎలా పనిచేస్తుంది:**
**పాక్షిక Bicep:** గుర్తింపు బ్లాక్‌ను పూర్తి Container Appలో విలీనం చేసి, అందించండి `storageAccount` మరియు పాత్ర నిర్వచనాన్ని. పాత్ర కేటాయింపుకు నిర్ణీతమైనదీ అవసరం `name`.

```bicep
// Enable managed identity
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'myapp'
  identity: {
    type: 'SystemAssigned'  // Automatically creates identity
  }
}

// Grant permissions
resource roleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(storageAccount.id, containerApp.id, storageBlobDataContributorRole)
  scope: storageAccount
  properties: {
    roleDefinitionId: storageBlobDataContributorRole
    principalId: containerApp.identity.principalId
    principalType: 'ServicePrincipal'
  }
}
```

**అప్లికేషన్ కోడ్:**
```javascript
// No secrets needed!
const { DefaultAzureCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');

const credential = new DefaultAzureCredential();
const blobServiceClient = new BlobServiceClient(
  'https://mystorageaccount.blob.core.windows.net',
  credential
);
```

**ప్రయోజనాలు:**
- ✅ కోడ్‌లో రహస్యాలుండవు/కాన్ఫిగరేషన్‌లోనూ ఉండవు
- ✅ ఆధారాల ఆటోమేటిక్ మార్పిడి
- ✅ పూర్తి ఆడిట్ ట్రయిల్
- ✅ RBAC-ఆధారిత అనుమతులు
- ✅ అనుసరణకు సిద్ధం

**ఎప్పుడు ఉపయోగించాలి:** Microsoft Entra ప్రామాణీకరణకు మద్దతిచ్చే సేవలను యాక్సెస్ చేసే, Azureలో హోస్ట్ చేసిన అప్లికేషన్‌లకు ప్రాధాన్యత ఇవ్వండి.

---

### నమూనా 4: సర్వీస్ ప్రిన్సిపల్‌లు (CI/CD మరియు ఆటోమేషన్)

నిర్వహిత గుర్తింపు అత్యుత్తమ ప్రమాణం *Azure లోపల నడిచే వనరుల కోసం*. కానీ బయట నడిచే వాటి సంగతేంటి **Azure వెలుపల** బిల్డ్ ఏజెంట్‌పై నడిచే CI/CD పైప్‌లైన్, లేదా మీ ల్యాప్‌టాప్‌లోని ఇంటరాక్టివ్ లాగిన్ ఉపయోగించలేని స్క్రిప్ట్? అలాంటి సందర్భంలో **సర్వీస్ ప్రిన్సిపల్** ఉపయోగపడుతుంది: ఆటోమేటెడ్ ప్రక్రియ సైన్ ఇన్ చేయగలిగే, దాని స్వంత ఆధారాలున్న యంత్రేతర గుర్తింపు.

**ఇది ఎలా పనిచేస్తుంది:**

వనరుల సమూహానికి పరిమితమైన సర్వీస్ ప్రిన్సిపల్‌ను సృష్టించండి (కనిష్ఠ అనుమతులు):

```bash
az ad sp create-for-rbac \
  --name "myapp-cicd" \
  --role contributor \
  --scopes "/subscriptions/<sub-id>/resourceGroups/<rg-name>"
```

ఇది క్లయింట్ ID, క్లయింట్ సీక్రెట్, టెనెంట్ IDలను చూపిస్తుంది. వాటితో azd నాన్-ఇంటరాక్టివ్‌గా సైన్ ఇన్ చేయగలదు:

```bash
azd auth login \
  --client-id "<appId>" \
  --client-secret "<password>" \
  --tenant-id "<tenant>"
```

**ఫెడరేటెడ్ ఆధారాలకు (OIDC) రహస్యాల కంటే ప్రాధాన్యత ఇవ్వండి.** దీర్ఘకాలం చెల్లుబాటు అయ్యే క్లయింట్ సీక్రెట్‌కు బదులుగా, పైప్‌లైన్ స్వల్పకాలిక టోకెన్‌ను మార్పిడి చేసుకునేలా ఫెడరేటెడ్ ఆధారాన్ని కాన్ఫిగర్ చేయండి—లీక్ కావడానికి లేదా మార్చడానికి రహస్యం ఉండదు:

```bash
azd auth login \
  --client-id "<appId>" \
  --federated-credential-provider "github" \
  --tenant-id "<tenant>"
```

> `azd pipeline config` ఇది మీ తరఫున ఆటోమేటిక్‌గా సెటప్ చేస్తుంది. CI/CD మార్గదర్శకాలను [అధ్యాయం 8లో](../chapter-08-production/production-ai-practices.md).

**ప్రయోజనాలు:**
- ✅ Azure వెలుపల పనిచేస్తుంది (బిల్డ్ ఏజెంట్‌లు, ఆన్-ప్రెమైస్, ఇతర క్లౌడ్‌లు)
- ✅ ఒక పాత్రతో ఒకే వనరుల సమూహానికి పరిమితం చేయవచ్చు
- ✅ ఫెడరేటెడ్ (OIDC) విధానంలో నిల్వ చేసిన రహస్యాలేవీ ఉండవు

**ప్రతికూలాంశాలు:**
- ⚠️ రహస్య-ఆధారిత విధానానికి జాగ్రత్తగా నిల్వ చేయడం, మార్చడం అవసరం
- ⚠️ లీకైన రహస్యం SP చేయగలిగిన పనులన్నింటినీ చేయగలదు—పరిధులను పరిమితంగా ఉంచండి

**ఎప్పుడు ఉపయోగించాలి:** CI/CD పైప్‌లైన్‌లు, నిర్వహిత గుర్తింపును ఉపయోగించలేని ఆటోమేషన్ కోసం. ఎల్లప్పుడూ **ఫెడరేటెడ్/OIDC** విధానానికి క్లయింట్ సీక్రెట్ కంటే ప్రాధాన్యత ఇవ్వండి; వర్క్‌లోడ్ Azureలో నడిచినప్పుడల్లా నిర్వహిత గుర్తింపునే ఎంచుకోండి.

**ఆధారాలను సురక్షితంగా నిల్వ చేయడం:**
- రహస్యాలను ఎప్పుడూ కమిట్ చేయవద్దు—మీ పైప్‌లైన్‌లోని రహస్య నిల్వను ఉపయోగించండి (GitHub Actions secrets, Azure DevOps variable groups / Key Vault).
- SPను దానికి అవసరమైన అతి చిన్న పాత్ర, వనరుల సమూహానికే పరిమితం చేయండి.
- గడువు తేదీని సెట్ చేసి మార్చండి, లేదా OIDCతో రహస్యాన్ని పూర్తిగా తొలగించండి.

---

## పాఠం 2: AZDతో నిర్వహిత గుర్తింపును అమలు చేయడం

### దశలవారీ అమలు

క్రింది భాగాలు Container App ప్రాజెక్ట్‌లో నిర్వహిత గుర్తింపును ఎలా ఏకీకృతం చేయాలో చూపిస్తాయి. ఇవి **నేరుగా కాపీ చేసి అమలు చేయగల ప్రారంభ టెంప్లేట్ కావు**: Storage మాడ్యూల్, పూర్తి నిర్వహిత ఎన్విరాన్‌మెంట్/రిజిస్ట్రీ మౌలిక సదుపాయాలు, Dockerfile, పారామీటర్ ఫైల్ అన్నీ ఇక్కడ ఇవ్వబడలేదు. పనిచేస్తున్న Container Apps టెంప్లేట్‌తో ప్రారంభించి, దాని రిజిస్ట్రీ కాన్ఫిగరేషన్ మరియు సర్వీస్ ట్యాగ్‌లను అలాగే ఉంచుతూ ఈ నమూనాలను విలీనం చేయండి.

### ప్రాజెక్ట్ నిర్మాణం

```
secure-app/
├── azure.yaml                 # AZD configuration
├── infra/
│   ├── main.bicep            # Main infrastructure
│   ├── core/
│   │   ├── identity.bicep    # Managed identity setup
│   │   ├── keyvault.bicep    # Key Vault configuration
│   │   └── storage.bicep     # Storage with RBAC
│   └── app/
│       └── container-app.bicep
└── src/
    ├── app.js                # Application code
    ├── package.json
    └── Dockerfile
```

### 1. AZDను కాన్ఫిగర్ చేయండి (azure.yaml)

```yaml
name: secure-app
metadata:
  template: secure-app@1.0.0

services:
  api:
    project: ./src
    language: js
    host: containerapp

# Managed identity must be enabled in the infrastructure, not by this YAML.
```

### 2. మౌలిక సదుపాయాలు: నిర్వహిత గుర్తింపును ప్రారంభించండి

**ఫైల్: `infra/main.bicep`**

```bicep
targetScope = 'subscription'

param environmentName string
param location string = 'eastus'
param containerAppsEnvironmentId string
param containerImage string

var tags = { 'azd-env-name': environmentName }

// Resource group
resource rg 'Microsoft.Resources/resourceGroups@2021-04-01' = {
  name: 'rg-${environmentName}'
  location: location
  tags: tags
}

// Storage Account
module storage './core/storage.bicep' = {
  name: 'storage'
  scope: rg
  params: {
    name: 'st${uniqueString(rg.id)}'
    location: location
    tags: tags
  }
}

// Key Vault
module keyVault './core/keyvault.bicep' = {
  name: 'keyvault'
  scope: rg
  params: {
    name: 'kv-${uniqueString(rg.id)}'
    location: location
    tags: tags
  }
}

// Container App with Managed Identity
module containerApp './app/container-app.bicep' = {
  name: 'container-app'
  scope: rg
  params: {
    name: 'ca-${environmentName}'
    location: location
    tags: tags
    storageAccountName: storage.outputs.name
    keyVaultName: keyVault.outputs.name
    containerAppsEnvironmentId: containerAppsEnvironmentId
    containerImage: containerImage
  }
}

// Grant Container App access to Storage
module storageRoleAssignment './core/role-assignment.bicep' = {
  name: 'storage-role'
  scope: rg
  params: {
    principalId: containerApp.outputs.identityPrincipalId
    roleDefinitionId: 'ba92f5b4-2d11-453d-a403-e96b0029c9fe'  // Storage Blob Data Contributor
    targetResourceType: 'storage'
    targetResourceName: storage.outputs.name
  }
}

// Grant Container App access to Key Vault
module kvRoleAssignment './core/role-assignment.bicep' = {
  name: 'kv-role'
  scope: rg
  params: {
    principalId: containerApp.outputs.identityPrincipalId
    roleDefinitionId: '4633458b-17de-408a-b874-0445c86b69e6'  // Key Vault Secrets User
    targetResourceType: 'keyvault'
    targetResourceName: keyVault.outputs.name
  }
}

// Outputs
output AZURE_STORAGE_ACCOUNT_NAME string = storage.outputs.name
output AZURE_KEY_VAULT_NAME string = keyVault.outputs.name
output APP_URL string = containerApp.outputs.url
```

### 3. సిస్టమ్-కేటాయించిన గుర్తింపుతో Container App

**ఫైల్: `infra/app/container-app.bicep`**

```bicep
param name string
param location string
param tags object = {}
param storageAccountName string
param keyVaultName string
param containerAppsEnvironmentId string
param containerImage string

resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: name
  location: location
  tags: union(tags, { 'azd-service-name': 'api' })
  identity: {
    type: 'SystemAssigned'  // 🔑 Enable managed identity
  }
  properties: {
    managedEnvironmentId: containerAppsEnvironmentId
    configuration: {
      ingress: {
        external: true
        targetPort: 3000
      }
    }
    template: {
      containers: [
        {
          name: 'api'
          image: containerImage // Must exist; configure registry credentials for private images
          resources: {
            cpu: json('0.5')
            memory: '1Gi'
          }
          env: [
            {
              name: 'AZURE_STORAGE_ACCOUNT_NAME'
              value: storageAccountName
            }
            {
              name: 'AZURE_KEY_VAULT_NAME'
              value: keyVaultName
            }
            // 🔑 No secrets - managed identity handles authentication!
          ]
        }
      ]
    }
  }
}

// Output the identity for RBAC assignments
output identityPrincipalId string = containerApp.identity.principalId
output id string = containerApp.id
output url string = 'https://${containerApp.properties.configuration.ingress.fqdn}'
```

### 4. RBAC పాత్ర కేటాయింపు మాడ్యూల్

**ఫైల్: `infra/core/role-assignment.bicep`**

```bicep
param principalId string
param roleDefinitionId string  // Azure built-in role ID
@allowed(['storage', 'keyvault'])
param targetResourceType string
param targetResourceName string

// Typed existing resources give Bicep a valid resource scope, not a string ID.
resource storageTarget 'Microsoft.Storage/storageAccounts@2023-01-01' existing = {
  name: targetResourceName
}
resource vaultTarget 'Microsoft.KeyVault/vaults@2023-02-01' existing = {
  name: targetResourceName
}

resource storageAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = if (targetResourceType == 'storage') {
  name: guid(storageTarget.id, principalId, roleDefinitionId)
  scope: storageTarget
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', roleDefinitionId)
    principalId: principalId
    principalType: 'ServicePrincipal'
  }
}

resource vaultAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = if (targetResourceType == 'keyvault') {
  name: guid(vaultTarget.id, principalId, roleDefinitionId)
  scope: vaultTarget
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', roleDefinitionId)
    principalId: principalId
    principalType: 'ServicePrincipal'
  }
}

// This module assigns at the target resource scope, not the whole resource group.
```

### 5. నిర్వహిత గుర్తింపుతో అప్లికేషన్ కోడ్

**ఫైల్: `src/app.js`**

```javascript
const express = require('express');
const { DefaultAzureCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');
const { SecretClient } = require('@azure/keyvault-secrets');

const app = express();
const PORT = process.env.PORT || 3000;

// 🔑 Initialize credential (works automatically with managed identity)
const credential = new DefaultAzureCredential();

// Azure Storage setup
const storageAccountName = process.env.AZURE_STORAGE_ACCOUNT_NAME;
const blobServiceClient = new BlobServiceClient(
  `https://${storageAccountName}.blob.core.windows.net`,
  credential  // No keys needed!
);

// Key Vault setup
const keyVaultName = process.env.AZURE_KEY_VAULT_NAME;
const secretClient = new SecretClient(
  `https://${keyVaultName}.vault.azure.net`,
  credential  // No keys needed!
);

// Health check
app.get('/health', (req, res) => {
  res.json({ status: 'healthy', authentication: 'managed-identity' });
});

// Upload file to blob storage
app.post('/upload', async (req, res) => {
  try {
    const containerClient = blobServiceClient.getContainerClient('uploads');
    await containerClient.createIfNotExists();
    
    const blobName = `file-${Date.now()}.txt`;
    const blockBlobClient = containerClient.getBlockBlobClient(blobName);
    
    const content = 'Hello from managed identity!';
    await blockBlobClient.upload(content, Buffer.byteLength(content));
    
    res.json({
      success: true,
      blobName: blobName,
      message: 'File uploaded using managed identity!'
    });
  } catch (error) {
    console.error('Upload error:', error);
    res.status(500).json({ error: error.message });
  }
});

// Get secret from Key Vault
app.get('/secret/:name', async (req, res) => {
  try {
    const secretName = req.params.name;
    const secret = await secretClient.getSecret(secretName);
    
    res.json({
      name: secretName,
      retrieved: secret.value !== undefined, // Never return the secret value to callers
      message: 'Secret retrieved using managed identity!'
    });
  } catch (error) {
    console.error('Secret error:', error);
    res.status(500).json({ error: error.message });
  }
});

// List blob containers (demonstrates read access)
app.get('/containers', async (req, res) => {
  try {
    const containers = [];
    for await (const container of blobServiceClient.listContainers()) {
      containers.push(container.name);
    }
    
    res.json({
      containers: containers,
      count: containers.length,
      message: 'Containers listed using managed identity!'
    });
  } catch (error) {
    console.error('List error:', error);
    res.status(500).json({ error: error.message });
  }
});

app.listen(PORT, () => {
  console.log(`Secure API listening on port ${PORT}`);
  console.log('Authentication: Managed Identity (passwordless)');
});
```

**ఫైల్: `src/package.json`**

```json
{
  "name": "secure-app",
  "version": "1.0.0",
  "dependencies": {
    "express": "^4.18.2",
    "@azure/identity": "^4.0.0",
    "@azure/storage-blob": "^12.17.0",
    "@azure/keyvault-secrets": "^4.7.0"
  },
  "scripts": {
    "start": "node app.js"
  }
}
```

### 6. అమలు చేసి పరీక్షించండి

ఈ ఆదేశాలను అమలు చేయండి **తర్వాత మాత్రమే** మీ స్వంత ప్రాజెక్ట్‌లో మిగిలిన మౌలిక సదుపాయాలు, Dockerfile, సరిపోలే `main.parameters.json` పూర్తి చేసిన తర్వాత. azdతో ప్రామాణీకరించడానికి `azd auth login`ఉపయోగించండి; తర్వాతి Azure CLI తనిఖీల కోసం విడిగా సైన్ ఇన్ చేయడానికి `az login` ఉపయోగించండి. చూపిన ఎండ్‌పాయింట్‌లు ప్రదర్శన కోసం మాత్రమే; వాటిని పబ్లిక్‌గా ఉపయోగించే ముందు తగిన ప్రాప్యత నియంత్రణలు అవసరం.

```bash
# Initialize AZD environment
azd init

# Deploy infrastructure and application
azd up

# Get the app URL
APP_URL=$(azd env get-value APP_URL)

# Test health check
curl $APP_URL/health
```

**✅ ఆశించిన అవుట్‌పుట్:**
```json
{
  "status": "healthy",
  "authentication": "managed-identity"
}
```

**బ్లాబ్ అప్‌లోడ్‌ను పరీక్షించండి:**
```bash
curl -X POST $APP_URL/upload
```

**✅ ఆశించిన అవుట్‌పుట్:**
```json
{
  "success": true,
  "blobName": "file-1700404800000.txt",
  "message": "File uploaded using managed identity!"
}
```

**కంటైనర్ జాబితాను పరీక్షించండి:**
```bash
curl $APP_URL/containers
```

**✅ ఆశించిన అవుట్‌పుట్:**
```json
{
  "containers": ["uploads"],
  "count": 1,
  "message": "Containers listed using managed identity!"
}
```

---

## సాధారణ Azure RBAC పాత్రలు

### నిర్వహిత గుర్తింపు కోసం అంతర్నిర్మిత పాత్ర IDలు

| సేవ | పాత్ర పేరు | పాత్ర ID | అనుమతులు |
|---------|-----------|---------|-------------|
| **నిల్వ** | Storage Blob Data Reader | `2a2b9908-6ea1-4ae2-8e65-a410df84e7d1` | బ్లాబ్‌లు, కంటైనర్‌లను చదవడం |
| **నిల్వ** | Storage Blob Data Contributor | `ba92f5b4-2d11-453d-a403-e96b0029c9fe` | బ్లాబ్‌లను చదవడం, రాయడం, తొలగించడం |
| **నిల్వ** | Storage Queue Data Contributor | `974c5e8b-45b9-4653-ba55-5f855dd0fb88` | క్యూలను చదవడం, రాయడం, తొలగించడం/సందేశాలు |
| **Key Vault** | Key Vault Secrets User | `4633458b-17de-408a-b874-0445c86b69e6` | రహస్యాలను చదవడం |
| **Key Vault** | Key Vault Secrets Officer | `b86a8fe4-44ce-4948-aee5-eccb2c155cd7` | రహస్యాలను చదవడం, రాయడం, తొలగించడం |
| **Cosmos DB** | Cosmos DB Built-in Data Reader | `00000000-0000-0000-0000-000000000001` | Cosmos DB డేటాను చదవడం |
| **Cosmos DB** | Cosmos DB Built-in Data Contributor | `00000000-0000-0000-0000-000000000002` | Cosmos DB డేటాను చదవడం, రాయడం |
| **SQL Database** | SQL DB Contributor | `9b7fa17d-e63e-47b0-bb0a-15c516ac86ec` | డేటాబేస్ వనరులను నిర్వహిస్తుంది; SQL డేటాకు ప్రాప్యత ఇవ్వదు |
| **Service Bus** | Azure Service Bus Data Owner | `090c5cfd-751d-490a-894a-3ce6f1109419` | సందేశాలను పంపడం, స్వీకరించడం, నిర్వహించడం |

### పాత్ర IDలను ఎలా కనుగొనాలి

Cosmos DB for NoSQLకు సంబంధించిన పై రెండు IDలు **స్థానిక Cosmos డేటా-ప్లేన్ పాత్ర నిర్వచనాలు**, Azure RBAC సబ్‌స్క్రిప్షన్ పాత్ర IDలు కావు. వీటిని కేటాయించడానికి `az cosmosdb sql role assignment create` (లేదా `Microsoft.DocumentDB/databaseAccounts/sqlRoleAssignments`)ను ఉపయోగించండి; `az role assignment create`ను కాదు. SQL డేటాకు ప్రాప్యత కోసం Entra డేటాబేస్ వినియోగదారు, SQL అనుమతులు అవసరం.

```bash
# List all built-in roles
az role definition list --query "[].{Name:roleName, ID:name}" --output table

# Search for specific role
az role definition list --query "[?contains(roleName, 'Storage Blob')].{Name:roleName, ID:name}" --output table

# Get role details
az role definition list --name "Storage Blob Data Contributor"
```

---

## ప్రాయోగిక వ్యాయామాలు

**మూడు వ్యాయామాలకూ అవసరమైన ఏకీకరణ ముందస్తు ఏర్పాట్లు:** మీ ప్రాజెక్ట్‌లో పనిచేసే Container App టెంప్లేట్, సరిపోలే Bicep వనరులు, Azure CLI/azd సైన్-ఇన్, అవసరమైన పాత్రలను కేటాయించే అధికారం. ఇవి మార్గనిర్దేశిత అనుకరణలు మాత్రమే; స్వతంత్రంగా నడిచే స్థానిక ప్రారంభ ప్రాజెక్ట్‌లు కావు. నమూనా వనరుల పేర్లను మీరు అమలు చేసిన వనరుల పేర్లతో భర్తీ చేయండి.

### వ్యాయామం 1: ఇప్పటికే ఉన్న యాప్‌కు నిర్వహిత గుర్తింపును ప్రారంభించండి ⭐⭐ (మధ్యస్థం)

**లక్ష్యం**: ఇప్పటికే ఉన్న Container App అమలుకు నిర్వహిత గుర్తింపును జోడించండి

**పరిస్థితి**: మీ వద్ద కనెక్షన్ స్ట్రింగ్‌లను ఉపయోగిస్తున్న Container App ఉంది. దాన్ని నిర్వహిత గుర్తింపుకు మార్చండి.

**ప్రారంభ స్థితి**: ఈ కాన్ఫిగరేషన్‌తో కూడిన Container App:

```bicep
// ❌ Current: Using connection string
env: [
  {
    name: 'STORAGE_CONNECTION_STRING'
    secretRef: 'storage-connection'
  }
]
```

**దశలు**:

1. **Bicepలో నిర్వహిత గుర్తింపును ప్రారంభించండి:**

```bicep
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'myapp'
  identity: {
    type: 'SystemAssigned'  // Add this
  }
  // ... rest of configuration
}
```

2. **Storage ప్రాప్యతను మంజూరు చేయండి:**

```bicep
// Get storage account reference
resource storageAccount 'Microsoft.Storage/storageAccounts@2023-01-01' existing = {
  name: storageAccountName
}

// Assign role
resource roleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(containerApp.id, 'ba92f5b4-2d11-453d-a403-e96b0029c9fe', storageAccount.id)
  scope: storageAccount
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', 'ba92f5b4-2d11-453d-a403-e96b0029c9fe')
    principalId: containerApp.identity.principalId
    principalType: 'ServicePrincipal'
  }
}
```

3. **అప్లికేషన్ కోడ్‌ను నవీకరించండి:**

**ముందు (కనెక్షన్ స్ట్రింగ్):**
```javascript
const { BlobServiceClient } = require('@azure/storage-blob');

const blobServiceClient = BlobServiceClient.fromConnectionString(
  process.env.STORAGE_CONNECTION_STRING
);
```

**తర్వాత (నిర్వహిత గుర్తింపు):**
```javascript
const { DefaultAzureCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');

const credential = new DefaultAzureCredential();
const blobServiceClient = new BlobServiceClient(
  `https://${process.env.STORAGE_ACCOUNT_NAME}.blob.core.windows.net`,
  credential
);
```

4. **పర్యావరణ వేరియబుల్స్‌ను నవీకరించండి:**

```bicep
env: [
  {
    name: 'STORAGE_ACCOUNT_NAME'
    value: storageAccountName  // Just the name, no secrets!
  }
  // Remove STORAGE_CONNECTION_STRING
]
```

5. **అమలు చేసి పరీక్షించండి:**

```bash
# Redeploy
azd up

# Test that it still works
APP_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail -X POST "$APP_URL/upload"
```

**✅ విజయ ప్రమాణాలు:**
- ✅ అప్లికేషన్ లోపాలు లేకుండా అమలవుతుంది
- ✅ Storage కార్యకలాపాలు పనిచేస్తాయి (అప్‌లోడ్, జాబితా, డౌన్‌లోడ్)
- ✅ పర్యావరణ వేరియబుల్స్‌లో కనెక్షన్ స్ట్రింగ్‌లు లేవు
- ✅ Azure Portalలో "Identity" పేన్ కింద గుర్తింపు కనిపిస్తుంది

**ధృవీకరణ:**

```bash
# Check managed identity is enabled
az containerapp show \
  --name myapp \
  --resource-group rg-myapp \
  --query "identity.type"
# ✅ Expected: "SystemAssigned"

# Check role assignment
az role assignment list \
  --assignee $(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv) \
  --scope /subscriptions/{sub-id}/resourceGroups/rg-myapp/providers/Microsoft.Storage/storageAccounts/mystorageaccount
# ✅ Expected: Shows "Storage Blob Data Contributor" role
```

**సమయం**: 20-30 నిమిషాలు

---

### వ్యాయామం 2: వినియోగదారు-కేటాయించిన గుర్తింపుతో బహుళ సేవలకు ప్రాప్యత ⭐⭐⭐ (అధునాతన)

**లక్ష్యం**: బహుళ Container Apps మధ్య పంచుకునే వినియోగదారు-కేటాయించిన గుర్తింపును సృష్టించండి

**పరిస్థితి**: ఒకే Storage ఖాతా, Key Vaultకు ప్రాప్యత అవసరమైన 3 మైక్రోసర్వీస్‌లు మీ వద్ద ఉన్నాయి.

**దశలు**:

1. **వినియోగదారు-కేటాయించిన గుర్తింపును సృష్టించండి:**

**ఫైల్: `infra/core/identity.bicep`**

```bicep
param name string
param location string
param tags object = {}

resource userAssignedIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: name
  location: location
  tags: tags
}

output id string = userAssignedIdentity.id
output principalId string = userAssignedIdentity.properties.principalId
output clientId string = userAssignedIdentity.properties.clientId
```

2. **వినియోగదారు-కేటాయించిన గుర్తింపుకు పాత్రలను కేటాయించండి:**

```bicep
// In main.bicep
module userIdentity './core/identity.bicep' = {
  name: 'user-identity'
  scope: rg
  params: {
    name: 'id-${environmentName}'
    location: location
    tags: tags
  }
}

// Grant Storage access
resource storageRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(storageAccount.id, environmentName, 'storage-contributor')
  scope: storageAccount
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', 'ba92f5b4-2d11-453d-a403-e96b0029c9fe')
    principalId: userIdentity.outputs.principalId
    principalType: 'ServicePrincipal'
  }
}

// Grant Key Vault access
resource kvRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(keyVault.id, environmentName, 'kv-secrets-user')
  scope: keyVault
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '4633458b-17de-408a-b874-0445c86b69e6')
    principalId: userIdentity.outputs.principalId
    principalType: 'ServicePrincipal'
  }
}
```

3. **బహుళ Container Apps‌కు గుర్తింపును కేటాయించండి:**

```bicep
resource apiGateway 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'api-gateway'
  identity: {
    type: 'UserAssigned'
    userAssignedIdentities: {
      '${userIdentity.outputs.id}': {}
    }
  }
  // ... rest of config
}

resource productService 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'product-service'
  identity: {
    type: 'UserAssigned'
    userAssignedIdentities: {
      '${userIdentity.outputs.id}': {}
    }
  }
  // ... rest of config
}

resource orderService 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'order-service'
  identity: {
    type: 'UserAssigned'
    userAssignedIdentities: {
      '${userIdentity.outputs.id}': {}
    }
  }
  // ... rest of config
}
```

4. **అప్లికేషన్ కోడ్ (అన్ని సేవలు ఒకే నమూనాను ఉపయోగిస్తాయి):**

```javascript
const { ManagedIdentityCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');

// For user-assigned identity, specify the client ID
const credential = new ManagedIdentityCredential(
  process.env.AZURE_CLIENT_ID  // User-assigned identity client ID
);

// Alternative (choose ONE credential declaration):
// const { DefaultAzureCredential } = require('@azure/identity');
// const credential = new DefaultAzureCredential({
//   managedIdentityClientId: process.env.AZURE_CLIENT_ID
// });

const blobServiceClient = new BlobServiceClient(
  `https://${process.env.STORAGE_ACCOUNT_NAME}.blob.core.windows.net`,
  credential
);
```

ప్రతి Container App రన్‌టైమ్‌ను ఇలా సెట్ చేయండి `AZURE_CLIENT_ID` కు `userIdentity.outputs.clientId` మరియు `STORAGE_ACCOUNT_NAME` Bicep‌లో మీ నిల్వ పేరుకు. గుర్తింపును కేటాయించడం లేదా `azd env set` అమలు చేయడం మాత్రమే ఈ రన్‌టైమ్ విలువలను కాన్ఫిగర్ చేయదు.

5. **అమలు చేసి ధృవీకరించండి:**

```bash
azd up

# Test all services can access storage
# Replace with the actual ingress URLs reported for your three services
curl --fail -X POST "$API_GATEWAY_URL/upload"
curl --fail -X POST "$PRODUCT_SERVICE_URL/upload"
curl --fail -X POST "$ORDER_SERVICE_URL/upload"
```

**✅ విజయ ప్రమాణాలు:**
- ✅ 3 సేవల్లో ఒకే గుర్తింపు భాగస్వామ్యం చేయబడుతుంది
- ✅ అన్ని సేవలకు Storage మరియు Key Vault‌ను యాక్సెస్ చేయగలదు
- ✅ ఒక సేవను తొలగించినా గుర్తింపు అలాగే ఉంటుంది
- ✅ అనుమతుల నిర్వహణ కేంద్రీకృతమవుతుంది

**వినియోగదారు-కేటాయించిన గుర్తింపు ప్రయోజనాలు:**
- నిర్వహించడానికి ఒకే గుర్తింపు
- సేవలన్నింటిలో ఒకే విధమైన అనుమతులు
- సేవను తొలగించినా కొనసాగుతుంది
- సంక్లిష్ట నిర్మాణాలకు మరింత అనుకూలం

**సమయం**: 30-40 నిమిషాలు

---

### అభ్యాసం 3: Key Vault రహస్యాల రొటేషన్‌ను అమలు చేయండి ⭐⭐⭐ (అధునాతన)

**లక్ష్యం**: మూడవ పక్ష API కీలను Key Vault‌లో నిల్వ చేసి, నిర్వహిత గుర్తింపును ఉపయోగించి వాటిని యాక్సెస్ చేయండి

**పరిస్థితి**: మీ యాప్ బాహ్య APIకి కాల్ చేయాలి (OpenAI, Stripe, SendGrid) దీనికి API కీలు అవసరం.

**దశలు**:

1. **RBACతో Key Vault సృష్టించండి:**

**ఫైల్: `infra/core/keyvault.bicep`**

```bicep
param name string
param location string
param tags object = {}

resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: name
  location: location
  tags: tags
  properties: {
    enableRbacAuthorization: true  // Use RBAC instead of access policies
    sku: {
      family: 'A'
      name: 'standard'
    }
    tenantId: subscription().tenantId
    enableSoftDelete: true
    softDeleteRetentionInDays: 90
  }
}

// Allow Container App to read secrets
output id string = keyVault.id
output name string = keyVault.name
output uri string = keyVault.properties.vaultUri
```

2. **Key Vault‌లో రహస్యాలను నిల్వ చేయండి:**

```bash
# Get Key Vault name
KV_NAME=$(azd env get-value AZURE_KEY_VAULT_NAME)

# Store third-party API keys
az keyvault secret set \
  --vault-name $KV_NAME \
  --name "OpenAI-ApiKey" \
  --value "sk-proj-xxxxxxxxxxxxx"

az keyvault secret set \
  --vault-name $KV_NAME \
  --name "Stripe-ApiKey" \
  --value "sk_live_xxxxxxxxxxxxx"

az keyvault secret set \
  --vault-name $KV_NAME \
  --name "SendGrid-ApiKey" \
  --value "SG.xxxxxxxxxxxxx"
```

3. **రహస్యాలను పొందే అప్లికేషన్ కోడ్:**

**ఫైల్: `src/config.js`**

```javascript
const { DefaultAzureCredential } = require('@azure/identity');
const { SecretClient } = require('@azure/keyvault-secrets');

class Config {
  constructor() {
    this.credential = new DefaultAzureCredential();
    this.secretClient = new SecretClient(
      `https://${process.env.AZURE_KEY_VAULT_NAME}.vault.azure.net`,
      this.credential
    );
    this.cache = {};
  }

  async getSecret(secretName) {
    // Check cache first
    if (this.cache[secretName]) {
      return this.cache[secretName];
    }

    try {
      const secret = await this.secretClient.getSecret(secretName);
      this.cache[secretName] = secret.value;
      console.log(`✅ Retrieved secret: ${secretName}`);
      return secret.value;
    } catch (error) {
      console.error(`❌ Failed to get secret ${secretName}:`, error.message);
      throw error;
    }
  }

  async getOpenAIKey() {
    return this.getSecret('OpenAI-ApiKey');
  }

  async getStripeKey() {
    return this.getSecret('Stripe-ApiKey');
  }

  async getSendGridKey() {
    return this.getSecret('SendGrid-ApiKey');
  }
}

module.exports = new Config();
```

4. **అప్లికేషన్‌లో రహస్యాలను ఉపయోగించండి:**

**ఫైల్: `src/app.js`**

ఈ **ప్రత్యామ్నాయ అప్లికేషన్ భాగానికి** అవసరం `npm install openai`, నిజమైన మూడవ పక్ష కీ, అందుబాటులో ఉన్న మోడల్, అలాగే మీ పనిచేస్తున్న ప్రాజెక్ట్‌లోని మౌలిక సదుపాయాలు. ఇది Azure OpenAI డిప్లాయ్‌మెంట్‌కు కాకుండా నేరుగా OpenAIకి కాల్ చేస్తుంది. కింద ఉన్న ప్లేస్‌హోల్డర్ కీలు అభ్యర్థనను అనుమతించవు.

```javascript
const express = require('express');
const config = require('./config');
const { OpenAI } = require('openai');

const app = express();

// Initialize OpenAI with key from Key Vault
let openaiClient;

async function initializeServices() {
  const openaiKey = await config.getOpenAIKey();
  openaiClient = new OpenAI({ apiKey: openaiKey });
  console.log('✅ Services initialized with secrets from Key Vault');
}

app.post('/chat', async (req, res) => {
  try {
    const completion = await openaiClient.chat.completions.create({
      model: 'gpt-4.1',
      messages: [{ role: 'user', content: 'Hello!' }]
    });
    
    res.json({
      response: completion.choices[0].message.content,
      authentication: 'Key from Key Vault via Managed Identity'
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Start listening only after initialization succeeds.
initializeServices().then(() => {
  app.listen(3000, () => console.log('Key Vault demo running'));
}).catch(error => {
  console.error('Initialization failed:', error.message);
  process.exitCode = 1;
});
```

5. **అమలు చేసి పరీక్షించండి:**

```bash
azd up

# Test that API keys work
curl -X POST https://myapp.azurecontainerapps.io/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello AI"}'
```

**✅ విజయ ప్రమాణాలు:**
- ✅ కోడ్ లేదా పర్యావరణ వేరియబుల్స్‌లో API కీలు లేవు
- ✅ అప్లికేషన్ Key Vault నుంచి కీలను పొందుతుంది
- ✅ మూడవ పక్ష APIలు సరిగ్గా పనిచేస్తాయి
- ✅ కోడ్ మార్పులు లేకుండా కీలను రొటేట్ చేయవచ్చు

**రహస్యాన్ని రొటేట్ చేయండి:**

```bash
# Update secret in Key Vault
az keyvault secret set \
  --vault-name $KV_NAME \
  --name "OpenAI-ApiKey" \
  --value "sk-proj-NEW_KEY_HERE"

# Find the active revision name, then restart it to clear the in-process cache
az containerapp revision list --name myapp --resource-group rg-myapp --output table
az containerapp revision restart \
  --name myapp \
  --resource-group rg-myapp \
  --revision "<active-revision-name>"
```

**సమయం**: 25-35 నిమిషాలు

---

## జ్ఞాన తనిఖీ

### 1. ప్రమాణీకరణ నమూనాలు ✓

మీ అవగాహనను పరీక్షించుకోండి:

- [ ] **ప్రశ్న 1**: మూడు ప్రధాన ప్రమాణీకరణ నమూనాలు ఏమిటి? 
  - **జవాబు**: కనెక్షన్ స్ట్రింగ్‌లు (పాతవి), Key Vault సూచనలు (మార్పు దశలో ఉన్నవి), నిర్వహిత గుర్తింపు (ఉత్తమమైనది)

- [ ] **ప్రశ్న 2**: కనెక్షన్ స్ట్రింగ్‌ల కంటే నిర్వహిత గుర్తింపు ఎందుకు మెరుగైనది?
  - **జవాబు**: కోడ్‌లో రహస్యాలు ఉండవు, స్వయంచాలక రొటేషన్, పూర్తి ఆడిట్ ట్రయిల్, RBAC అనుమతులు

- [ ] **ప్రశ్న 3**: సిస్టమ్-కేటాయించిన దానికి బదులుగా వినియోగదారు-కేటాయించిన గుర్తింపును ఎప్పుడు ఉపయోగిస్తారు?
  - **జవాబు**: బహుళ వనరుల మధ్య గుర్తింపును భాగస్వామ్యం చేసినప్పుడు లేదా గుర్తింపు జీవితచక్రం వనరు జీవితచక్రం నుంచి స్వతంత్రంగా ఉన్నప్పుడు

**చేతితో చేసే ధృవీకరణ:**
```bash
# Check what type of identity your app uses
az containerapp show \
  --name myapp \
  --resource-group rg-myapp \
  --query "identity.type"

# List all role assignments for the identity
az role assignment list \
  --assignee $(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv)
```

---

### 2. RBAC మరియు అనుమతులు ✓

మీ అవగాహనను పరీక్షించుకోండి:

- [ ] **ప్రశ్న 1**: "Storage Blob Data Contributor" పాత్ర ID ఏమిటి?
  - **జవాబు**: `ba92f5b4-2d11-453d-a403-e96b0029c9fe`

- [ ] **ప్రశ్న 2**: "Key Vault Secrets User" ఏ అనుమతులను అందిస్తుంది?
  - **జవాబు**: రహస్యాలకు చదవడానికి మాత్రమే ప్రాప్యత (సృష్టించలేరు, నవీకరించలేరు లేదా తొలగించలేరు)

- [ ] **ప్రశ్న 3**: Container App‌కు Azure SQL ప్రాప్యతను ఎలా మంజూరు చేస్తారు?
  - **జవాబు**: Microsoft Entra ప్రమాణీకరణను కాన్ఫిగర్ చేసి, గుర్తింపును డేటాబేస్ వినియోగదారుగా సృష్టించి, అవసరమైన SQL అనుమతులను మంజూరు చేయండి. "SQL DB Contributor" Azure వనరులను మాత్రమే నిర్వహిస్తుంది; ఇది క్వెరీలను అనుమతించదు.

**చేతితో చేసే ధృవీకరణ:**
```bash
# Find specific role
az role definition list --name "Storage Blob Data Contributor"

# Check what roles are assigned to your identity
PRINCIPAL_ID=$(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv)
az role assignment list --assignee $PRINCIPAL_ID --output table
```

---

### 3. Key Vault అనుసంధానం ✓

మీ అవగాహనను పరీక్షించుకోండి:

- [ ] **ప్రశ్న 1**: యాక్సెస్ విధానాలకు బదులుగా Key Vault కోసం RBACను ఎలా ప్రారంభిస్తారు?
  - **జవాబు**: సెట్ చేయండి `enableRbacAuthorization: true` Bicep‌లో

- [ ] **ప్రశ్న 2**: నిర్వహిత గుర్తింపు ప్రమాణీకరణను నిర్వహించే Azure SDK లైబ్రరీ ఏది?
  - **జవాబు**: `@azure/identity` దీనితో `DefaultAzureCredential` క్లాస్

- [ ] **ప్రశ్న 3**: Key Vault రహస్యాలు ఎంతకాలం కాష్‌లో ఉంటాయి?
  - **జవాబు**: అప్లికేషన్‌పై ఆధారపడి ఉంటుంది; మీ స్వంత కాషింగ్ వ్యూహాన్ని అమలు చేయండి

**చేతితో చేసే ధృవీకరణ:**
```bash
# Test Key Vault access
az keyvault secret show \
  --vault-name $KV_NAME \
  --name "OpenAI-ApiKey" \
  --query "{name:name,enabled:attributes.enabled}"

# Check RBAC is enabled
az keyvault show \
  --name $KV_NAME \
  --query "properties.enableRbacAuthorization"
# ✅ Expected: true
```

---

## భద్రతకు ఉత్తమ పద్ధతులు

### ✅ చేయాల్సినవి:

1. **ప్రొడక్షన్‌లో ఎల్లప్పుడూ నిర్వహిత గుర్తింపును ఉపయోగించండి**
   ```bicep
   identity: {
     type: 'SystemAssigned'
   }
   ```

2. **కనిష్ట-అధికార RBAC పాత్రలను ఉపయోగించండి**
   - సాధ్యమైనప్పుడు "Reader" పాత్రలను ఉపయోగించండి
   - అవసరం లేకపోతే "Owner" లేదా "Contributor"ను నివారించండి

3. **మూడవ పక్ష కీలను Key Vault‌లో నిల్వ చేయండి**
   ```javascript
   const apiKey = await secretClient.getSecret('ThirdPartyApiKey');
   ```

4. **ఆడిట్ లాగింగ్‌ను ప్రారంభించండి** (పాక్షిక వనరు భాగం; దీన్ని మీ వాల్ట్ మరియు వర్క్‌స్పేస్ ప్రకటనలతో విలీనం చేయండి)
   ```bicep
   resource vaultDiagnostics 'Microsoft.Insights/diagnosticSettings@2021-05-01-preview' = {
     name: 'vault-audit'
     scope: keyVault
     properties: {
       workspaceId: logAnalytics.id
       logs: [{ category: 'AuditEvent', enabled: true }]
     }
   }
   ```

5. **డెవ్ కోసం వేర్వేరు గుర్తింపులను ఉపయోగించండి/స్టేజింగ్/ప్రొడక్షన్**
   ```bash
   azd env new dev
   azd env new staging
   azd env new prod
   ```

6. **రహస్యాలను క్రమం తప్పకుండా రొటేట్ చేయండి**
   - Key Vault రహస్యాలకు గడువు తేదీలను సెట్ చేయండి
   - Azure Functions‌తో రొటేషన్‌ను ఆటోమేట్ చేయండి

### ❌ చేయకూడనివి:

1. **రహస్యాలను ఎప్పుడూ కోడ్‌లో నేరుగా రాయకండి**
   ```javascript
   // ❌ BAD
   const apiKey = "sk-proj-xxxxxxxxxxxxx";
   ```

2. **ప్రొడక్షన్‌లో కనెక్షన్ స్ట్రింగ్‌లను ఉపయోగించవద్దు**
   ```javascript
   // ❌ BAD
   BlobServiceClient.fromConnectionString(process.env.STORAGE_CONNECTION_STRING)
   ```

3. **అవసరానికి మించి అనుమతులు ఇవ్వవద్దు**
   ```bicep
   // ❌ BAD - too much access
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8e3af657-a8ff-443c-a75c-2fe8c4bcb635')
   
   // ✅ GOOD - least privilege
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '2a2b9908-6ea1-4ae2-8e65-a410df84e7d1')
   ```

4. **రహస్యాలను లాగ్ చేయవద్దు**
   ```javascript
   // ❌ BAD
   console.log('API Key:', apiKey);
   
   // ✅ GOOD
   console.log('API Key retrieved successfully');
   ```

5. **పర్యావరణాల మధ్య ప్రొడక్షన్ గుర్తింపులను భాగస్వామ్యం చేయవద్దు**
   ```bicep
   // ❌ BAD - same identity for dev and prod
   // ✅ GOOD - separate identities per environment
   ```

---

## సమస్య పరిష్కార మార్గదర్శిని

### సమస్య: Azure Storage‌ను యాక్సెస్ చేస్తున్నప్పుడు "Unauthorized"

**లక్షణాలు:**
```
Error: Unauthorized (403)
AuthorizationPermissionMismatch: This request is not authorized to perform this operation
```

**నిర్ధారణ:**

```bash
# Check if managed identity is enabled
az containerapp show \
  --name myapp \
  --resource-group rg-myapp \
  --query "identity.type"
# ✅ Expected: "SystemAssigned" or "UserAssigned"

# Check role assignments
PRINCIPAL_ID=$(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv)
az role assignment list --assignee $PRINCIPAL_ID

# Expected: Should see "Storage Blob Data Contributor" or similar role
```

**పరిష్కారాలు:**

1. **సరైన RBAC పాత్రను మంజూరు చేయండి:**
```bash
STORAGE_ID=$(az storage account show --name mystorageaccount --resource-group rg-myapp --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Storage Blob Data Contributor" \
  --scope $STORAGE_ID
```

2. **ప్రసారం అయ్యే వరకు వేచి ఉండండి (5-10 నిమిషాలు పట్టవచ్చు):**
```bash
# Check role assignment status
az role assignment list --assignee $PRINCIPAL_ID --scope $STORAGE_ID
```

3. **అప్లికేషన్ కోడ్ సరైన క్రెడెన్షియల్‌ను ఉపయోగిస్తోందో ధృవీకరించండి:**
```javascript
// Make sure you're using DefaultAzureCredential
const credential = new DefaultAzureCredential();
```

---

### సమస్య: Key Vault ప్రాప్యత నిరాకరించబడింది

**లక్షణాలు:**
```
Error: Forbidden (403)
The user, group or application does not have secrets get permission
```

**నిర్ధారణ:**

```bash
# Check Key Vault RBAC is enabled
az keyvault show \
  --name $KV_NAME \
  --query "properties.enableRbacAuthorization"
# ✅ Expected: true

# Check role assignments
az role assignment list \
  --assignee $PRINCIPAL_ID \
  --scope /subscriptions/{sub-id}/resourceGroups/rg-myapp/providers/Microsoft.KeyVault/vaults/$KV_NAME
```

**పరిష్కారాలు:**

1. **Key Vault‌లో RBACను ప్రారంభించండి:**
```bash
az keyvault update \
  --name $KV_NAME \
  --enable-rbac-authorization true
```

2. **Key Vault Secrets User పాత్రను మంజూరు చేయండి:**
```bash
KV_ID=$(az keyvault show --name $KV_NAME --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Key Vault Secrets User" \
  --scope $KV_ID
```

---

### సమస్య: DefaultAzureCredential స్థానికంగా విఫలమవుతోంది

**లక్షణాలు:**
```
Error: DefaultAzureCredential failed to retrieve a token
CredentialUnavailableError: No credential available
```

**నిర్ధారణ:**

```bash
# Check if you're logged in
az account show

# Check Azure CLI authentication
az ad signed-in-user show
```

**పరిష్కారాలు:**

1. **Azure CLIలో సైన్ ఇన్ చేయండి:**
```bash
az login
```

2. **Azure సబ్‌స్క్రిప్షన్‌ను సెట్ చేయండి:**
```bash
az account set --subscription "Your Subscription Name"
```

3. **స్థానిక అభివృద్ధి కోసం పర్యావరణ వేరియబుల్స్‌ను ఉపయోగించండి:**
```bash
export AZURE_TENANT_ID="your-tenant-id"
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
```

4. **లేదా స్థానికంగా వేరే క్రెడెన్షియల్‌ను ఉపయోగించండి:**
```javascript
const { DefaultAzureCredential, AzureCliCredential } = require('@azure/identity');

// Use AzureCliCredential for local dev
const credential = process.env.NODE_ENV === 'production' 
  ? new DefaultAzureCredential()
  : new AzureCliCredential();
```

---

### సమస్య: పాత్ర కేటాయింపు ప్రసారం కావడానికి చాలా సమయం పడుతోంది

**లక్షణాలు:**
- పాత్ర విజయవంతంగా కేటాయించబడింది
- ఇప్పటికీ 403 లోపాలు వస్తున్నాయి
- అప్పుడప్పుడు ప్రాప్యత (కొన్నిసార్లు పనిచేస్తుంది, కొన్నిసార్లు పనిచేయదు)

**వివరణ:**
Azure RBAC మార్పులు ప్రపంచవ్యాప్తంగా ప్రసారం కావడానికి 5-10 నిమిషాలు పట్టవచ్చు.

**పరిష్కారం:**

```bash
# Wait and retry
echo "Waiting for RBAC propagation..."
sleep 300  # Wait 5 minutes

# Test access
curl --fail -X POST "$APP_URL/upload"

# If still failing, restart the app
az containerapp revision restart \
  --name myapp \
  --resource-group rg-myapp \
  --revision "<active-revision-name>"
```

---

## ఖర్చు పరిగణనలు

### నిర్వహిత గుర్తింపు ఖర్చులు

| వనరు | ఖర్చు |
|----------|------|
| **నిర్వహిత గుర్తింపు** | 🆓 **ఉచితం** - ఎలాంటి ఛార్జీ లేదు |
| **RBAC పాత్ర కేటాయింపులు** | 🆓 **ఉచితం** - ఎలాంటి ఛార్జీ లేదు |
| **Microsoft Entra ID టోకెన్ అభ్యర్థనలు** | 🆓 **ఉచితం** - చేర్చబడింది |
| **Key Vault కార్యకలాపాలు** | $ప్రతి 10,000 కార్యకలాపాలకు 0.03 |
| **Key Vault రహస్య నిల్వ** | ప్రస్తుత ధరలను తనిఖీ చేయండి; ప్రతి రహస్యానికి నెలవారీ నిల్వ రుసుము ఉంటుందని అనుకోకండి |

**నిర్వహిత గుర్తింపు ద్వారా ఖర్చు ఆదా అవుతుంది::**
- ✅ సేవల మధ్య ప్రమాణీకరణ కోసం Key Vault కార్యకలాపాలను తొలగించడం
- ✅ భద్రతా సంఘటనలను తగ్గించడం (లీకైన క్రెడెన్షియల్స్ ఉండవు)
- ✅ కార్యకలాపాల భారాన్ని తగ్గించడం (మాన్యువల్ రొటేషన్ అవసరం లేదు)

అప్లికేషన్ అభ్యర్థనల సంఖ్య, Key Vault కార్యకలాపాల సంఖ్యకు సమానం కాదు: కాషింగ్ మరియు రొటేషన్ నమూనాలు రహస్య-చదవడాల ఖర్చును నిర్ణయిస్తాయి. గుర్తింపు కంప్యూట్/మరియు నిల్వ ఛార్జీలను తొలగించదు. తనిఖీ చేయండి [Key Vault ధరలను](https://azure.microsoft.com/pricing/details/key-vault/) మరియు మీ ప్రాంతానికి సంబంధించిన Azure Pricing Calculator‌ను; అభ్యర్థనల సంఖ్య ఆధారంగా మాత్రమే నెలవారీ ఆదాయాన్ని అంచనా వేయవద్దు.

---

## మరింత తెలుసుకోండి

### అధికారిక డాక్యుమెంటేషన్
- [Azure Managed Identity](https://learn.microsoft.com/entra/identity/managed-identities-azure-resources/overview)
- [Azure RBAC](https://learn.microsoft.com/azure/role-based-access-control/overview)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/overview)
- [DefaultAzureCredential](https://learn.microsoft.com/dotnet/api/azure.identity.defaultazurecredential)

### SDK డాక్యుమెంటేషన్
- [@azure/identity (Node.js)](https://www.npmjs.com/package/@azure/identity)
- [Azure.Identity (C#)](https://www.nuget.org/packages/Azure.Identity/)
- [azure-identity (Python)](https://pypi.org/project/azure-identity/)

### ఈ కోర్సులో తదుపరి దశలు
- ← మునుపటిది: [కాన్ఫిగరేషన్ నిర్వహణ](configuration.md)
- → తదుపరిది: [కోడ్ రూపంలోని మౌలిక సదుపాయాలు](../chapter-04-infrastructure/README.md)
- 🏠 [కోర్సు హోమ్](../../README.md)

### సంబంధిత ఉదాహరణలు
- [Microsoft Foundry Models చాట్ ఉదాహరణ](../../../../examples/azure-openai-chat) - Microsoft Foundry Models కోసం నిర్వహిత గుర్తింపును ఉపయోగిస్తుంది
- [మైక్రోసర్వీసెస్ ఉదాహరణ](../../../../examples/microservices) - బహుళ-సేవల ప్రమాణీకరణ నమూనాలు

---

## సారాంశం

**మీరు నేర్చుకున్నవి:**
- ✅ మూడు ప్రమాణీకరణ నమూనాలు (కనెక్షన్ స్ట్రింగ్‌లు, Key Vault, నిర్వహిత గుర్తింపు)
- ✅ AZDలో నిర్వహిత గుర్తింపును ఎలా ప్రారంభించి కాన్ఫిగర్ చేయాలి
- ✅ Azure సేవల కోసం RBAC పాత్ర కేటాయింపులు
- ✅ మూడవ పక్ష రహస్యాల కోసం Key Vault అనుసంధానం
- ✅ వినియోగదారు-కేటాయించిన మరియు సిస్టమ్-కేటాయించిన గుర్తింపులు
- ✅ భద్రతకు ఉత్తమ పద్ధతులు మరియు సమస్య పరిష్కారం

**ప్రధాన అంశాలు:**
1. **ప్రొడక్షన్‌లో ఎల్లప్పుడూ నిర్వహిత గుర్తింపును ఉపయోగించండి** - రహస్యాలు ఉండవు, స్వయంచాలక రొటేషన్
2. **కనిష్ట-అధికార RBAC పాత్రలను ఉపయోగించండి** - అవసరమైన అనుమతులను మాత్రమే మంజూరు చేయండి
3. **మూడవ పక్ష కీలను Key Vault‌లో నిల్వ చేయండి** - కేంద్రీకృత రహస్య నిర్వహణ
4. **ప్రతి పర్యావరణానికి వేర్వేరు గుర్తింపులు ఉంచండి** - డెవ్, స్టేజింగ్, ప్రొడక్షన్ వేర్పాటు
5. **ఆడిట్ లాగింగ్‌ను ప్రారంభించండి** - ఎవరు దేనిని యాక్సెస్ చేశారో ట్రాక్ చేయండి

**తదుపరి దశలు:**
1. పైన ఉన్న ఆచరణాత్మక అభ్యాసాలను పూర్తి చేయండి
2. ఇప్పటికే ఉన్న యాప్‌ను కనెక్షన్ స్ట్రింగ్‌ల నుంచి నిర్వహిత గుర్తింపుకు మార్చండి
3. ప్రారంభకుల డిప్లాయ్‌మెంట్ విధానాన్ని మళ్లీ చూడండి: [మొదటి ప్రాజెక్ట్](../chapter-01-foundation/first-project.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->