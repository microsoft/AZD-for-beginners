# प्रमाणीकरण पद्धती आणि व्यवस्थापित ओळख

⏱️ **अंदाजे वेळ**: वाचण्यासाठी 45–60 मिनिटे; सराव समाविष्ट करण्यासाठी अतिरिक्त वेळ ठेवा | 💰 **खर्चावरील परिणाम**: ओळख/RBAC विनामूल्य आहेत; तैनात केलेली संगणकीय संसाधने, स्टोरेज आणि Key Vault यांसाठी शुल्क आकारले जाते | ⭐ **काठिण्यपातळी**: मध्यम

> पुनरावलोकन केले `azd 1.37.2` (नोव्हेंबर 2026). या धड्यात **उदाहरणादाखल एकत्रीकरणाचे तुकडे आहेत; डाउनलोड करता येईल असा संपूर्ण `secure-app` टेम्पलेट**. संदर्भित फाइल तयार करा, त्यांच्याशी जुळणारी पायाभूत सुविधा द्या आणि तैनातीपूर्वी प्लेसहोल्डर बदला. पुनरावलोकनादरम्यान कोणतीही Azure संसाधने तयार करण्यात आली नाहीत.

**📚 अभ्यासक्रमातील मार्ग:**
- ← मागील: [कॉन्फिगरेशन व्यवस्थापन](configuration.md) - पर्यावरणीय चल आणि गुपिते व्यवस्थापित करणे
- 🎯 **तुम्ही येथे आहात**: प्रमाणीकरण आणि सुरक्षा (व्यवस्थापित ओळख, Key Vault, सुरक्षित पद्धती)
- → पुढील: [पायाभूत सुविधांचा कोड](../chapter-04-infrastructure/README.md) - संसाधने तरतूद करून तैनात करा
- 🏠 [अभ्यासक्रमाचे मुख्यपृष्ठ](../../README.md)

---

## तुम्ही काय शिकाल

हा धडा पूर्ण केल्यावर तुम्ही:
- Azure प्रमाणीकरणाच्या पद्धती समजून घ्याल (की, कनेक्शन स्ट्रिंग, व्यवस्थापित ओळख)
- अंमलात आणाल **व्यवस्थापित ओळख** पासवर्डविरहित प्रमाणीकरणासाठी
- गुपिते सुरक्षित कराल **Azure Key Vault** एकत्रीकरण
- कॉन्फिगर कराल **भूमिकेवर आधारित प्रवेश नियंत्रण (RBAC)** AZD तैनातींसाठी
- Container Apps आणि Azure सेवांमध्ये सुरक्षा सर्वोत्तम पद्धती लागू कराल
- की-आधारित प्रमाणीकरणातून ओळख-आधारित प्रमाणीकरणाकडे स्थलांतर कराल

## व्यवस्थापित ओळख का महत्त्वाची आहे

### समस्या: पारंपरिक प्रमाणीकरण

**व्यवस्थापित ओळखीपूर्वी:**
```javascript
// ❌ SECURITY RISK: Hardcoded secrets in code
const connectionString = "Server=mydb.database.windows.net;User=admin;Password=P@ssw0rd123";
const storageKey = "xK7mN9pQ2wR5tY8uI0oP3aS6dF1gH4jK...";
const cosmosKey = "C2x7B9n4M1p8Q5w3E6r0T2y5U8i1O4p7...";
```

**समस्या:**
- 🔴 **उघडी पडलेली गुपिते** कोडमध्ये, कॉन्फिगरेशन फाइलमध्ये, पर्यावरणीय चलांमध्ये
- 🔴 **क्रेडेन्शियल फिरवण्यासाठी** कोड बदलून पुन्हा तैनात करावे लागते
- 🔴 **ऑडिट करणे कठीण** - कोणी, कशात, कधी प्रवेश केला?
- 🔴 **विखुरलेपणा** - गुपिते अनेक प्रणालींमध्ये विखुरलेली
- 🔴 **अनुपालनाचे धोके** - सुरक्षा ऑडिटमध्ये अपयश

### उपाय: व्यवस्थापित ओळख

**व्यवस्थापित ओळखीनंतर:**
```javascript
// ✅ SECURE: No secrets in code
const credential = new DefaultAzureCredential();
const client = new BlobServiceClient(
  "https://mystorageaccount.blob.core.windows.net",
  credential  // Azure automatically handles authentication
);
```

**फायदे:**
- ✅ **कोड किंवा कॉन्फिगरेशनमध्ये** शून्य गुपिते
- ✅ **आपोआप फिरवली जातात** - Azure हे हाताळते
- ✅ **संपूर्ण ऑडिट नोंद** Microsoft Entra ID लॉगमध्ये
- ✅ **केंद्रीकृत सुरक्षा** - Azure Portal मध्ये व्यवस्थापन करा
- ✅ **अनुपालनासाठी सज्ज** - सुरक्षा मानकांची पूर्तता

**उदाहरण**: पारंपरिक प्रमाणीकरण म्हणजे वेगवेगळ्या दरवाजांसाठी अनेक भौतिक चाव्या बाळगण्यासारखे आहे. व्यवस्थापित ओळख म्हणजे तुम्ही कोण आहात यावरून आपोआप प्रवेश देणारे सुरक्षा बॅज मिळण्यासारखे आहे—हरवण्याची, प्रत बनवण्याची किंवा फिरवण्याची चावीच नाही.

---

## आर्किटेक्चरचा आढावा

### व्यवस्थापित ओळखीद्वारे प्रमाणीकरणाचा प्रवाह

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

