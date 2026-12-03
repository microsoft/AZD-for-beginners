# प्रमाणिकरण ढाँचा र व्यवस्थापन गरिएको पहिचान

⏱️ **अनुमानित समय**: ४५-६० मिनेट पढ्न; अभ्यासहरू एकीकृत गर्न थप समय छुट्याउनुहोस् | 💰 **लागत प्रभाव**: पहिचान/RBAC निःशुल्क छन्; तैनाथ कम्प्युट, भण्डारण, र की भल्ट बिल योग्य छन् | ⭐ **जटिलता**: मध्यम

> समीक्षा गरिएको छ `azd 1.37.2` (नोभेम्बर 2026) अनुसार। यो पाठमा **उदाहरणात्मक एकीकरण खण्डहरू छन्, पूर्ण डाउनलोड गर्न मिल्ने `secure-app` टेम्प्लेट होइन**। सन्दर्भित फाइलहरू सिर्जना गर्नुहोस्, मेल खाने पूर्वाधार उपलब्ध गराउनुहोस्, र तैनाथ गर्नु अघि प्लेसहोल्डरहरू प्रतिस्थापन गर्नुहोस्। समीक्षा अवधिमा कुनै Azure स्रोतहरू सुरक्षित गरिएनन्।

**📚 सिकाइ मार्ग:**
- ← अघिल्लो: [कन्फिगरेसन व्यवस्थापन](configuration.md) - वातावरण चर र गोप्य सूचनाहरू व्यवस्थापन
- 🎯 **तपाईं यहाँ हुनुहुन्छ**: प्रमाणीकरण र सुरक्षा (प्रबन्धित पहिचान, की भण्डार, सुरक्षित ढाँचाहरू)
- → अर्को: [पूर्वाधारलाई कोडको रूपमा](../chapter-04-infrastructure/README.md) - स्रोतहरू सुरक्षित गर्नु र तैनाथ गर्नुहोस्
- 🏠 [पाठ्यक्रम घर](../../README.md)

---

## तपाईं के सिक्नुहुनेछ

यो पाठ पूरा गरेर, तपाईं:
- Azure प्रमाणीकरण ढाँचाहरू बुझ्नुहुनेछ (कीहरू, कनेक्शन स्ट्रिङहरू, प्रबन्धित पहिचान)
- पासवर्डरहित प्रमाणीकरणका लागि **प्रबन्धित पहिचान** कार्यान्वयन गर्नुहोस्
- **Azure Key Vault** एकीकरणसँग गोप्य सूचनाहरू सुरक्षित गर्नुहोस्
- AZD तैनाथहरूको लागि **भूमिका-आधारित पहुँच नियन्त्रण (RBAC)** कन्फिगर गर्नुहोस्
- कन्टेनर अनुप्रयोगहरू र Azure सेवाहरूमा सुरक्षा उत्कृष्ट अभ्यासहरू लागू गर्नुहोस्
- की-आधारितबाट पहिचान-आधारित प्रमाणीकरणमा माइग्रेट गर्नुहोस्

## किन प्रबन्धित पहिचान महत्वपूर्ण छ

### समस्या: परम्परागत प्रमाणीकरण

**प्रबन्धित पहिचन अघि:**
```javascript
// ❌ SECURITY RISK: Hardcoded secrets in code
const connectionString = "Server=mydb.database.windows.net;User=admin;Password=P@ssw0rd123";
const storageKey = "xK7mN9pQ2wR5tY8uI0oP3aS6dF1gH4jK...";
const cosmosKey = "C2x7B9n4M1p8Q5w3E6r0T2y5U8i1O4p7...";
```

**समस्या:**
- 🔴 कोड, कन्फिग फाइलहरू, वातावरण चरहरूमा **सार्वजनिक भएका गोप्य सूचनाहरू**
- 🔴 **प्रमाणीपत्र घुमाव** को लागि कोड परिवर्तन र पुनः तैनाथ आवश्यक
- 🔴 **अडिटका दुःस्वप्नहरू** - कसले के पहुँच गर्यो, कहिले?
- 🔴 **फैलावट** - धेरै प्रणालीहरूमा गोप्य सूचनाहरू विभाजित
- 🔴 **अनुरूपता जोखिमहरू** - सुरक्षा अडिटहरू असफल

### समाधान: प्रबन्धित पहिचान

**प्रबन्धित परिचयपछाडि:**
```javascript
// ✅ SECURE: No secrets in code
const credential = new DefaultAzureCredential();
const client = new BlobServiceClient(
  "https://mystorageaccount.blob.core.windows.net",
  credential  // Azure automatically handles authentication
);
```

**फाइदाहरू:**
- ✅ **कोड वा कन्फिगरेसनमा शून्य सुरक्षा विवरणहरू**
- ✅ **स्वचालित रोटेशन** - Azure ले यसको व्यवस्था गर्दछ
- ✅ **पूर्ण अडिट ट्रेल** Microsoft Entra ID लगहरूमा
- ✅ **केन्द्रियकृत सुरक्षा** - Azure पोर्टलमा व्यवस्थापन गर्नुहोस्
- ✅ **अनुपालन तयार** - सुरक्षा मापदण्डहरू पूरा गर्दछ

**उपमा**: परम्परागत प्रमाणिकरण धेरै विभिन्न ढोकाहरूका लागि भौतिक साँचाहरू लिएर हिँड्न जस्तै हो। प्रबन्धित परिचय भनेको तपाईं को हुनुहुन्छ भन्ने आधारमा स्वचालित रूपमा पहुँच दिने सुरक्षा ब्याज जस्तो हो—केही साँचाहरू गुमाउन, नक्कल गर्न वा रोटेट गर्न पर्ने छैन।