### व्यवस्थापित ओळखींचे प्रकार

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

| वैशिष्ट्य | सिस्टम-असाइन केलेली | वापरकर्ता-असाइन केलेली |
|---------|----------------|---------------|
| **जीवनचक्र** | संसाधनाशी जोडलेली | स्वतंत्र |
| **निर्मिती** | संसाधनासह आपोआप | स्वतः तयार करावी लागते |
| **हटवणे** | संसाधनासह हटवली जाते | संसाधन हटवल्यानंतरही कायम राहते |
| **सामायिकरण** | फक्त एका संसाधनासाठी | अनेक संसाधनांसाठी |
| **वापराचे उदाहरण** | सोप्या परिस्थिती | अनेक संसाधने असलेल्या गुंतागुंतीच्या परिस्थिती |
| **टेम्पलेटची निवड** | पायाभूत सुविधांमध्ये परिभाषित | पायाभूत सुविधांमध्ये परिभाषित |

---

## पूर्वतयारी

### आवश्यक साधने

मागील धड्यांमध्ये तुम्ही ही साधने आधीच स्थापित केलेली असावीत:

```bash
# Verify Azure Developer CLI
azd version
# ✅ Expected: azd version 1.0.0 or higher

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher
```

### Azure आवश्यकता

- सक्रिय Azure सदस्यता
- या परवानग्या:
  - व्यवस्थापित ओळखी तयार करणे
  - RBAC भूमिका नियुक्त करणे
  - Key Vault संसाधने तयार करणे
  - Container Apps तैनात करणे

### आवश्यक पूर्वज्ञान

तुम्ही हे पूर्ण केलेले असावे:
- [स्थापना मार्गदर्शक](../chapter-01-foundation/installation.md) - AZD सेटअप
- [AZD मूलतत्त्वे](../chapter-01-foundation/azd-basics.md) - मुख्य संकल्पना
- [कॉन्फिगरेशन व्यवस्थापन](configuration.md) - पर्यावरणीय चल

---

## धडा 1: प्रमाणीकरणाच्या पद्धती समजून घेणे

### पद्धत 1: कनेक्शन स्ट्रिंग (जुनी पद्धत - टाळा)

**हे कसे कार्य करते:**
```bash
# Connection string contains credentials
STORAGE_CONNECTION_STRING="DefaultEndpointsProtocol=https;AccountName=myaccount;AccountKey=xK7mN9pQ2wR5..."
COSMOS_CONNECTION_STRING="AccountEndpoint=https://myaccount.documents.azure.com:443/;AccountKey=C2x7..."
SQL_CONNECTION_STRING="Server=myserver.database.windows.net;User=admin;Password=P@ssw0rd..."
```

**समस्या:**
- ❌ पर्यावरणीय चलांमध्ये गुपिते दिसतात
- ❌ तैनाती प्रणालींमध्ये नोंदवली जातात
- ❌ फिरवणे कठीण
- ❌ प्रवेशाची ऑडिट नोंद नाही

**कधी वापरावे:** लक्ष्य सेवेसाठी की-आधारित प्रमाणीकरण आवश्यक असेल तेव्हा. उपलब्ध असल्यास ओळख-आधारित पद्धतीला प्राधान्य द्या; अन्यथा उत्पादन वातावरणासह, की सुरक्षितपणे साठवा आणि फिरवा.

---

### पद्धत 2: Key Vault संदर्भ (अधिक चांगली)

**हे कसे कार्य करते:**
**अपूर्ण Bicep तुकडे:** आवश्यक व्हॉल्ट फील्ड, Container App ओळख आणि तिची `configuration.secrets` नोंद दिलेली नाही. `secretRef` Container App गुपिताचे नाव दर्शवते; ते **स्वतः** Key Vault URI नाही. Key Vault वापरण्यासाठी, त्या नावाचे गुपित यासह परिभाषित करा `keyVaultUrl` आणि अधिकृत `identity`.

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

**फायदे:**
- ✅ गुपिते Key Vault मध्ये सुरक्षितपणे साठवली जातात
- ✅ गुपितांचे केंद्रीकृत व्यवस्थापन
- ✅ कोड न बदलता गुपिते फिरवता येतात

**मर्यादा:**
- ⚠️ तरीही की वापरल्या जातात/पासवर्ड
- ⚠️ Key Vault प्रवेश व्यवस्थापित करावा लागतो

**कधी वापरावे:** कनेक्शन स्ट्रिंगपासून व्यवस्थापित ओळखीकडे जाण्याची संक्रमणकालीन पायरी.

---

### पद्धत 3: व्यवस्थापित ओळख (सर्वोत्तम पद्धत)

**हे कसे कार्य करते:**
**अपूर्ण Bicep:** ओळखीचा ब्लॉक पूर्ण Container App मध्ये विलीन करा आणि द्या `storageAccount` आणि भूमिका परिभाषा. भूमिका नियुक्तीसाठी निश्चित `name`.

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

**अॅप्लिकेशन कोड:**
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

**फायदे:**
- ✅ कोडमध्ये शून्य गुपिते/कॉन्फिगरेशनमध्ये
- ✅ क्रेडेन्शियल आपोआप फिरवली जातात
- ✅ संपूर्ण ऑडिट नोंद
- ✅ RBAC-आधारित परवानग्या
- ✅ अनुपालनासाठी सज्ज

**कधी वापरावे:** Microsoft Entra प्रमाणीकरण समर्थित करणाऱ्या सेवांमध्ये प्रवेश करणाऱ्या Azure-होस्ट केलेल्या अॅप्लिकेशनसाठी याला प्राधान्य द्या.

---

### पद्धत 4: सेवा प्रिन्सिपल (CI/CD आणि ऑटोमेशन)

Azure मध्ये चालणाऱ्या संसाधनांसाठी व्यवस्थापित ओळख हा सर्वोत्तम पर्याय आहे *Azure मध्ये चालणाऱ्या संसाधनांसाठी*. पण चालणाऱ्या गोष्टींचे काय **Azure च्या बाहेर** उदाहरणार्थ, CI/CD पाइपलाइन बिल्ड एजंटवर किंवा तुमच्या लॅपटॉपवरील अशा स्क्रिप्टवर जी परस्परसंवादी लॉगिन वापरू शकत नाही? तिथे **सेवा प्रिन्सिपल** उपयोगी ठरते: स्वयंचलित प्रक्रिया जिच्या क्रेडेन्शियलद्वारे साइन इन करू शकते अशी अमानवी ओळख.

**हे कसे कार्य करते:**

संसाधन गटाच्या व्याप्तीमध्ये सेवा प्रिन्सिपल तयार करा (किमान विशेषाधिकार):

```bash
az ad sp create-for-rbac \
  --name "myapp-cicd" \
  --role contributor \
  --scopes "/subscriptions/<sub-id>/resourceGroups/<rg-name>"
```

यातून क्लायंट ID, क्लायंट सिक्रेट आणि टेनंट ID मिळतात. azd त्यांचा वापर करून परस्परसंवादी नसलेल्या पद्धतीने साइन इन करू शकते:

```bash
azd auth login \
  --client-id "<appId>" \
  --client-secret "<password>" \
  --tenant-id "<tenant>"
```

**फेडरेटेड क्रेडेन्शियलना प्राधान्य द्या (OIDC) गुपितांऐवजी.** दीर्घकाळ वैध असलेल्या क्लायंट सिक्रेटऐवजी, फेडरेटेड क्रेडेन्शियल कॉन्फिगर करा, जेणेकरून पाइपलाइन अल्पकालीन टोकन मिळवेल—गळती होण्यासारखे किंवा फिरवावे लागणारे गुपित नाही:

```bash
azd auth login \
  --client-id "<appId>" \
  --federated-credential-provider "github" \
  --tenant-id "<tenant>"
```

> `azd pipeline config` हे तुमच्यासाठी आपोआप सेट करते. CI मधील/CD मार्गदर्शकांसाठी [प्रकरण 8](../chapter-08-production/production-ai-practices.md).

**फायदे:**
- ✅ Azure च्या बाहेरही कार्य करते (बिल्ड एजंट, ऑन-प्रिमायसेस, इतर क्लाउड)
- ✅ एका भूमिकेसह एका संसाधन गटापुरती मर्यादित ठेवता येते
- ✅ फेडरेटेड (OIDC) प्रकारात साठवलेले गुपित वापरले जात नाही

**तडजोडी:**
- ⚠️ गुपितावर आधारित प्रकारासाठी काळजीपूर्वक साठवण आणि फिरवणे आवश्यक
- ⚠️ गुपित उघड झाल्यास SP जे काही करू शकतो ते सर्व करता येते—व्याप्ती मर्यादित ठेवा

**कधी वापरावे:** CI/व्यवस्थापित ओळख वापरू शकत नसलेल्या CD पाइपलाइन आणि ऑटोमेशनसाठी. नेहमी **फेडरेटेड/OIDC** प्रकाराला क्लायंट सिक्रेटपेक्षा प्राधान्य द्या; वर्कलोड Azure मध्ये चालत असल्यास व्यवस्थापित ओळखीलाच प्राधान्य द्या.

**क्रेडेन्शियल सुरक्षितपणे साठवणे:**
- गुपिते कधीही कमिट करू नका—तुमच्या पाइपलाइनचा सिक्रेट स्टोअर वापरा (GitHub Actions secrets, Azure DevOps variable groups / Key Vault).
- SP ची भूमिका आणि संसाधन गट त्याला आवश्यक असलेल्या किमान मर्यादेपर्यंत ठेवा.
- कालबाह्यता ठरवून फिरवा, किंवा OIDC वापरून गुपित पूर्णपणे काढून टाका.

---

## धडा 2: AZD सह व्यवस्थापित ओळख अंमलात आणणे

### अंमलबजावणीची टप्प्याटप्प्याने पद्धत

खालील तुकड्यांमध्ये Container App प्रकल्पात व्यवस्थापित ओळख कशी समाविष्ट करायची ते दाखवले आहे. हे **कॉपी करून लगेच चालवता येणारे स्टार्टर नाही**: Storage मॉड्यूल, संपूर्ण व्यवस्थापित पर्यावरण/रजिस्ट्रीची पायाभूत सुविधा, Dockerfile आणि पॅरामीटर फाइल हे सर्व येथे दिलेले नाहीत. कार्यरत Container Apps टेम्पलेटपासून सुरुवात करून हे नमुने त्यात विलीन करा आणि त्याचे रजिस्ट्री कॉन्फिगरेशन व सेवा टॅग जतन करा.

### प्रकल्पाची रचना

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

### 1. AZD कॉन्फिगर करा (azure.yaml)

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

### 2. पायाभूत सुविधा: व्यवस्थापित ओळख सक्षम करा

**फाइल: `infra/main.bicep`**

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

### 3. सिस्टम-असाइन केलेल्या ओळखीसह Container App