---

## वास्तुकला अवलोकन

### प्रबन्धित परिचय सहितको प्रमाणीकरण प्रवाह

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

### प्रबन्धित परिचयका प्रकारहरू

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

| सुविधा | सिस्टम-निर्धारित | प्रयोगकर्ता-निर्धारित |
|---------|----------------|---------------|
| **जीवनचक्र** | स्रोतसँग जोडिएको | स्वतन्त्र |
| **निर्माण** | स्रोतसँग स्वतः | म्यानुअल निर्माण |
| **मेटिने/हटाउने** | स्रोतसँग मेटिन्छ | स्रोत मेटाइएपछिको लागि जारी |
| **साझेदारी** | एउटै स्रोत मात्र | बहु स्रोतहरू |
| **प्रयोग केस** | सरल परिदृश्यहरू | जटिल बहु-स्रोत परिदृश्यहरू |
| **टेम्प्लेट छनोट** | पूर्वाधारमा परिभाषित | पूर्वाधारमा परिभाषित |

---

## आवश्यकताहरू

### आवश्यक उपकरणहरू

तपाईंसँग यसअघि सिकाइ अनुसार यी पहिले नै स्थापना भइसकेको हुनु पर्छ:

```bash
# Verify Azure Developer CLI
azd version
# ✅ Expected: azd version 1.0.0 or higher

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher
```

### Azure आवश्यकताहरू

- सक्रिय Azure सेवाग्राही
- अनुमति:
  - प्रबन्धित परिचय बनाउन
  - RBAC भूमिका दिइनु
  - Key Vault स्रोतहरू बनाउन
  - कन्टेनर एप्स तैनाथ गर्न

### ज्ञान आवश्यकताहरू

तपाईले पूरा गरिसक्नुभएको हुनु पर्छ:
- [स्थापना मार्गदर्शिका](../chapter-01-foundation/installation.md) - AZD सेटअप
- [AZD आधारभूत](../chapter-01-foundation/azd-basics.md) - मुख्य अवधारणाहरू
- [कन्फिगरेसन व्यवस्थापन](configuration.md) - वातावरण चरहरू

---

## पाठ १: प्रमाणीकरण ढाँचाहरू बुझ्नुहोस्

### ढाँचा १: कनेक्शन स्ट्रिङहरू (पुरानो - जोगिनुहोस्)

**यो कसरी काम गर्छ:**
```bash
# Connection string contains credentials
STORAGE_CONNECTION_STRING="DefaultEndpointsProtocol=https;AccountName=myaccount;AccountKey=xK7mN9pQ2wR5..."
COSMOS_CONNECTION_STRING="AccountEndpoint=https://myaccount.documents.azure.com:443/;AccountKey=C2x7..."
SQL_CONNECTION_STRING="Server=myserver.database.windows.net;User=admin;Password=P@ssw0rd..."
```

**समस्याहरू:**
- ❌ वातावरण चरहरूमा गोप्य कुरा देखिन्छन्
- ❌ लग इन गरिएको वितरण प्रणालीहरूमा
- ❌ घुमाउने गाह्रो छ
- ❌ पहुँचको लेखा परीक्षण छैन

**कहिले प्रयोग गर्ने:** जब लक्ष्य सेवा कुञ्जी-आधारित प्रमाणीकरण आवश्यक हुन्छ। समर्थित भएमा पहिचान प्राथमिकता दिनुहोस्; अन्यथा कुञ्जीहरू सुरक्षित रूपमा संग्रह गर्नुहोस् र घुमाउनुहोस्, उत्पादनमा समेत।

---

### ढाँचा २: कुञ्जी वाल्ट सन्दर्भहरू (राम्रो)

**यो कसरी काम गर्छ:**
**आंशिक बाइसेप टुक्राहरू:** आवश्यक भल्ट क्षेत्रहरू, कन्टेनर एप पहिचान, र यसको `configuration.secrets` प्रवेश बन्द गरिएको छ। `secretRef` कन्टेनर एप गुप्त नाम दिन्छ; यो **आफैले होइन** कुञ्जी वाल्ट URI। कुञ्जी वाल्ट प्रयोग गर्न, त्यो नामित गुप्तलाई `keyVaultUrl` र एक अधिकृत `identity` संग परिभाषित गर्नुहोस्।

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

**फाइदाहरू:**
- ✅ कुञ्जी वाल्टमा गोप्य कुरा सुरक्षित रूपमा संग्रह गरिएको
- ✅ केन्द्रीयकृत गुप्त व्यवस्थापन
- ✅ कोड परिवर्तन बिना घुमाउने

**सीमाहरू:**
- ⚠️ अझै कुञ्जी/पासवर्डहरू प्रयोग गर्दै
- ⚠️ कुञ्जी वाल्ट पहुँच व्यवस्थापन आवश्यक

**कहिले प्रयोग गर्ने:** कनेक्शन स्ट्रिङहरूबाट व्यवस्थापन गरिएको पहिचानमा रूपान्तरण चरण।

---

### ढाँचा ३: व्यवस्थापित पहिचान (सर्वोत्तम अभ्यास)

**यो कसरी काम गर्छ:**
**आंशिक बाइसेप:** पहिचान ब्लकलाई पूर्ण कन्टेनर एपमा विलय गर्नुहोस् र `storageAccount` र भूमिका परिभाषा प्रदान गर्नुहोस्। भूमिका असाइनमेन्टलाई पनि एक निर्धारणीय `name` आवश्यक छ।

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

**अनुप्रयोग कोड:**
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

**फाइदाहरू:**
- ✅ कोड/कन्फिगमा शून्य गोप्य कुरा
- ✅ स्वचालित क्रेडेन्शियल घुमाउने
- ✅ पूर्ण लेखा परीक्षण
- ✅ RBAC आधारित अनुमति
- ✅ अनुपालन तयार

**कहिले प्रयोग गर्ने:** Microsoft Entra प्रमाणीकरण समर्थन गर्ने सेवाहरू पहुँच गर्ने Azure-होस्टेड अनुप्रयोगहरूका लागि प्राथमिकता दिनुहोस्।

---

### ढाँचा ४: सेवा प्रमुखहरू (CI/CD र स्वचालन)

व्यवस्थापित पहिचान Azure भित्र चल्ने स्रोतहरूको लागि सुनौलो मानक हो। तर Azure बाहिर चल्ने चीजहरू - जस्तै निर्माण एजेन्टमा CI/CD पाइपलाइन, वा तपाईंको ल्यापटपमा स्क्रिप्ट जसले तपाईंको अन्तरक्रियात्मक लगइन प्रयोग गर्न सक्दैन? त्यहीँ सेवा प्रमुख आउँछ: आफ्नै क्रेडेन्शियलहरू भएको गैर-मानव पहिचान जसलाई स्वचालित प्रक्रिया साइन इन गर्न सक्छ।

**यो कसरी काम गर्छ:**

स्रोत समूहसम्म सीमित सेवा प्रमुख सिर्जना गर्नुहोस् (सर्वन्यून विशेषाधिकार):

```bash
az ad sp create-for-rbac \
  --name "myapp-cicd" \
  --role contributor \
  --scopes "/subscriptions/<sub-id>/resourceGroups/<rg-name>"
```

यसले क्लाइन्ट ID, क्लाइन्ट गोप्य, र टेनन्ट ID मुद्रण गर्छ। azd तिनीहरू सँग गैर-इन्टरएक्टिभ रुपमा साइन इन गर्न सक्छ:

```bash
azd auth login \
  --client-id "<appId>" \
  --client-secret "<password>" \
  --tenant-id "<tenant>"
```

**गोप्य कुराभन्दा संघीय क्रेडेन्शियल (OIDC) प्राथमिकता दिनुहोस्।** लामो समयसम्म रहने क्लाइन्ट गोप्यको सट्टा, संघीय क्रेडेन्शियल कन्फिगर गर्नुहोस् ताकि पाइपलाइनले छोटो समयको टोकन साटासाट गरोस - चुहावट वा घुमाउने कुनै गोप्य कुरा छैन:

```bash
azd auth login \
  --client-id "<appId>" \
  --federated-credential-provider "github" \
  --tenant-id "<tenant>"
```

> `azd pipeline config` यसलाई स्वतः आपको सेटअप गर्छ। [अध्याय ८](../chapter-08-production/production-ai-practices.md) मा CI/CD वाकथ्रूहरू हेर्नुहोस्।

**फाइदाहरू:**
- ✅ Azure बाहिर पनि काम गर्छ (build agents, on-prem, अन्य क्लाउडहरूमा)
- ✅ एक रोलसहित एकल स्रोत समूहमा सीमित गर्न सकिन्छ
- ✅ संघीय (OIDC) भेरियन्टले कुनै पनि भण्डारित गोप्य सन्देश प्रयोग गर्दैन

**व्यापारिक सन्तुलनहरू:**
- ⚠️ गोप्य-संलग्न भेरियन्टले सावधानीपूर्वक भण्डारण र घुमाव आवश्यक पर्छ
- ⚠️ गोप्य सन्देश चुहिएमा SP ले जुनसुकै कुरा गर्न सक्छ—सीमाहरू कडा राख्नुहोस्

**कहिले प्रयोग गर्ने:** CI/CD पाइपलाइनहरू र स्वत: सञ्चालनहरू जसले प्रबंधित पहिचान प्रयोग गर्न सक्दैन। सधैं **संघीय/OIDC** भेरियन्टलाई क्लायंट गोप्य सन्देशभन्दा प्राथमिकता दिनुहोस्, र जब पनि कार्यभार Azure भित्र चल्छ तब प्रबंधित पहिचानलाई प्राथमिकता दिनुहोस्।

**सुरक्षित रुपमा प्रमाणपत्रहरू भण्डारण गर्ने:**
- कहिल्यै गोप्य सन्देशहरू कमिट नगर्नुहोस्—तपाईंको पाइपलाइनको गोपनीय भण्डार प्रयोग गर्नुहोस् (GitHub Actions secrets, Azure DevOps variable groups / Key Vault)।
- SP लाई आवश्यक सबैभन्दा सानो भूमिका र स्रोत समूहमा सीमित गर्नुहोस्।
- समाप्ति मिति सेट गर्नुहोस् र घुमाउनुहोस्, वा पूर्ण रूपमा OIDC मार्फत गोप्नता हटाउनुहोस्।

---

## पाठ २: AZD सँग प्रबंधित पहिचान कार्यान्वयन गर्ने

### चरण-दर-चरण कार्यान्वयन

तलका अंशहरूले Container App परियोजनामा प्रबंधित पहिचान समावेश गर्ने तरिका देखाउँछन्। यी **प्रतिलिपि र चलाउने सुरुका लागि होइन**: Storage मोड्युल, पूर्ण प्रबंधित वातावरण/रेजिस्ट्री पूर्वाधार, Dockerfile, र प्यारामिटर फाइल यहाँ सबै उपलब्ध छैनन्। काम गर्ने Container Apps टेम्प्लेटबाट सुरु गर्दै यी ढाँचाहरू मिसाउनुहोस्, यसको रेजिस्ट्री कन्फिगरेसन र सेवा ट्यागहरू कायम राख्दै।

### परियोजना संरचना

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