**फाइल: `infra/app/container-app.bicep`**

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

### 4. RBAC भूमिका नियुक्ती मॉड्यूल

**फाइल: `infra/core/role-assignment.bicep`**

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

### 5. व्यवस्थापित ओळख वापरणारा अॅप्लिकेशन कोड

**फाइल: `src/app.js`**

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

**फाइल: `src/package.json`**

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

### 6. तैनात करा आणि चाचणी करा

या कमांड्स फक्त तेव्हाच चालवा **नंतर** जेव्हा गहाळ पायाभूत सुविधा, Dockerfile आणि जुळणारी फाइल तुमच्या स्वतःच्या प्रकल्पात पूर्ण केली असेल. azd ला याने प्रमाणीकृत करा `main.parameters.json` ; नंतरच्या Azure CLI तपासण्यांसाठी स्वतंत्रपणे साइन इन करा `azd auth login`; नंतरच्या Azure CLI तपासण्यांसाठी स्वतंत्रपणे साइन इन करा. दाखवलेले एंडपॉइंट्स उदाहरणार्थ आहेत; सार्वजनिक वापरापूर्वी योग्य प्रवेश नियंत्रण आवश्यक आहे. `az login` दाखवलेले एंडपॉइंट्स उदाहरणार्थ आहेत; सार्वजनिक वापरापूर्वी योग्य प्रवेश नियंत्रण आवश्यक आहे.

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

**✅ अपेक्षित आउटपुट:**
```json
{
  "status": "healthy",
  "authentication": "managed-identity"
}
```

**ब्लॉब अपलोडची चाचणी:**
```bash
curl -X POST $APP_URL/upload
```

**✅ अपेक्षित आउटपुट:**
```json
{
  "success": true,
  "blobName": "file-1700404800000.txt",
  "message": "File uploaded using managed identity!"
}
```

**कंटेनर सूचीची चाचणी:**
```bash
curl $APP_URL/containers
```

**✅ अपेक्षित आउटपुट:**
```json
{
  "containers": ["uploads"],
  "count": 1,
  "message": "Containers listed using managed identity!"
}
```

---

## Azure मधील सामान्य RBAC भूमिका

### व्यवस्थापित ओळखीसाठी अंगभूत भूमिका ID

| सेवा | भूमिकेचे नाव | भूमिका ID | परवानग्या |
|---------|-----------|---------|-------------|
| **Storage** | Storage Blob Data Reader | `2a2b9908-6ea1-4ae2-8e65-a410df84e7d1` | ब्लॉब आणि कंटेनर वाचणे |
| **Storage** | Storage Blob Data Contributor | `ba92f5b4-2d11-453d-a403-e96b0029c9fe` | ब्लॉब वाचणे, लिहिणे, हटवणे |
| **Storage** | Storage Queue Data Contributor | `974c5e8b-45b9-4653-ba55-5f855dd0fb88` | क्यू वाचणे, लिहिणे, हटवणे/संदेश |
| **Key Vault** | Key Vault Secrets User | `4633458b-17de-408a-b874-0445c86b69e6` | गुपिते वाचणे |
| **Key Vault** | Key Vault Secrets Officer | `b86a8fe4-44ce-4948-aee5-eccb2c155cd7` | गुपिते वाचणे, लिहिणे, हटवणे |
| **Cosmos DB** | Cosmos DB Built-in Data Reader | `00000000-0000-0000-0000-000000000001` | Cosmos DB डेटा वाचणे |
| **Cosmos DB** | Cosmos DB Built-in Data Contributor | `00000000-0000-0000-0000-000000000002` | Cosmos DB डेटा वाचणे, लिहिणे |
| **SQL Database** | SQL DB Contributor | `9b7fa17d-e63e-47b0-bb0a-15c516ac86ec` | डेटाबेस संसाधने व्यवस्थापित करणे; SQL डेटाचा प्रवेश मिळत नाही |
| **Service Bus** | Azure Service Bus Data Owner | `090c5cfd-751d-490a-894a-3ce6f1109419` | संदेश पाठवणे, प्राप्त करणे, व्यवस्थापित करणे |

### भूमिका ID कसे शोधायचे

वरील Cosmos DB for NoSQL चे दोन ID हे **मूळ Cosmos डेटा-प्लेन भूमिका परिभाषा आहेत**, Azure RBAC सदस्यता भूमिका ID नाहीत. त्यांची नियुक्ती याने करा `az cosmosdb sql role assignment create` (किंवा `Microsoft.DocumentDB/databaseAccounts/sqlRoleAssignments`)याने नाही `az role assignment create`. SQL डेटाच्या प्रवेशासाठी Entra डेटाबेस वापरकर्ता आणि SQL परवानग्या आवश्यक आहेत.

```bash
# List all built-in roles
az role definition list --query "[].{Name:roleName, ID:name}" --output table

# Search for specific role
az role definition list --query "[?contains(roleName, 'Storage Blob')].{Name:roleName, ID:name}" --output table

# Get role details
az role definition list --name "Storage Blob Data Contributor"
```

---

## प्रात्यक्षिक सराव

**तिन्ही सरावांसाठी एकत्रीकरणाची पूर्वतयारी:** तुमच्या स्वतःच्या प्रकल्पातील कार्यरत Container App टेम्पलेट, त्याच्याशी जुळणारी Bicep संसाधने, Azure CLI/azd साइन-इन आणि आवश्यक भूमिका नियुक्त करण्याचा अधिकार. हे मार्गदर्शित रूपांतर आहेत, स्वतंत्रपणे स्थानिक पातळीवर चालणारे स्टार्टर नाहीत; नमुना संसाधनांची नावे तुमच्या तैनात केलेल्या नावांनी बदला.