### १. AZD (azure.yaml) कन्फिगर गर्नुहोस्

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

### २. पूर्वाधार: प्रबंधित पहिचान सक्षम गर्नुहोस्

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

### ३. सिस्टम-आइडेन्टिफाइड पहिचान सहितको Container App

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

### ४. RBAC भूमिका असाइनमेन्ट मोड्युल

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

### ५. प्रबंधित पहिचानसँग एप्लिकेशन कोड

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

### ६. डिप्लॉय र टेस्ट गर्नुहोस्

यी आदेशहरू **मात्र** तपाईँको आफ्नै परियोजनामा हराइरहेको पूर्वाधार, Dockerfile, र मेल खाने `main.parameters.json` पूरा गरेपछि चलाउनुहोस्। azd लाई `azd auth login` सँग प्रमाणित गर्नुहोस्; Azure CLI जाँचहरूको लागि पछि अलग्गै `az login` सँग साइन इन गर्नुहोस्। देखाइएका अन्तबिन्दुहरू प्रदर्शनका लागि हुन् र सार्वजनिक प्रयोग अघि उपयुक्त पहुँच नियन्त्रण आवश्यक छ।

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

**✅ अपेक्षित परिणाम:**
```json
{
  "status": "healthy",
  "authentication": "managed-identity"
}
```

**ब्लब अपलोड परीक्षण:**
```bash
curl -X POST $APP_URL/upload
```

**✅ अपेक्षित परिणाम:**
```json
{
  "success": true,
  "blobName": "file-1700404800000.txt",
  "message": "File uploaded using managed identity!"
}
```

**कन्टेनर सूची परीक्षण:**
```bash
curl $APP_URL/containers
```

**✅ अपेक्षित परिणाम:**
```json
{
  "containers": ["uploads"],
  "count": 1,
  "message": "Containers listed using managed identity!"
}
```

---

## साझा Azure RBAC भुमिकाहरू

### प्रबन्धित पहिचानका लागि Built-in भूमिका ID हरू

| सेवा | भूमिका नाम | भूमिका ID | अनुमति हरू |
|---------|-----------|---------|-------------|
| **Storage** | Storage Blob Data Reader | `2a2b9908-6ea1-4ae2-8e65-a410df84e7d1` | ब्लब र कन्टेनरहरू पढ्ने |
| **Storage** | Storage Blob Data Contributor | `ba92f5b4-2d11-453d-a403-e96b0029c9fe` | ब्लबहरू पढ्ने, लेख्ने, मेट्ने |
| **Storage** | Storage Queue Data Contributor | `974c5e8b-45b9-4653-ba55-5f855dd0fb88` | क्युहरू/सन्देशहरू पढ्ने, लेख्ने, मेट्ने |
| **Key Vault** | Key Vault Secrets User | `4633458b-17de-408a-b874-0445c86b69e6` | गोप्य जानकारी पढ्नुहोस् |
| **Key Vault** | Key Vault Secrets Officer | `b86a8fe4-44ce-4948-aee5-eccb2c155cd7` | गोप्य जानकारी पढ्नुहोस्, लेख्नुहोस्, मेटाउनुहोस् |
| **Cosmos DB** | Cosmos DB Built-in Data Reader | `00000000-0000-0000-0000-000000000001` | Cosmos DB डेटा पढ्नुहोस् |
| **Cosmos DB** | Cosmos DB Built-in Data Contributor | `00000000-0000-0000-0000-000000000002` | Cosmos DB डेटा पढ्नुहोस्, लेख्नुहोस् |
| **SQL Database** | SQL DB Contributor | `9b7fa17d-e63e-47b0-bb0a-15c516ac86ec` | डाटाबेस स्रोतहरू व्यवस्थापन गर्नुहोस्; SQL डेटा पहुँच दिन्दैन |
| **Service Bus** | Azure Service Bus Data Owner | `090c5cfd-751d-490a-894a-3ce6f1109419` | सन्देशहरू पठाउन, प्राप्त गर्न, व्यवस्थापन गर्न |

### भूमिका आईडीहरू कसरी फेला पार्ने

Cosmos DB for NoSQL का माथिका दुई आईडीहरू **नेटिभ Cosmos डेटा-प्लेन भूमिका परिभाषाहरू** हुन्, Azure RBAC सदस्यता भूमिका आईडीहरू होइनन्। तिनीहरूलाई `az cosmosdb sql role assignment create` (वा `Microsoft.DocumentDB/databaseAccounts/sqlRoleAssignments`) संग असाइन गर्नुहोस्, `az role assignment create` होइन। SQL डेटा पहुँचका लागि Entra डाटाबेस प्रयोगकर्ता र SQL अनुमतिहरू आवश्यक छन्।

```bash
# List all built-in roles
az role definition list --query "[].{Name:roleName, ID:name}" --output table

# Search for specific role
az role definition list --query "[?contains(roleName, 'Storage Blob')].{Name:roleName, ID:name}" --output table

# Get role details
az role definition list --name "Storage Blob Data Contributor"
```

---

## व्यवहारिक अभ्यासहरू

**तीन अभ्यासहरूका लागि एकीकरण पूर्वशर्तहरू:** आफ्नो आफ्नै प्रोजेक्टमा चल्ने कन्टेनर एप टेम्प्लेट, मिल्दोजुल्दो Bicep स्रोतहरू, Azure CLI/azd साइन-इन, र आवश्यक भूमिकाहरू असाइन गर्ने अधिकार। यिनीहरू निर्देशनात्मक अनुकूलनहरू हुन्, स्वतन्त्र स्थानीय सुरुवातकर्ताहरू होइनन्; नमूना स्रोत नामहरूलाई तपाईँले तैनाथ गरेका नामहरूमा परिवर्तन गर्नुहोस्।

### अभ्यास 1: अवस्थित एपका लागि म्यानेज्ड आइडेन्टिटी सक्षम गर्नुहोस् ⭐⭐ (मध्यम)

**लक्ष्य**: अवस्थित कन्टेनर एपको तैनाथीमा म्यानेज्ड आइडेन्टिटी थप्नुहोस्

**परिप्रेक्ष्य**: तपाईंसँग कनेक्शन स्ट्रिङहरू प्रयोग गर्ने कन्टेनर एप छ। यसलाई म्यानेज्ड आइडेन्टिटीमा परिवर्तन गर्नुहोस्।

**सुरुवाती बिन्दु**: यस कन्फिगरेसनसँगको कन्टेनर एप:

```bicep
// ❌ Current: Using connection string
env: [
  {
    name: 'STORAGE_CONNECTION_STRING'
    secretRef: 'storage-connection'
  }
]
```

**कदमहरू**:

1. **Bicep मा म्यानेज्ड आइडेन्टिटी सक्षम गर्नुहोस्:**

```bicep
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'myapp'
  identity: {
    type: 'SystemAssigned'  // Add this
  }
  // ... rest of configuration
}
```

2. **स्टोरेज पहुँच दिनुहोस्:**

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

3. **एप्लिकेशन कोड अपडेट गर्नुहोस्:**

**पहिले (कनेक्शन स्ट्रिङ):**
```javascript
const { BlobServiceClient } = require('@azure/storage-blob');

const blobServiceClient = BlobServiceClient.fromConnectionString(
  process.env.STORAGE_CONNECTION_STRING
);
```

**पछि (म्यानेज्ड आइडेन्टिटी):**
```javascript
const { DefaultAzureCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');

const credential = new DefaultAzureCredential();
const blobServiceClient = new BlobServiceClient(
  `https://${process.env.STORAGE_ACCOUNT_NAME}.blob.core.windows.net`,
  credential
);
```

4. **पर्यावरण चरहरू अपडेट गर्नुहोस्:**

```bicep
env: [
  {
    name: 'STORAGE_ACCOUNT_NAME'
    value: storageAccountName  // Just the name, no secrets!
  }
  // Remove STORAGE_CONNECTION_STRING
]
```

5. **डिप्लोय गर्नुहोस् र परीक्षण गर्नुहोस्:**

```bash
# Redeploy
azd up

# Test that it still works
APP_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail -X POST "$APP_URL/upload"
```

**✅ सफलताको मापदण्ड:**
- ✅ एप्लिकेशन त्रुटिबिना डिप्लोय हुन्छ
- ✅ स्टोरेज संचालनहरू काम गर्छन् (अपलोड, सूची, डाउनलोड)
- ✅ पर्यावरण चरहरूमा कुनै कनेक्शन स्ट्रिङ छैन
- ✅ Azure पोर्टलमा "Identity" ब्लेड अन्तर्गत आइडेन्टिटी देखिन्छ

**पुष्टिकरण:**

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

**समय**: २०-३० मिनेट

---

### अभ्यास 2: प्रयोगकर्ता-निर्धारित आइडेन्टिटीको साथ बहु-सेवा पहुँच ⭐⭐⭐ (उन्नत)

**लक्ष्य**: धेरै कन्टेनर एपहरूमा साझा गरिने प्रयोगकर्ता-निर्धारित आइडेन्टिटी सिर्जना गर्नुहोस्

**परिप्रेक्ष्य**: तपाईंसँग ३ माइक्रोसर्भिसहरू छन् जसलाई एउटै स्टोरेज खाता र की भल्ट पहुँच गर्नु आवश्यक छ।

**कदमहरू**:

१. **प्रयोगकर्ता-निर्धारित आइडेन्टिटी सिर्जना गर्नुहोस्:**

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

२. **प्रयोगकर्ता-निर्धारित आइडेन्टिटीलाई भूमिकाहरू असाइन गर्नुहोस्:**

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

3. **एक भन्दा बढी Container Apps मा पहिचान तोक्नुहोस्:**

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

4. **एप्लिकेशन कोड (सबै सेवाहरू समान ढाँचा प्रयोग गर्छन्):**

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

प्रत्येक Container App को रनटाइम `AZURE_CLIENT_ID` लाई Bicep मा `userIdentity.outputs.clientId` मा र `STORAGE_ACCOUNT_NAME` लाई तपाइँको स्टोरेज नाममा सेट गर्नुहोस्। केवल पहिचान तोक्नु वा `azd env set` चलाउनुले यी रनटाइम मानहरू कन्फिगर गर्दैन।

5. **डिप्लोय र जाँच गर्नुहोस्:**

```bash
azd up