### सराव 1: विद्यमान अॅपसाठी व्यवस्थापित ओळख सक्षम करा ⭐⭐ (मध्यम)

**उद्दिष्ट**: विद्यमान Container App तैनातीमध्ये व्यवस्थापित ओळख जोडा

**परिस्थिती**: तुमच्याकडे कनेक्शन स्ट्रिंग वापरणारे Container App आहे. ते व्यवस्थापित ओळख वापरण्यासाठी बदला.

**सुरुवातीची स्थिती**: या कॉन्फिगरेशनसह Container App:

```bicep
// ❌ Current: Using connection string
env: [
  {
    name: 'STORAGE_CONNECTION_STRING'
    secretRef: 'storage-connection'
  }
]
```

**टप्पे**:

1. **Bicep मध्ये व्यवस्थापित ओळख सक्षम करा:**

```bicep
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'myapp'
  identity: {
    type: 'SystemAssigned'  // Add this
  }
  // ... rest of configuration
}
```

2. **Storage प्रवेश द्या:**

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

3. **अॅप्लिकेशन कोड अद्ययावत करा:**

**आधी (कनेक्शन स्ट्रिंग):**
```javascript
const { BlobServiceClient } = require('@azure/storage-blob');

const blobServiceClient = BlobServiceClient.fromConnectionString(
  process.env.STORAGE_CONNECTION_STRING
);
```

**नंतर (व्यवस्थापित ओळख):**
```javascript
const { DefaultAzureCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');

const credential = new DefaultAzureCredential();
const blobServiceClient = new BlobServiceClient(
  `https://${process.env.STORAGE_ACCOUNT_NAME}.blob.core.windows.net`,
  credential
);
```

4. **पर्यावरणीय चल अद्ययावत करा:**

```bicep
env: [
  {
    name: 'STORAGE_ACCOUNT_NAME'
    value: storageAccountName  // Just the name, no secrets!
  }
  // Remove STORAGE_CONNECTION_STRING
]
```

5. **तैनात करा आणि चाचणी करा:**

```bash
# Redeploy
azd up

# Test that it still works
APP_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail -X POST "$APP_URL/upload"
```

**✅ यशाचे निकष:**
- ✅ अॅप्लिकेशन त्रुटींशिवाय तैनात होते
- ✅ Storage ऑपरेशन्स कार्य करतात (अपलोड, सूची पाहणे, डाउनलोड)
- ✅ पर्यावरणीय चलांमध्ये कोणत्याही कनेक्शन स्ट्रिंग नाहीत
- ✅ Azure Portal मधील "Identity" ब्लेडमध्ये ओळख दिसते

**पडताळणी:**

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

**वेळ**: 20–30 मिनिटे

---

### सराव 2: वापरकर्ता-असाइन केलेल्या ओळखीने अनेक सेवांचा प्रवेश ⭐⭐⭐ (प्रगत)

**उद्दिष्ट**: अनेक Container Apps मध्ये सामायिक केलेली वापरकर्ता-असाइन केलेली ओळख तयार करा

**परिस्थिती**: तुमच्या 3 मायक्रोसर्व्हिसना एकाच Storage खाते आणि Key Vault मध्ये प्रवेश हवा आहे.

**टप्पे**:

1. **वापरकर्ता-असाइन केलेली ओळख तयार करा:**

**फाइल: `infra/core/identity.bicep`**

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

2. **वापरकर्ता-असाइन केलेल्या ओळखीला भूमिका नियुक्त करा:**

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

3. **अनेक Container Apps ला एकच ओळख द्या:**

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

4. **ॲप्लिकेशन कोड (सर्व सेवा एकच पद्धत वापरतात):**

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

प्रत्येक Container App चे रनटाइम सेट करा `AZURE_CLIENT_ID` यावर `userIdentity.outputs.clientId` आणि `STORAGE_ACCOUNT_NAME` तसेच Bicep मध्ये तुमच्या स्टोरेजच्या नावावर सेट करा. केवळ ओळख नियुक्त केल्याने किंवा `azd env set` चालवल्याने या रनटाइम मूल्यांचे कॉन्फिगरेशन होत नाही.

5. **डिप्लॉय करा आणि पडताळणी करा:**

```bash
azd up