# Test all services can access storage
# Replace with the actual ingress URLs reported for your three services
curl --fail -X POST "$API_GATEWAY_URL/upload"
curl --fail -X POST "$PRODUCT_SERVICE_URL/upload"
curl --fail -X POST "$ORDER_SERVICE_URL/upload"
```

**✅ सफलता मापदण्डहरू:**
- ✅ 3 सेवाहरू बीच एक पहिचान साझा गरिएको छ
- ✅ सबै सेवाहरू स्टोरेज र की भौल्ट पहुँच गर्न सक्छन्
- ✅ एक सेवा मेटाए पनि पहिचान कायम रहन्छ
- ✅ केंद्रीकृत अनुमति व्यवस्थापन

**युजर-असाइन्ड इडेन्टिटीका फाइदाहरू:**
- एउटै पहिचान व्यवस्थापनका लागि
- सेवाहरूमा सुसंगत अनुमतिहरू
- सेवा मेटाउँदा टिकाउ
- जटिल वास्तुकलाका लागि राम्रो

**समय**: ३०-४० मिनेट

---

### अभ्यास ३: की भौल्ट गोप्य घुम्ती लागू गर्नुहोस् ⭐⭐⭐ (उन्नत)

**लक्ष्य**: की भौल्टमा तेस्रो-पक्ष API कुञ्जीहरू स्टोर गर्नुहोस् र प्रबन्धित पहिचान प्रयोग गरेर पहुँच गर्नुहोस्

**परिदृश्य**: तपाइँको एप्लेले बाह्य API (OpenAI, Stripe, SendGrid) कल गर्न आवश्यक छ जसलाई API कुञ्जीहरू चाहिन्छ।

**चरणहरू**:

१. **RBAC सहित की भौल्ट बनाउनुहोस्:**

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

२. **की भौल्टमा गोप्यहरू स्टोर गर्नुहोस्:**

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

३. **गोप्यहरू प्राप्त गर्न एप्लिकेशन कोड:**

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

४. **एप्लिकेशनमा गोप्यहरू प्रयोग गर्नुहोस्:**

**फाइल: `src/app.js`**

यो **प्रतिस्थापन एप्लिकेशन अंश** मा `npm install openai`, वास्तविक तेस्रो-पक्ष कुञ्जी, पहुँचयोग्य मोडेल, र तपाइँको कार्यरत परियोजनाबाट पूर्वाधार आवश्यक छ। यसले OpenAI सिधै बोलाउँछ, Azure OpenAI डिप्लोयमेन्ट होइन। तलका प्लेसहोल्डर कुञ्जीहरूले अनुरोधलाई अनुमति दिदैन।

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

५. **डिप्लोय र परीक्षण गर्नुहोस्:**

```bash
azd up

# Test that API keys work
curl -X POST https://myapp.azurecontainerapps.io/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello AI"}'
```

**✅ सफलता मापदण्डहरू:**
- ✅ कोड वा वातावरण चरमा कुनै API कुञ्जीहरू छैनन्
- ✅ एप्लिकेशनले कुञ्जीहरू की भौल्टबाट ल्याउँछ
- ✅ तेस्रो-पक्ष API हरू ठीकसँग काम गर्छन्
- ✅ कुञ्जीहरू कोड परिवर्तनबिना घुमाउन सकिन्छ

**गोप्य घुम्ती गर्नुहोस्:**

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

**समय**: २५-३५ मिनेट

---

## ज्ञान जाँच केन्द्र

### १. प्रमाणीकरण ढाँचाहरू ✓

तपाइँको बुझाइ जाँच गर्नुहोस्:

- [ ] **Q1**: तीन मुख्य प्रमाणीकरण ढाँचाहरू के के हुन्? 
  - **A**: कनेक्शन स्ट्रिंगहरू (पुराना), की भौल्ट संदर्भहरू (स्थानान्तरण), प्रबन्धित पहिचान (सर्वश्रेष्ठ)

- [ ] **Q2**: किन प्रबन्धित पहिचान कनेक्शन स्ट्रिंगहरू भन्दा राम्रो छ?
  - **A**: कोडमा कुनै गोप्य कुरा छैन, स्वचालित घुम्ती, पूर्ण अडिट ट्रेल, RBAC अनुमतिहरू

- [ ] **Q3**: कहिल्यै युजर-असाइन्ड पहिचान प्रयोग गर्नुहुन्छ र सिस्टम-असाइन्ड होइन?
  - **A**: जब एउटै पहिचान धेरै स्रोतहरूमा साझा गर्नुपर्छ वा पहिचानको जीवन चक्र स्रोतको जीवन चक्रबाट स्वतन्त्र हुन्छ

**प्रत्यक्ष जाँच:**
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

### २. RBAC र अनुमति ✓

तपाइँको बुझाइ जाँच गर्नुहोस्:

- [ ] **Q1**: "Storage Blob Data Contributor" को रोल ID के हो?
  - **A**: `ba92f5b4-2d11-453d-a403-e96b0029c9fe`

- [ ] **Q2**: "Key Vault Secrets User" ले के अनुमति दिन्छ?
  - **A**: गोप्यहरू पढ्न मात्र (बनाउन, अद्यावधिक, वा मेटाउन सक्दैन)

- [ ] **Q3**: कसरी Container App लाई Azure SQL पहुँच दिनुहुन्छ?
  - **A**: Microsoft Entra प्रमाणीकरण सेटअप गर्नुहोस्, पहिचानलाई डाटाबेस प्रयोगकर्ता बनाएर आवश्यक SQL अनुमति दिनुहोस्। "SQL DB Contributor" Azure स्रोतहरू व्यवस्थापन गर्छ; सोधपुछको अधिकार दिदैन।

**प्रत्यक्ष जाँच:**
```bash
# Find specific role
az role definition list --name "Storage Blob Data Contributor"

# Check what roles are assigned to your identity
PRINCIPAL_ID=$(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv)
az role assignment list --assignee $PRINCIPAL_ID --output table
```

---

### ३. की भौल्ट एकीकरण ✓

तपाइँको बुझाइ जाँच गर्नुहोस्:

- [ ] **Q1**: की भौल्टमा पहुँच नीति सट्टा RBAC कसरी सक्षम गर्ने?
  - **A**: Bicep मा `enableRbacAuthorization: true` सेट गरेर

- [ ] **Q2**: कुन Azure SDK पुस्तकालयले प्रबन्धित पहिचान प्रमाणीकरण सम्हाल्छ?
  - **A**: `@azure/identity` सँग `DefaultAzureCredential` क्लास

- [ ] **Q3**: की भौल्टका गोप्यहरू कति समय क्यासमा रहन्छन्?
  - **A**: एप्लिकेशनमा निर्भर; आफैले क्यासिङ रणनीति कार्यान्वयन गर्नुहोस्

**प्रत्यक्ष जाँच:**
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

## सुरक्षा उत्तम अभ्यासहरू

### ✅ गर्नुहोस्:

१. **सधैं उत्पादनमा प्रबन्धित पहिचान प्रयोग गर्नुहोस्**
   ```bicep
   identity: {
     type: 'SystemAssigned'
   }
   ```

२. **सबैभन्दा कम अनुमति दिने RBAC रोलहरू प्रयोग गर्नुहोस्**
   - सम्भव भएमा "Reader" रोल प्रयोग गर्नुहोस्
   - आवश्यक नभए "Owner" वा "Contributor" बाट बच्नुस्

३. **तेस्रो-पक्ष कुञ्जीहरू की भौल्टमा स्टोर गर्नुहोस्**
   ```javascript
   const apiKey = await secretClient.getSecret('ThirdPartyApiKey');
   ```

४. **अडिट लग सक्षम गर्नुहोस्** (आंशिक स्रोत अंश; आफ्नो भौल्ट र कार्यस्थान घोषणासँग मर्ज गर्नुहोस्)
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

५. **डिभ/स्टेजिङ/प्रोडका लागि फरक पहिचानहरू प्रयोग गर्नुहोस्**
   ```bash
   azd env new dev
   azd env new staging
   azd env new prod
   ```

६. **नियमित रूपमा गोप्यहरू घुमाउनुहोस्**
   - की भौल्ट गोप्यहरूमा अवधि सेट गर्नुहोस्
   - Azure Functions संग स्वचालित घुम्ती गर्नुहोस्

### ❌ नगर्नुहोस्:

१. **कहिल्यै गोप्यहरू हार्डकोड नगर्नुस्**
   ```javascript
   // ❌ BAD
   const apiKey = "sk-proj-xxxxxxxxxxxxx";
   ```

२. **उत्पादनमा कनेक्शन स्ट्रिंगहरू प्रयोग नगर्नुस्**
   ```javascript
   // ❌ BAD
   BlobServiceClient.fromConnectionString(process.env.STORAGE_CONNECTION_STRING)
   ```

३. **अत्यधिक अनुमति नदिनुस्**
   ```bicep
   // ❌ BAD - too much access
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8e3af657-a8ff-443c-a75c-2fe8c4bcb635')
   
   // ✅ GOOD - least privilege
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '2a2b9908-6ea1-4ae2-8e65-a410df84e7d1')
   ```

४. **गोप्यहरू लग नगर्नुस्**
   ```javascript
   // ❌ BAD
   console.log('API Key:', apiKey);
   
   // ✅ GOOD
   console.log('API Key retrieved successfully');
   ```

५. **उत्पादन पहिचानहरू वातावरणहरूमा साझा नगर्नुस्**
   ```bicep
   // ❌ BAD - same identity for dev and prod
   // ✅ GOOD - separate identities per environment
   ```

---

## समस्या समाधान मार्गदर्शन

### समस्या: Azure Storage पहुँच गर्दा "अधिकृत छैन"

**लक्षणहरू:**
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

**समाधानहरू:**

१. **सही RBAC रोल दिनुहोस्:**
```bash
STORAGE_ID=$(az storage account show --name mystorageaccount --resource-group rg-myapp --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Storage Blob Data Contributor" \
  --scope $STORAGE_ID
```

२. **प्रसारणको लागि पर्खनुहोस् (५-१० मिनेट लाग्न सक्छ):**
```bash
# Check role assignment status
az role assignment list --assignee $PRINCIPAL_ID --scope $STORAGE_ID
```

३. **एप्लिकेशन कोडले सही प्रमाणिकरण प्रयोग गर्छ कि भेरिफाइ गर्नुहोस्:**
```javascript
// Make sure you're using DefaultAzureCredential
const credential = new DefaultAzureCredential();
```

---

### समस्या: की भौल्ट पहुँच अस्वीकृत

**लक्षणहरू:**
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

**समाधानहरू:**

१. **की भौल्टमा RBAC सक्षम गर्नुहोस्:**
```bash
az keyvault update \
  --name $KV_NAME \
  --enable-rbac-authorization true
```

२. **Key Vault Secrets User रोल दिनुहोस्:**
```bash
KV_ID=$(az keyvault show --name $KV_NAME --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Key Vault Secrets User" \
  --scope $KV_ID
```

---

### समस्या: DefaultAzureCredential स्थानीय रूपमा असफल

**लक्षणहरू:**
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

**समाधानहरू:**

१. **Azure CLI मा लगइन गर्नुहोस्:**
```bash
az login
```

२. **Azure सदस्यता सेट गर्नुहोस्:**
```bash
az account set --subscription "Your Subscription Name"
```

३. **स्थानीय विकासको लागि, वातावरण चरहरू प्रयोग गर्नुहोस्:**
```bash
export AZURE_TENANT_ID="your-tenant-id"
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
```

४. **वा स्थानीय रूपमा फरक प्रमाणपत्र प्रयोग गर्नुहोस्:**
```javascript
const { DefaultAzureCredential, AzureCliCredential } = require('@azure/identity');

// Use AzureCliCredential for local dev
const credential = process.env.NODE_ENV === 'production' 
  ? new DefaultAzureCredential()
  : new AzureCliCredential();
```

---

### समस्या: रोल असाइनमेन्ट विस्तारै प्रसारित हुन्छ

**लक्षणहरू:**
- रोल सफलतापूर्वक असाइन गरियो
- अझै ४०३ त्रुटि आउँछ
- बिचमा पहुँच (कतिपटक काम गर्छ, कतिपटक गर्दैन)

**व्याख्या:**
Azure RBAC परिवर्तनहरूलाई विश्वव्यापी प्रसारणमा ५-१० मिनेट लाग्न सक्छ।

**समाधान:**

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

## लागत विचारहरू

### प्रबन्धित पहिचान लागतहरू

| स्रोत | लागत |
|----------|------|
| **प्रबन्धित पहिचान** | 🆓 **निःशुल्क** - कुनै शुल्क लाग्दैन |
| **RBAC रोल असाइनमेन्टहरू** | 🆓 **निःशुल्क** - कुनै शुल्क लाग्दैन |
| **Microsoft Entra ID टोकन अनुरोधहरू** | 🆓 **निःशुल्क** - समावेश |
| **की भौल्ट अपरेशनहरू** | १०,००० अपरेशनमा $0.03 |
| **की भौल्ट गोप्य भण्डारण** | वर्तमान मूल्य जाँच गर्नुहोस्; प्रति गोप्य मासिक भण्डारण शुल्क मान्ने नगर्नुहोस् |

**प्रबन्धित पहिचानले पैसाको बचत यसरी गर्छ:**
- ✅ सेवा-देखि-सेवा प्रमाणीकरणको लागि की भौल्ट अपरेशनहरू हटाएर
- ✅ सुरक्षा घटनाहरू घटाएर (कुनै लीक भएका प्रमाणीकरणहरू छैनन्)
- ✅ सञ्चालनमा कम झन्झट (स्वचालित घुम्ती छैन)

एप्लिकेशन अनुरोध संख्या की भौल्ट अपरेशन संख्या बराबर हुँदैन: क्यासिङ र घुम्ती ढाँचाले गोप्य पढ्ने लागत निर्धारण गर्छ। पहिचानले कम्प्युट/स्टोरेज शुल्क हटाउँदैन। मासिक बचत अनुमान लगाउनको लागि क्षेत्रीय [की भौल्ट मूल्य निर्धारण](https://azure.microsoft.com/pricing/details/key-vault/) र Azure मूल्य गणक जाँच गर्नुहोस्।

---

## थप जान्न

### आधिकारिक कागजातहरू
- [Azure Managed Identity](https://learn.microsoft.com/entra/identity/managed-identities-azure-resources/overview)
- [Azure RBAC](https://learn.microsoft.com/azure/role-based-access-control/overview)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/overview)
- [DefaultAzureCredential](https://learn.microsoft.com/dotnet/api/azure.identity.defaultazurecredential)

### SDK कागजातहरू
- [@azure/identity (Node.js)](https://www.npmjs.com/package/@azure/identity)
- [Azure.Identity (C#)](https://www.nuget.org/packages/Azure.Identity/)
- [azure-identity (Python)](https://pypi.org/project/azure-identity/)

### यस कोर्सका अर्को चरणहरू
- ← अघिल्लो: [Configuration Management](configuration.md)
- → अर्को: [Infrastructure as Code](../chapter-04-infrastructure/README.md)
- 🏠 [पाठ्यक्रम गृहपृष्ठ](../../README.md)

### सम्बन्धित उदाहरणहरू
- [Microsoft Foundry Models Chat Example](../../../../examples/azure-openai-chat) - Microsoft Foundry Models को लागि प्रबन्धित पहिचान प्रयोग
- [Microservices Example](../../../../examples/microservices) - बहु-सेवा प्रमाणीकरण ढाँचाहरू

---

## सारांश

**तपाईंले सिक्नुभएको छ:**
- ✅ तीन प्रमाणीकरण ढाँचाहरू (कनेक्शन स्ट्रिंग, की भौल्ट, प्रबन्धित पहिचान)
- ✅ AZD मा प्रबन्धित पहिचान सक्षम र कन्फिगर कसरी गर्ने
- ✅ Azure सेवाहरूका लागि RBAC रोल असाइनमेन्टहरू
- ✅ तेस्रो-पक्ष गोप्यहरूको लागि की भौल्ट एकीकरण
- ✅ युजर-असाइन्ड र सिस्टम-असाइन्ड पहिचानहरू
- ✅ सुरक्षा उत्तम अभ्यासहरू र समस्या समाधान

**प्रमुख तथ्यहरू:**
१. **सधैं उत्पादनमा प्रबन्धित पहिचान प्रयोग गर्नुहोस्** - शून्य गोप्य, स्वचालित घुम्ती
२. **सबैभन्दा कम अनुमति दिने RBAC रोलहरू प्रयोग गर्नुहोस्** - आवश्यक अनुमति मात्र दिनुहोस्
३. **तेस्रो-पक्ष कुञ्जीहरू की भौल्टमा स्टोर गर्नुहोस्** - केंद्रीकृत गोप्य व्यवस्थापन
४. **वातावरण अनुसार फरक पहिचानहरू छुट्याउनुहोस्** - डिभ, स्टेजिङ, प्रोड अलग राख्नुहोस्
५. **अडिट लग सक्षम गर्नुहोस्** - कसले के पहुँच गर्यो ट्र्याक गर्नुहोस्

**अर्को चरणहरू:**
१. माथिका व्यावहारिक अभ्यासहरू पूरा गर्नुहोस्
२. एउटा अवस्थित एप्लिकेशनलाई कनेक्शन स्ट्रिंगबाट प्रबन्धित पहिचानमा माइग्रेसन गर्नुहोस्
३. शुरुआतको डिप्लोयमेन्ट फ्लो पुनरावलोकन गर्नुहोस्: [पहिलो परियोजना](../chapter-01-foundation/first-project.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->