# Test all services can access storage
# Replace with the actual ingress URLs reported for your three services
curl --fail -X POST "$API_GATEWAY_URL/upload"
curl --fail -X POST "$PRODUCT_SERVICE_URL/upload"
curl --fail -X POST "$ORDER_SERVICE_URL/upload"
```

**✅ यशाचे निकष:**
- ✅ 3 सेवांमध्ये एकच ओळख सामायिक केली आहे
- ✅ सर्व सेवा Storage आणि Key Vault मध्ये प्रवेश करू शकतात
- ✅ एखादी सेवा हटवली तरी ओळख कायम राहते
- ✅ परवानग्यांचे केंद्रीकृत व्यवस्थापन

**वापरकर्ता-नियुक्त ओळखीचे फायदे:**
- व्यवस्थापित करण्यासाठी एकच ओळख
- सर्व सेवांमध्ये एकसमान परवानग्या
- सेवा हटवल्यानंतरही कायम राहते
- गुंतागुंतीच्या आर्किटेक्चरसाठी अधिक उपयुक्त

**वेळ**: 30-40 मिनिटे

---

### व्यायाम 3: Key Vault गुपितांचे रोटेशन लागू करा ⭐⭐⭐ (प्रगत)

**उद्दिष्ट**: तृतीय-पक्ष API की Key Vault मध्ये साठवा आणि managed identity वापरून त्यांचा वापर करा

**परिस्थिती**: तुमच्या ॲपला बाह्य API कॉल करायचा आहे (OpenAI, Stripe, SendGrid) आणि त्यासाठी API की आवश्यक आहेत.

**पायऱ्या**:

1. **RBAC सह Key Vault तयार करा:**

**फाइल: `infra/core/keyvault.bicep`**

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

2. **Key Vault मध्ये गुपिते साठवा:**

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

3. **गुपिते मिळवण्यासाठी ॲप्लिकेशन कोड:**

**फाइल: `src/config.js`**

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

4. **ॲप्लिकेशनमध्ये गुपिते वापरा:**

**फाइल: `src/app.js`**

हा **बदली ॲप्लिकेशन कोडचा भाग** यासाठी `npm install openai`एक वास्तविक तृतीय-पक्ष की, वापरता येण्याजोगे मॉडेल आणि तुमच्या कार्यरत प्रकल्पातील इन्फ्रास्ट्रक्चर आवश्यक आहे. हा OpenAI ला थेट कॉल करतो; Azure OpenAI deployment ला नाही. खालील प्लेसहोल्डर की विनंतीला अधिकृतता देत नाहीत.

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

5. **डिप्लॉय करा आणि चाचणी घ्या:**

```bash
azd up

# Test that API keys work
curl -X POST https://myapp.azurecontainerapps.io/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello AI"}'
```

**✅ यशाचे निकष:**
- ✅ कोडमध्ये किंवा पर्यावरणीय व्हेरिएबल्समध्ये API की नाहीत
- ✅ ॲप्लिकेशन Key Vault मधून की मिळवते
- ✅ तृतीय-पक्ष API योग्यरीत्या कार्य करतात
- ✅ कोडमध्ये बदल न करता की फिरवता येतात

**गुपित फिरवा:**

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

**वेळ**: 25-35 मिनिटे

---

## ज्ञान पडताळणी

### 1. प्रमाणीकरणाच्या पद्धती ✓

तुमचे आकलन तपासा:

- [ ] **प्र.१**: प्रमाणीकरणाच्या तीन मुख्य पद्धती कोणत्या? 
  - **उ.**: कनेक्शन स्ट्रिंग्ज (जुनी पद्धत)Key Vault संदर्भ (संक्रमणकालीन)Managed Identity (सर्वोत्तम)

- [ ] **प्र.२**: कनेक्शन स्ट्रिंग्जपेक्षा managed identity अधिक चांगली का आहे?
  - **उ.**: कोडमध्ये गुपिते नसतात, स्वयंचलित रोटेशन, संपूर्ण ऑडिट ट्रेल, RBAC परवानग्या

- [ ] **प्र.३**: सिस्टम-नियुक्त ओळखीऐवजी वापरकर्ता-नियुक्त ओळख कधी वापराल?
  - **उ.**: अनेक संसाधनांमध्ये ओळख सामायिक करायची असल्यास किंवा ओळखीचे जीवनचक्र संसाधनाच्या जीवनचक्रापासून स्वतंत्र असल्यास

**प्रत्यक्ष पडताळणी:**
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

### 2. RBAC आणि परवानग्या ✓

तुमचे आकलन तपासा:

- [ ] **प्र.१**: "Storage Blob Data Contributor" ची भूमिका ID काय आहे?
  - **उ.**: `ba92f5b4-2d11-453d-a403-e96b0029c9fe`

- [ ] **प्र.२**: "Key Vault Secrets User" कोणत्या परवानग्या देते?
  - **उ.**: गुपितांचा फक्त-वाचन प्रवेश (तयार करणे, अद्ययावत करणे किंवा हटवणे शक्य नाही)

- [ ] **प्र.३**: Container App ला Azure SQL मध्ये प्रवेश कसा द्याल?
  - **उ.**: Microsoft Entra प्रमाणीकरण कॉन्फिगर करा, ओळख डेटाबेस वापरकर्ता म्हणून तयार करा आणि आवश्यक SQL परवानग्या द्या. "SQL DB Contributor" फक्त Azure संसाधने व्यवस्थापित करते; ती क्वेरी अधिकृत करत नाही.

**प्रत्यक्ष पडताळणी:**
```bash
# Find specific role
az role definition list --name "Storage Blob Data Contributor"

# Check what roles are assigned to your identity
PRINCIPAL_ID=$(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv)
az role assignment list --assignee $PRINCIPAL_ID --output table
```

---

### 3. Key Vault एकत्रीकरण ✓

तुमचे आकलन तपासा:

- [ ] **प्र.१**: ऍक्सेस पॉलिसींऐवजी Key Vault साठी RBAC कसे सुरू कराल?
  - **उ.**: Bicep मध्ये `enableRbacAuthorization: true` सेट करा

- [ ] **प्र.२**: managed identity प्रमाणीकरण कोणती Azure SDK लायब्ररी हाताळते?
  - **उ.**: `@azure/identity` यासह `DefaultAzureCredential` क्लास

- [ ] **प्र.३**: Key Vault गुपिते किती काळ कॅशेमध्ये राहतात?
  - **उ.**: ॲप्लिकेशनवर अवलंबून; स्वतःची कॅशिंग रणनीती लागू करा

**प्रत्यक्ष पडताळणी:**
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

## सुरक्षा सर्वोत्तम पद्धती

### ✅ करा:

1. **उत्पादन वातावरणात नेहमी managed identity वापरा**
   ```bicep
   identity: {
     type: 'SystemAssigned'
   }
   ```

2. **किमान विशेषाधिकाराच्या RBAC भूमिका वापरा**
   - शक्य असेल तेव्हा "Reader" भूमिका वापरा
   - आवश्यक नसल्यास "Owner" किंवा "Contributor" टाळा

3. **तृतीय-पक्ष की Key Vault मध्ये साठवा**
   ```javascript
   const apiKey = await secretClient.getSecret('ThirdPartyApiKey');
   ```

4. **ऑडिट लॉगिंग सुरू करा** (आंशिक संसाधनाचा भाग; तुमच्या vault आणि workspace घोषणांमध्ये विलीन करा)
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

5. **dev साठी वेगवेगळ्या ओळखी वापरा/staging/prod**
   ```bash
   azd env new dev
   azd env new staging
   azd env new prod
   ```

6. **गुपिते नियमितपणे फिरवा**
   - Key Vault गुपितांसाठी कालबाह्यता तारखा सेट करा
   - Azure Functions वापरून रोटेशन स्वयंचलित करा

### ❌ करू नका:

1. **गुपिते कधीही कोडमध्ये थेट लिहू नका**
   ```javascript
   // ❌ BAD
   const apiKey = "sk-proj-xxxxxxxxxxxxx";
   ```

2. **उत्पादन वातावरणात कनेक्शन स्ट्रिंग्ज वापरू नका**
   ```javascript
   // ❌ BAD
   BlobServiceClient.fromConnectionString(process.env.STORAGE_CONNECTION_STRING)
   ```

3. **अतिरिक्त परवानग्या देऊ नका**
   ```bicep
   // ❌ BAD - too much access
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8e3af657-a8ff-443c-a75c-2fe8c4bcb635')
   
   // ✅ GOOD - least privilege
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '2a2b9908-6ea1-4ae2-8e65-a410df84e7d1')
   ```

4. **गुपिते लॉग करू नका**
   ```javascript
   // ❌ BAD
   console.log('API Key:', apiKey);
   
   // ✅ GOOD
   console.log('API Key retrieved successfully');
   ```

5. **उत्पादन ओळखी वेगवेगळ्या वातावरणांमध्ये सामायिक करू नका**
   ```bicep
   // ❌ BAD - same identity for dev and prod
   // ✅ GOOD - separate identities per environment
   ```

---

## समस्यानिवारण मार्गदर्शक

### समस्या: Azure Storage मध्ये प्रवेश करताना "Unauthorized"

**लक्षणे:**
```
Error: Unauthorized (403)
AuthorizationPermissionMismatch: This request is not authorized to perform this operation
```

**निदान:**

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

**उपाय:**

1. **योग्य RBAC भूमिका द्या:**
```bash
STORAGE_ID=$(az storage account show --name mystorageaccount --resource-group rg-myapp --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Storage Blob Data Contributor" \
  --scope $STORAGE_ID
```

2. **प्रसार होईपर्यंत प्रतीक्षा करा (यासाठी 5-10 मिनिटे लागू शकतात):**
```bash
# Check role assignment status
az role assignment list --assignee $PRINCIPAL_ID --scope $STORAGE_ID
```

3. **ॲप्लिकेशन कोड योग्य क्रेडेन्शियल वापरतो याची पडताळणी करा:**
```javascript
// Make sure you're using DefaultAzureCredential
const credential = new DefaultAzureCredential();
```

---

### समस्या: Key Vault मध्ये प्रवेश नाकारला

**लक्षणे:**
```
Error: Forbidden (403)
The user, group or application does not have secrets get permission
```

**निदान:**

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

**उपाय:**

1. **Key Vault वर RBAC सुरू करा:**
```bash
az keyvault update \
  --name $KV_NAME \
  --enable-rbac-authorization true
```

2. **Key Vault Secrets User भूमिका द्या:**
```bash
KV_ID=$(az keyvault show --name $KV_NAME --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Key Vault Secrets User" \
  --scope $KV_ID
```

---

### समस्या: DefaultAzureCredential स्थानिक पातळीवर अयशस्वी होते

**लक्षणे:**
```
Error: DefaultAzureCredential failed to retrieve a token
CredentialUnavailableError: No credential available
```

**निदान:**

```bash
# Check if you're logged in
az account show

# Check Azure CLI authentication
az ad signed-in-user show
```

**उपाय:**

1. **Azure CLI मध्ये लॉग इन करा:**
```bash
az login
```

2. **Azure subscription सेट करा:**
```bash
az account set --subscription "Your Subscription Name"
```

3. **स्थानिक विकासासाठी पर्यावरणीय व्हेरिएबल्स वापरा:**
```bash
export AZURE_TENANT_ID="your-tenant-id"
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
```

4. **किंवा स्थानिक पातळीवर वेगळे क्रेडेन्शियल वापरा:**
```javascript
const { DefaultAzureCredential, AzureCliCredential } = require('@azure/identity');

// Use AzureCliCredential for local dev
const credential = process.env.NODE_ENV === 'production' 
  ? new DefaultAzureCredential()
  : new AzureCliCredential();
```

---

### समस्या: भूमिका नियुक्तीचा प्रसार होण्यास खूप वेळ लागतो

**लक्षणे:**
- भूमिका यशस्वीरीत्या नियुक्त केली
- तरीही 403 त्रुटी येत आहेत
- काही वेळा प्रवेश मिळतो, काही वेळा नाही (कधी चालते, कधी चालत नाही)

**स्पष्टीकरण:**
Azure RBAC बदलांचा जागतिक स्तरावर प्रसार होण्यासाठी 5-10 मिनिटे लागू शकतात.

**उपाय:**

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

## खर्चाचा विचार

### Managed Identity चे खर्च

| संसाधन | खर्च |
|----------|------|
| **Managed Identity** | 🆓 **मोफत** - कोणतेही शुल्क नाही |
| **RBAC भूमिका नियुक्त्या** | 🆓 **मोफत** - कोणतेही शुल्क नाही |
| **Microsoft Entra ID टोकन विनंत्या** | 🆓 **मोफत** - समाविष्ट |
| **Key Vault ऑपरेशन्स** | $10,000 ऑपरेशन्ससाठी 0.03 |
| **Key Vault गुपितांचा साठा** | सध्याचे दर तपासा; प्रत्येक गुपितासाठी मासिक साठवण शुल्क आहे असे गृहीत धरू नका |

**managed identity मुळे खर्चाची बचत होते::**
- ✅ सेवा-ते-सेवा प्रमाणीकरणासाठी Key Vault ऑपरेशन्सची गरज संपते
- ✅ सुरक्षा घटना कमी होतात (क्रेडेन्शियल्स लीक होत नाहीत)
- ✅ कार्यभार कमी होतो (हाताने रोटेशन करावे लागत नाही)

ॲप्लिकेशन विनंत्यांची संख्या आणि Key Vault ऑपरेशन्सची संख्या सारखी नसते: कॅशिंग आणि रोटेशनच्या पद्धती गुपित वाचनाचा खर्च ठरवतात. ओळख वापरल्याने संगणकीय/आणि साठवणुकीचे शुल्क नाहीसे होत नाही. तुमच्या प्रदेशासाठी मासिक बचतीचा अंदाज केवळ विनंत्यांच्या संख्येवरून न काढता [Key Vault चे दर](https://azure.microsoft.com/pricing/details/key-vault/) आणि Azure Pricing Calculator तपासा.

---

## अधिक जाणून घ्या

### अधिकृत दस्तऐवजीकरण
- [Azure Managed Identity](https://learn.microsoft.com/entra/identity/managed-identities-azure-resources/overview)
- [Azure RBAC](https://learn.microsoft.com/azure/role-based-access-control/overview)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/overview)
- [DefaultAzureCredential](https://learn.microsoft.com/dotnet/api/azure.identity.defaultazurecredential)

### SDK दस्तऐवजीकरण
- [@azure/identity (Node.js)](https://www.npmjs.com/package/@azure/identity)
- [Azure.Identity (C#)](https://www.nuget.org/packages/Azure.Identity/)
- [azure-identity (Python)](https://pypi.org/project/azure-identity/)

### या अभ्यासक्रमातील पुढील पायऱ्या
- ← मागील: [कॉन्फिगरेशन व्यवस्थापन](configuration.md)
- → पुढील: [कोड म्हणून इन्फ्रास्ट्रक्चर](../chapter-04-infrastructure/README.md)
- 🏠 [अभ्यासक्रमाचे मुख्यपृष्ठ](../../README.md)

### संबंधित उदाहरणे
- [Microsoft Foundry Models चॅटचे उदाहरण](../../../../examples/azure-openai-chat) - Microsoft Foundry Models साठी managed identity वापरते
- [मायक्रोसर्व्हिसेसचे उदाहरण](../../../../examples/microservices) - अनेक सेवांसाठीचे प्रमाणीकरण नमुने

---

## सारांश

**तुम्ही शिकलात:**
- ✅ प्रमाणीकरणाच्या तीन पद्धती (कनेक्शन स्ट्रिंग्ज, Key Vault, managed identity)
- ✅ AZD मध्ये managed identity कशी सुरू आणि कॉन्फिगर करावी
- ✅ Azure सेवांसाठी RBAC भूमिका नियुक्त्या
- ✅ तृतीय-पक्ष गुपितांसाठी Key Vault एकत्रीकरण
- ✅ वापरकर्ता-नियुक्त आणि सिस्टम-नियुक्त ओळखी
- ✅ सुरक्षा सर्वोत्तम पद्धती आणि समस्यानिवारण

**मुख्य मुद्दे:**
1. **उत्पादन वातावरणात नेहमी managed identity वापरा** - शून्य गुपिते, स्वयंचलित रोटेशन
2. **किमान विशेषाधिकाराच्या RBAC भूमिका वापरा** - फक्त आवश्यक परवानग्या द्या
3. **तृतीय-पक्ष की Key Vault मध्ये साठवा** - गुपितांचे केंद्रीकृत व्यवस्थापन
4. **प्रत्येक वातावरणासाठी स्वतंत्र ओळखी ठेवा** - dev, staging, prod यांचे विलगीकरण
5. **ऑडिट लॉगिंग सुरू करा** - कोणी कशात प्रवेश केला ते नोंदवा

**पुढील पायऱ्या:**
1. वरील व्यावहारिक व्यायाम पूर्ण करा
2. सध्याचे ॲप कनेक्शन स्ट्रिंग्जवरून managed identity कडे स्थलांतरित करा
3. नवशिक्यांसाठीच्या डिप्लॉयमेंट प्रक्रियेचा पुन्हा आढावा घ्या: [पहिला प्रकल्प](../chapter-01-foundation/first-project.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->