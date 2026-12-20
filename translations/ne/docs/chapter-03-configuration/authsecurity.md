# प्रमाणीकरणका ढाँचाहरू र व्यवस्थापित पहिचान

⏱️ **अनुमानित समय**: ४५–६० मिनेट पढाइ; अभ्यासहरू समेट्न थप समय छुट्याउनुहोस् | 💰 **लागतमा प्रभाव**: पहिचान/RBAC नि:शुल्क छन्; तैनाथ गरिएको कम्प्युट, भण्डारण र Key Vault मा शुल्क लाग्छ | ⭐ **जटिलता**: मध्यम

> समीक्षा गरिएको मिति `azd 1.37.2` (नोभेम्बर २०२६)। यस पाठमा समावेश छन् **एकीकरणका उदाहरणात्मक अंशहरू, पूर्ण रूपमा डाउनलोड गर्न मिल्ने `secure-app` टेम्प्लेट होइन**. उल्लेख गरिएका फाइलहरू सिर्जना गर्नुहोस्, मिल्दो पूर्वाधार उपलब्ध गराउनुहोस् र तैनाथ गर्नुअघि प्लेसहोल्डरहरू बदल्नुहोस्। समीक्षाका क्रममा कुनै Azure स्रोतहरू प्रावधान गरिएका थिएनन्।

**📚 सिकाइ मार्ग:**
- ← अघिल्लो: [कन्फिगरेसन व्यवस्थापन](configuration.md) - वातावरण चर र गोप्य मानहरूको व्यवस्थापन
- 🎯 **तपाईं यहाँ हुनुहुन्छ**: प्रमाणीकरण र सुरक्षा (व्यवस्थापित पहिचान, Key Vault, सुरक्षित ढाँचाहरू)
- → अर्को: [पूर्वाधार कोडका रूपमा](../chapter-04-infrastructure/README.md) - स्रोतहरू प्रावधान र तैनाथ गर्नुहोस्
- 🏠 [पाठ्यक्रमको मुख्य पृष्ठ](../../README.md)

---

## तपाईंले के सिक्नुहुनेछ

यो पाठ पूरा गरेपछि, तपाईंले:
- Azure का प्रमाणीकरण ढाँचाहरू बुझ्नुहुनेछ (कुञ्जीहरू, जडान स्ट्रिङहरू, व्यवस्थापित पहिचान)
- कार्यान्वयन गर्नुहुनेछ **व्यवस्थापित पहिचान** पासवर्डरहित प्रमाणीकरणका लागि
- गोप्य मानहरू सुरक्षित गर्नुहुनेछ **Azure Key Vault** एकीकरण
- कन्फिगर गर्नुहुनेछ **भूमिका-आधारित पहुँच नियन्त्रण (RBAC)** AZD तैनाथीहरूका लागि
- Container Apps र Azure सेवाहरूमा सुरक्षा सम्बन्धी उत्तम अभ्यासहरू अपनाउनुहोस्
- कुञ्जीमा आधारित प्रमाणीकरणबाट पहिचानमा आधारित प्रमाणीकरणमा स्थानान्तरण गर्नुहोस्

## व्यवस्थापित पहिचान किन महत्त्वपूर्ण छ

### समस्या: परम्परागत प्रमाणीकरण

**व्यवस्थापित पहिचानअघि:**
```javascript
// ❌ SECURITY RISK: Hardcoded secrets in code
const connectionString = "Server=mydb.database.windows.net;User=admin;Password=P@ssw0rd123";
const storageKey = "xK7mN9pQ2wR5tY8uI0oP3aS6dF1gH4jK...";
const cosmosKey = "C2x7B9n4M1p8Q5w3E6r0T2y5U8i1O4p7...";
```

**समस्याहरू:**
- 🔴 **गोप्य मानहरू खुलासा हुन्छन्** कोड, कन्फिगरेसन फाइल र वातावरण चरहरूमा
- 🔴 **प्रमाणपत्र घुमाइ** कोड परिवर्तन र पुनःतैनाथी आवश्यक हुन्छ
- 🔴 **लेखापरीक्षणको झन्झट** - कसले, कहिले, केमा पहुँच गर्‍यो?
- 🔴 **छरपस्ट अवस्था** - विभिन्न प्रणालीहरूमा छरिएका गोप्य मानहरू
- 🔴 **अनुपालन जोखिम** - सुरक्षा लेखापरीक्षणमा असफल हुन्छ

### समाधान: व्यवस्थापित पहिचान

**व्यवस्थापित पहिचानपछि:**
```javascript
// ✅ SECURE: No secrets in code
const credential = new DefaultAzureCredential();
const client = new BlobServiceClient(
  "https://mystorageaccount.blob.core.windows.net",
  credential  // Azure automatically handles authentication
);
```

**फाइदाहरू:**
- ✅ **कुनै गोप्य मान छैन** कोड वा कन्फिगरेसनमा
- ✅ **स्वचालित घुमाइ** - Azure ले सम्हाल्छ
- ✅ **पूर्ण लेखापरीक्षण अभिलेख** Microsoft Entra ID लगहरूमा
- ✅ **केन्द्रीकृत सुरक्षा** - Azure Portal मा व्यवस्थापन गर्नुहोस्
- ✅ **अनुपालनका लागि तयार** - सुरक्षा मापदण्डहरू पूरा गर्छ

**उपमा**: परम्परागत प्रमाणीकरण भनेको फरक-फरक ढोकाका लागि धेरै भौतिक साँचो बोक्नुजस्तै हो। व्यवस्थापित पहिचान भनेको तपाईं को हुनुहुन्छ भन्ने आधारमा स्वतः पहुँच दिने सुरक्षा परिचयपत्रजस्तै हो—हराउने, नक्कल गर्ने वा फेरबदल गर्ने साँचोहरू आवश्यक पर्दैन।

---

## वास्तुकला अवलोकन

### व्यवस्थापित पहिचानसहितको प्रमाणीकरण प्रवाह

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

### व्यवस्थापित पहिचानका प्रकारहरू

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

| विशेषता | प्रणालीद्वारा तोकिएको | प्रयोगकर्ताद्वारा तोकिएको |
|---------|----------------|---------------|
| **जीवनचक्र** | स्रोतसँग आबद्ध | स्वतन्त्र |
| **सिर्जना** | स्रोतसँगै स्वचालित | म्यानुअल सिर्जना |
| **मेटाउने** | स्रोतसँगै मेटिन्छ | स्रोत मेटाएपछि पनि कायम रहन्छ |
| **साझेदारी** | एउटा स्रोत मात्र | धेरै स्रोतहरू |
| **प्रयोगको अवस्था** | सरल परिदृश्यहरू | जटिल बहु-स्रोत परिदृश्यहरू |
| **टेम्प्लेटको छनोट** | पूर्वाधारमा परिभाषित | पूर्वाधारमा परिभाषित |

---

## पूर्वापेक्षाहरू

### आवश्यक उपकरणहरू

अघिल्ला पाठहरूबाट यी उपकरणहरू पहिले नै इन्स्टल भएको हुनुपर्छ:

```bash
# Verify Azure Developer CLI
azd version
# ✅ Expected: azd version 1.0.0 or higher

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher
```

### Azure सम्बन्धी आवश्यकताहरू

- सक्रिय Azure सदस्यता
- अनुमतिहरू:
  - व्यवस्थापित पहिचानहरू सिर्जना गर्ने
  - RBAC भूमिकाहरू तोक्ने
  - Key Vault स्रोतहरू सिर्जना गर्ने
  - Container Apps तैनाथ गर्ने

### आवश्यक पूर्वज्ञान

तपाईंले यी पाठहरू पूरा गरेको हुनुपर्छ:
- [इन्स्टलेसन मार्गदर्शिका](../chapter-01-foundation/installation.md) - AZD सेटअप
- [AZD का आधारभूत कुरा](../chapter-01-foundation/azd-basics.md) - मुख्य अवधारणाहरू
- [कन्फिगरेसन व्यवस्थापन](configuration.md) - वातावरण चरहरू

---

## पाठ १: प्रमाणीकरणका ढाँचाहरू बुझ्ने

### ढाँचा १: जडान स्ट्रिङहरू (पुरानो - प्रयोग नगर्नुहोस्)

**यसले कसरी काम गर्छ:**
```bash
# Connection string contains credentials
STORAGE_CONNECTION_STRING="DefaultEndpointsProtocol=https;AccountName=myaccount;AccountKey=xK7mN9pQ2wR5..."
COSMOS_CONNECTION_STRING="AccountEndpoint=https://myaccount.documents.azure.com:443/;AccountKey=C2x7..."
SQL_CONNECTION_STRING="Server=myserver.database.windows.net;User=admin;Password=P@ssw0rd..."
```

**समस्याहरू:**
- ❌ वातावरण चरहरूमा गोप्य मानहरू देखिन्छन्
- ❌ तैनाथी प्रणालीहरूमा लग हुन्छन्
- ❌ फेरबदल गर्न कठिन
- ❌ पहुँचको लेखापरीक्षण अभिलेख हुँदैन

**कहिले प्रयोग गर्ने:** लक्षित सेवाले कुञ्जीमा आधारित प्रमाणीकरण अनिवार्य गर्दा। सम्भव भए पहिचानलाई प्राथमिकता दिनुहोस्; नभए कुञ्जीहरू सुरक्षित रूपमा भण्डारण गरी फेरबदल गर्नुहोस्, उत्पादन वातावरणमा समेत।

---

### ढाँचा २: Key Vault सन्दर्भहरू (अझ राम्रो)

**यसले कसरी काम गर्छ:**
**आंशिक Bicep अंशहरू:** आवश्यक भल्ट फिल्डहरू, Container App पहिचान र यसको `configuration.secrets` प्रविष्टि समावेश गरिएका छैनन्। `secretRef` ले Container App गोप्य मानको नाम तोक्छ; यो **आफैँमा** Key Vault URI होइन। Key Vault प्रयोग गर्न, उक्त नामको गोप्य मानलाई यसद्वारा परिभाषित गर्नुहोस् `keyVaultUrl` र अधिकृत `identity`.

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
- ✅ गोप्य मानहरू Key Vault मा सुरक्षित रूपमा भण्डारण हुन्छन्
- ✅ गोप्य मानहरूको केन्द्रीकृत व्यवस्थापन
- ✅ कोड परिवर्तन नगरी फेरबदल

**सीमितताहरू:**
- ⚠️ अझै पनि कुञ्जीहरू प्रयोग भइरहेका छन्/पासवर्डहरू
- ⚠️ Key Vault पहुँच व्यवस्थापन गर्नुपर्छ

**कहिले प्रयोग गर्ने:** जडान स्ट्रिङबाट व्यवस्थापित पहिचानतर्फ जाने संक्रमण चरण।

---

### ढाँचा ३: व्यवस्थापित पहिचान (उत्तम अभ्यास)

**यसले कसरी काम गर्छ:**
**आंशिक Bicep:** पहिचान ब्लकलाई पूर्ण Container App मा गाभ्नुहोस् र उपलब्ध गराउनुहोस् `storageAccount` र भूमिका परिभाषा। भूमिका तोक्न निर्धार्य `name`.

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

**एप्लिकेसन कोड:**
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
- ✅ कोडमा कुनै गोप्य मान छैन/कन्फिगरेसन
- ✅ प्रमाणपत्रको स्वचालित घुमाइ
- ✅ पूर्ण लेखापरीक्षण अभिलेख
- ✅ RBAC-आधारित अनुमतिहरू
- ✅ अनुपालनका लागि तयार

**कहिले प्रयोग गर्ने:** Microsoft Entra प्रमाणीकरण समर्थन गर्ने सेवाहरूमा पहुँच गर्ने Azure-होस्ट गरिएका एप्लिकेसनहरूका लागि यसलाई प्राथमिकता दिनुहोस्।

---

### ढाँचा ४: सेवा प्रिन्सिपलहरू (CI/CD र स्वचालन)

Azure भित्र चल्ने स्रोतहरूका लागि *व्यवस्थापित पहिचान नै सर्वोत्तम मानक हो*. तर चलिरहेका कुराहरूको के हुन्छ **Azure बाहिर** जस्तै बिल्ड एजेन्टमा CI/CD पाइपलाइन, वा तपाईंको ल्यापटपमा चल्ने र अन्तरक्रियात्मक लगइन प्रयोग गर्न नसक्ने स्क्रिप्ट? यस्तो अवस्थामा **सेवा प्रिन्सिपल** काम लाग्छ: स्वचालित प्रक्रियाले लगइन गर्न सक्ने आफ्नै प्रमाणपत्र भएको गैर-मानव पहिचान।

**यसले कसरी काम गर्छ:**

स्रोत समूहको दायरामा सेवा प्रिन्सिपल सिर्जना गर्नुहोस् (न्यूनतम विशेषाधिकार):

```bash
az ad sp create-for-rbac \
  --name "myapp-cicd" \
  --role contributor \
  --scopes "/subscriptions/<sub-id>/resourceGroups/<rg-name>"
```

यसले क्लाइन्ट ID, क्लाइन्ट गोप्य मान र टेनेन्ट ID देखाउँछ। azd ले तिनको सहायताले अन्तरक्रियाविनै लगइन गर्न सक्छ:

```bash
azd auth login \
  --client-id "<appId>" \
  --client-secret "<password>" \
  --tenant-id "<tenant>"
```

**फेडरेटेड प्रमाणपत्रहरूलाई प्राथमिकता दिनुहोस् (OIDC) गोप्य मानभन्दा.** दीर्घकालीन क्लाइन्ट गोप्य मानको सट्टा, फेडरेटेड प्रमाणपत्र कन्फिगर गर्नुहोस् ताकि पाइपलाइनले छोटो अवधिको टोकन साट्न सकोस्—चुहिने वा फेरबदल गर्नुपर्ने गोप्य मान हुँदैन:

```bash
azd auth login \
  --client-id "<appId>" \
  --federated-credential-provider "github" \
  --tenant-id "<tenant>"
```

> `azd pipeline config` ले यो स्वतः सेटअप गर्छ। CI/का CD निर्देशिकाहरू [अध्याय ८](../chapter-08-production/production-ai-practices.md).

**फाइदाहरू:**
- ✅ Azure बाहिर काम गर्छ (बिल्ड एजेन्ट, अन-प्रिमाइस, अन्य क्लाउडहरू)
- ✅ एउटै भूमिकामार्फत एकल स्रोत समूहको दायरामा सीमित गर्न सकिन्छ
- ✅ फेडरेटेड (OIDC) भेरियन्टमा भण्डारण गरिएको गोप्य मान प्रयोग हुँदैन

**सम्झौता पक्षहरू:**
- ⚠️ गोप्य मानमा आधारित भेरियन्टका लागि सावधानीपूर्वक भण्डारण र घुमाइ आवश्यक हुन्छ
- ⚠️ चुहिएको गोप्य मानले SP लाई जे गर्न सक्ने अनुमति दिन्छ—दायरा साँघुरो राख्नुहोस्

**कहिले प्रयोग गर्ने:** CI/CD पाइपलाइन र व्यवस्थापित पहिचान प्रयोग गर्न नसक्ने स्वचालनका लागि। सधैँ **फेडरेटेड/OIDC** भेरियन्टलाई क्लाइन्ट गोप्य मानभन्दा प्राथमिकता दिनुहोस्, र वर्कलोड Azure भित्र चल्दा व्यवस्थापित पहिचानलाई प्राथमिकता दिनुहोस्।

**प्रमाणपत्रहरू सुरक्षित रूपमा भण्डारण:**
- गोप्य मानहरू कहिल्यै कमिट नगर्नुहोस्—आफ्नो पाइपलाइनको गोप्य मान भण्डार प्रयोग गर्नुहोस् (GitHub Actions secrets, Azure DevOps variable groups / Key Vault).
- SP लाई आवश्यक पर्ने सबैभन्दा सानो भूमिका र स्रोत समूहमा सीमित गर्नुहोस्।
- म्याद तोकी फेरबदल गर्नुहोस्, वा OIDC प्रयोग गरेर गोप्य मान पूर्ण रूपमा हटाउनुहोस्।

---

## पाठ २: AZD सँग व्यवस्थापित पहिचान कार्यान्वयन

### चरणबद्ध कार्यान्वयन

निम्न अंशहरूले Container App परियोजनामा व्यवस्थापित पहिचान कसरी एकीकृत गर्ने देखाउँछन्। यी **प्रतिलिपि गरेर चलाउन मिल्ने सुरुआती सामग्री होइनन्**: भण्डारण मोड्युल, पूर्ण व्यवस्थापित वातावरण/रजिस्ट्री पूर्वाधार, Dockerfile र प्यारामिटर फाइल यहाँ सबै उपलब्ध गराइएका छैनन्। काम गरिरहेको Container Apps टेम्प्लेटबाट सुरु गरी यी ढाँचाहरू गाभ्नुहोस् र यसको रजिस्ट्री कन्फिगरेसन तथा सेवा ट्यागहरू कायम राख्नुहोस्।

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

### १. AZD कन्फिगर गर्नुहोस् (azure.yaml)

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

### २. पूर्वाधार: व्यवस्थापित पहिचान सक्षम गर्नुहोस्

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

### ३. प्रणालीद्वारा तोकिएको पहिचानसहितको Container App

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

### ४. RBAC भूमिका तोक्ने मोड्युल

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

### ५. व्यवस्थापित पहिचानसहितको एप्लिकेसन कोड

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

### ६. तैनाथ र परीक्षण गर्नुहोस्

यी आदेशहरू मात्र चलाउनुहोस् **पूरा गरेपछि** आफ्नो परियोजनामा छुटेका पूर्वाधार, Dockerfile र मिल्दो `main.parameters.json` प्रदान गर्नुहोस्। azd मा प्रमाणीकरण गर्न `azd auth login`प्रयोग गर्नुहोस्; Azure CLI जाँचका लागि छुट्टै लगइन गर्नुहोस् `az login` पछि। देखाइएका एन्डपोइन्टहरू उदाहरण मात्र हुन् र सार्वजनिक प्रयोगअघि उचित पहुँच नियन्त्रण आवश्यक पर्छ।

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

**ब्लब अपलोड परीक्षण:**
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

**कन्टेनर सूची परीक्षण:**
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

## Azure RBAC का सामान्य भूमिकाहरू

### व्यवस्थापित पहिचानका लागि अन्तर्निर्मित भूमिका ID हरू

| सेवा | भूमिकाको नाम | भूमिका ID | अनुमतिहरू |
|---------|-----------|---------|-------------|
| **भण्डारण** | Storage Blob Data Reader | `2a2b9908-6ea1-4ae2-8e65-a410df84e7d1` | ब्लब र कन्टेनरहरू पढ्ने |
| **भण्डारण** | Storage Blob Data Contributor | `ba92f5b4-2d11-453d-a403-e96b0029c9fe` | ब्लबहरू पढ्ने, लेख्ने, मेटाउने |
| **भण्डारण** | Storage Queue Data Contributor | `974c5e8b-45b9-4653-ba55-5f855dd0fb88` | क्युहरू पढ्ने, लेख्ने, मेटाउने/सन्देशहरू |
| **Key Vault** | Key Vault Secrets User | `4633458b-17de-408a-b874-0445c86b69e6` | गोप्य मानहरू पढ्ने |
| **Key Vault** | Key Vault Secrets Officer | `b86a8fe4-44ce-4948-aee5-eccb2c155cd7` | गोप्य मानहरू पढ्ने, लेख्ने, मेटाउने |
| **Cosmos DB** | Cosmos DB Built-in Data Reader | `00000000-0000-0000-0000-000000000001` | Cosmos DB डेटा पढ्ने |
| **Cosmos DB** | Cosmos DB Built-in Data Contributor | `00000000-0000-0000-0000-000000000002` | Cosmos DB डेटा पढ्ने, लेख्ने |
| **SQL Database** | SQL DB Contributor | `9b7fa17d-e63e-47b0-bb0a-15c516ac86ec` | डेटाबेस स्रोतहरू व्यवस्थापन गर्छ; SQL डेटामा पहुँच दिँदैन |
| **Service Bus** | Azure Service Bus Data Owner | `090c5cfd-751d-490a-894a-3ce6f1109419` | सन्देशहरू पठाउने, प्राप्त गर्ने, व्यवस्थापन गर्ने |

### भूमिका ID कसरी फेला पार्ने

माथिका Cosmos DB for NoSQL का दुई ID **मूल Cosmos डेटा-प्लेन भूमिका परिभाषाहरू हुन्**, Azure RBAC सदस्यता भूमिका ID होइनन्। तिनलाई यसद्वारा तोक्नुहोस् `az cosmosdb sql role assignment create` (वा `Microsoft.DocumentDB/databaseAccounts/sqlRoleAssignments`), यसद्वारा होइन `az role assignment create`। SQL डेटामा पहुँचका लागि Entra डेटाबेस प्रयोगकर्ता र SQL अनुमतिहरू आवश्यक हुन्छन्।

```bash
# List all built-in roles
az role definition list --query "[].{Name:roleName, ID:name}" --output table

# Search for specific role
az role definition list --query "[?contains(roleName, 'Storage Blob')].{Name:roleName, ID:name}" --output table

# Get role details
az role definition list --name "Storage Blob Data Contributor"
```

---

## व्यावहारिक अभ्यासहरू

**तीनै अभ्यासका लागि एकीकरण पूर्वापेक्षाहरू:** आफ्नो परियोजनामा काम गरिरहेको Container App टेम्प्लेट, मिल्दो Bicep स्रोतहरू, Azure CLI/azd लगइन, र आवश्यक भूमिकाहरू तोक्ने अधिकार। यी निर्देशित रूपान्तरणहरू हुन्, छुट्टै चल्ने स्थानीय सुरुआती सामग्री होइनन्; नमुना स्रोतका नामहरू आफ्नो तैनाथ गरिएका नामले बदल्नुहोस्।

### अभ्यास १: विद्यमान एपका लागि व्यवस्थापित पहिचान सक्षम गर्नुहोस् ⭐⭐ (मध्यम)

**लक्ष्य**: विद्यमान Container App तैनाथीमा व्यवस्थापित पहिचान थप्नुहोस्

**परिदृश्य**: तपाईंसँग जडान स्ट्रिङ प्रयोग गर्ने Container App छ। यसलाई व्यवस्थापित पहिचानमा रूपान्तरण गर्नुहोस्।

**सुरुआती अवस्था**: यो कन्फिगरेसन भएको Container App:

```bicep
// ❌ Current: Using connection string
env: [
  {
    name: 'STORAGE_CONNECTION_STRING'
    secretRef: 'storage-connection'
  }
]
```

**चरणहरू**:

1. **Bicep मा व्यवस्थापित पहिचान सक्षम गर्नुहोस्:**

```bicep
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'myapp'
  identity: {
    type: 'SystemAssigned'  // Add this
  }
  // ... rest of configuration
}
```

2. **Storage पहुँच प्रदान गर्नुहोस्:**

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

3. **एप्लिकेसन कोड अद्यावधिक गर्नुहोस्:**

**अघि (जडान स्ट्रिङ):**
```javascript
const { BlobServiceClient } = require('@azure/storage-blob');

const blobServiceClient = BlobServiceClient.fromConnectionString(
  process.env.STORAGE_CONNECTION_STRING
);
```

**पछि (व्यवस्थापित पहिचान):**
```javascript
const { DefaultAzureCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');

const credential = new DefaultAzureCredential();
const blobServiceClient = new BlobServiceClient(
  `https://${process.env.STORAGE_ACCOUNT_NAME}.blob.core.windows.net`,
  credential
);
```

4. **वातावरण चरहरू अद्यावधिक गर्नुहोस्:**

```bicep
env: [
  {
    name: 'STORAGE_ACCOUNT_NAME'
    value: storageAccountName  // Just the name, no secrets!
  }
  // Remove STORAGE_CONNECTION_STRING
]
```

5. **तैनाथ गरी परीक्षण गर्नुहोस्:**

```bash
# Redeploy
azd up

# Test that it still works
APP_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail -X POST "$APP_URL/upload"
```

**✅ सफलताका मापदण्डहरू:**
- ✅ एप्लिकेसन त्रुटिविना तैनाथ हुन्छ
- ✅ Storage सञ्चालनहरू काम गर्छन् (अपलोड, सूचीकरण, डाउनलोड)
- ✅ वातावरण चरहरूमा जडान स्ट्रिङहरू छैनन्
- ✅ Azure Portal को “Identity” ट्याबमा पहिचान देखिन्छ

**प्रमाणीकरण:**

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

**समय**: २०–३० मिनेट

---

### अभ्यास २: प्रयोगकर्ता-तोकिएको पहिचानबाट बहु-सेवा पहुँच ⭐⭐⭐ (उन्नत)

**लक्ष्य**: धेरै Container Apps बीच साझा गरिने प्रयोगकर्ता-तोकिएको पहिचान सिर्जना गर्नुहोस्

**परिदृश्य**: तपाईंसँग ३ वटा माइक्रोसर्भिस छन् र ती सबैलाई एउटै Storage खाता र Key Vault मा पहुँच चाहिन्छ।

**चरणहरू**:

1. **प्रयोगकर्ता-तोकिएको पहिचान सिर्जना गर्नुहोस्:**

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

2. **प्रयोगकर्ता-तोकिएको पहिचानलाई भूमिकाहरू तोक्नुहोस्:**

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

3. **धेरै Container Apps लाई पहिचान तोक्नुहोस्:**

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

4. **एप्लिकेसन कोड (सबै सेवाहरूले एउटै ढाँचा प्रयोग गर्छन्):**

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

प्रत्येक Container App को रनटाइम सेट गर्नुहोस् `AZURE_CLIENT_ID` मा `userIdentity.outputs.clientId` र `STORAGE_ACCOUNT_NAME` Bicep मा आफ्नो स्टोरेज नाममा। पहिचान तोक्नु वा चलाउनु मात्रले `azd env set` यी रनटाइम मानहरू कन्फिगर हुँदैनन्।

5. **डिप्लोय र प्रमाणीकरण गर्नुहोस्:**

```bash
azd up

# Test all services can access storage
# Replace with the actual ingress URLs reported for your three services
curl --fail -X POST "$API_GATEWAY_URL/upload"
curl --fail -X POST "$PRODUCT_SERVICE_URL/upload"
curl --fail -X POST "$ORDER_SERVICE_URL/upload"
```

**✅ सफलताका मापदण्ड:**
- ✅ ३ सेवामा एउटै पहिचान साझा गरिएको छ
- ✅ सबै सेवाहरूले Storage र Key Vault पहुँच गर्न सक्छन्
- ✅ एउटा सेवा मेटाए पनि पहिचान कायम रहन्छ
- ✅ अनुमति व्यवस्थापन केन्द्रीकृत छ

**User-Assigned Identity का फाइदाहरू:**
- व्यवस्थापन गर्न एउटै पहिचान
- सेवाहरूमा एकरूप अनुमतिहरू
- सेवा मेटिए पनि कायम रहन्छ
- जटिल संरचनाका लागि उपयुक्त

**समय**: ३०–४० मिनेट

---

### अभ्यास ३: Key Vault Secret Rotation कार्यान्वयन गर्नुहोस् ⭐⭐⭐ (उन्नत)

**लक्ष्य**: तेस्रो-पक्ष API कुञ्जीहरू Key Vault मा भण्डारण गर्नुहोस् र managed identity प्रयोग गरेर पहुँच गर्नुहोस्

**परिदृश्य**: तपाईंको एपले बाह्य API कल गर्नुपर्छ (OpenAI, Stripe, SendGrid) जसका लागि API कुञ्जीहरू आवश्यक पर्छन्।

**चरणहरू**:

1. **RBAC सहित Key Vault सिर्जना गर्नुहोस्:**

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

2. **Key Vault मा secrets भण्डारण गर्नुहोस्:**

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

3. **secrets प्राप्त गर्ने एप्लिकेसन कोड:**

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

4. **एप्लिकेसनमा secrets प्रयोग गर्नुहोस्:**

**फाइल: `src/app.js`**

यो **प्रतिस्थापन एप्लिकेसन अंश** आवश्यक पर्छ `npm install openai`, वास्तविक तेस्रो-पक्ष कुञ्जी, पहुँचयोग्य मोडेल र तपाईंको काम गरिरहेको प्रोजेक्टको पूर्वाधार। यसले Azure OpenAI डिप्लोयमेन्ट होइन, OpenAI लाई सिधै कल गर्छ। तलका प्लेसहोल्डर कुञ्जीहरूले अनुरोध गर्न अनुमति दिँदैनन्।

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

5. **डिप्लोय र परीक्षण गर्नुहोस्:**

```bash
azd up

# Test that API keys work
curl -X POST https://myapp.azurecontainerapps.io/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello AI"}'
```

**✅ सफलताका मापदण्ड:**
- ✅ कोड वा वातावरणीय चरहरूमा API कुञ्जीहरू छैनन्
- ✅ एप्लिकेसनले Key Vault बाट कुञ्जीहरू प्राप्त गर्छ
- ✅ तेस्रो-पक्ष API हरू सही रूपमा काम गर्छन्
- ✅ कोड परिवर्तन नगरी कुञ्जीहरू घुमाउन सकिन्छ

**एउटा secret घुमाउनुहोस्:**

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

**समय**: २५–३५ मिनेट

---

## ज्ञान जाँच

### १. प्रमाणीकरणका ढाँचाहरू ✓

आफ्नो बुझाइ जाँच्नुहोस्:

- [ ] **प्रश्न १**: प्रमाणीकरणका तीन मुख्य ढाँचाहरू के हुन्? 
  - **उत्तर**: कनेक्सन स्ट्रिङहरू (पुरानो)Key Vault सन्दर्भहरू (संक्रमणकालीन)Managed Identity (उत्तम)

- [ ] **प्रश्न २**: कनेक्सन स्ट्रिङभन्दा managed identity किन राम्रो हो?
  - **उत्तर**: कोडमा secrets हुँदैनन्, स्वतः घुमाइ हुन्छ, पूर्ण अडिट ट्रेल हुन्छ, RBAC अनुमतिहरू हुन्छन्

- [ ] **प्रश्न ३**: System-assigned को सट्टा user-assigned identity कहिले प्रयोग गर्नुहुन्छ?
  - **उत्तर**: धेरै स्रोतहरूमा पहिचान साझा गर्दा वा पहिचानको जीवनचक्र स्रोतको जीवनचक्रबाट स्वतन्त्र हुँदा

**व्यावहारिक प्रमाणीकरण:**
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

### २. RBAC र अनुमतिहरू ✓

आफ्नो बुझाइ जाँच्नुहोस्:

- [ ] **प्रश्न १**: "Storage Blob Data Contributor" को भूमिका ID के हो?
  - **उत्तर**: `ba92f5b4-2d11-453d-a403-e96b0029c9fe`

- [ ] **प्रश्न २**: "Key Vault Secrets User" ले के-कस्ता अनुमतिहरू दिन्छ?
  - **उत्तर**: secrets मा पढ्ने-मात्र पहुँच (सिर्जना, अद्यावधिक वा मेटाउन सक्दैन)

- [ ] **प्रश्न ३**: Container App लाई Azure SQL पहुँच कसरी दिनुहुन्छ?
  - **उत्तर**: Microsoft Entra प्रमाणीकरण कन्फिगर गर्नुहोस्, पहिचानलाई डाटाबेस प्रयोगकर्ताका रूपमा सिर्जना गर्नुहोस् र आवश्यक SQL अनुमतिहरू दिनुहोस्। "SQL DB Contributor" ले Azure स्रोतहरू मात्र व्यवस्थापन गर्छ; यसले क्वेरीहरूलाई अनुमति दिँदैन।

**व्यावहारिक प्रमाणीकरण:**
```bash
# Find specific role
az role definition list --name "Storage Blob Data Contributor"

# Check what roles are assigned to your identity
PRINCIPAL_ID=$(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv)
az role assignment list --assignee $PRINCIPAL_ID --output table
```

---

### ३. Key Vault एकीकरण ✓

आफ्नो बुझाइ जाँच्नुहोस्:

- [ ] **प्रश्न १**: पहुँच नीतिको सट्टा Key Vault का लागि RBAC कसरी सक्षम गर्नुहुन्छ?
  - **उत्तर**: Bicep मा `enableRbacAuthorization: true` सेट गर्नुहोस्

- [ ] **प्रश्न २**: managed identity प्रमाणीकरण कुन Azure SDK लाइब्रेरीले सम्हाल्छ?
  - **उत्तर**: `@azure/identity` सहित `DefaultAzureCredential` क्लास

- [ ] **प्रश्न ३**: Key Vault secrets कति समयसम्म क्यासमा रहन्छन्?
  - **उत्तर**: एप्लिकेसनमा निर्भर हुन्छ; आफ्नै क्यासिङ रणनीति लागू गर्नुहोस्

**व्यावहारिक प्रमाणीकरण:**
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

## सुरक्षा सम्बन्धी उत्तम अभ्यासहरू

### ✅ गर्नुहोस्:

1. **उत्पादन वातावरणमा सधैँ managed identity प्रयोग गर्नुहोस्**
   ```bicep
   identity: {
     type: 'SystemAssigned'
   }
   ```

2. **न्यूनतम-अधिकारका RBAC भूमिकाहरू प्रयोग गर्नुहोस्**
   - सम्भव भएसम्म "Reader" भूमिकाहरू प्रयोग गर्नुहोस्
   - आवश्यक नभएसम्म "Owner" वा "Contributor" प्रयोग नगर्नुहोस्

3. **तेस्रो-पक्ष कुञ्जीहरू Key Vault मा भण्डारण गर्नुहोस्**
   ```javascript
   const apiKey = await secretClient.getSecret('ThirdPartyApiKey');
   ```

4. **अडिट लगिङ सक्षम गर्नुहोस्** (आंशिक स्रोत अंश; यसलाई आफ्नो vault र workspace घोषणाहरूसँग मर्ज गर्नुहोस्)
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

5. **dev का लागि फरक पहिचानहरू प्रयोग गर्नुहोस्/स्टेजिङ/उत्पादन**
   ```bash
   azd env new dev
   azd env new staging
   azd env new prod
   ```

6. **secrets नियमित रूपमा घुमाउनुहोस्**
   - Key Vault secrets मा म्याद सकिने मिति सेट गर्नुहोस्
   - Azure Functions प्रयोग गरेर घुमाइ स्वचालित गर्नुहोस्

### ❌ नगर्नुहोस्:

1. **कहिल्यै secrets हार्डकोड नगर्नुहोस्**
   ```javascript
   // ❌ BAD
   const apiKey = "sk-proj-xxxxxxxxxxxxx";
   ```

2. **उत्पादनमा कनेक्सन स्ट्रिङहरू प्रयोग नगर्नुहोस्**
   ```javascript
   // ❌ BAD
   BlobServiceClient.fromConnectionString(process.env.STORAGE_CONNECTION_STRING)
   ```

3. **अत्यधिक अनुमतिहरू नदिनुहोस्**
   ```bicep
   // ❌ BAD - too much access
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8e3af657-a8ff-443c-a75c-2fe8c4bcb635')
   
   // ✅ GOOD - least privilege
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '2a2b9908-6ea1-4ae2-8e65-a410df84e7d1')
   ```

4. **secrets लग नगर्नुहोस्**
   ```javascript
   // ❌ BAD
   console.log('API Key:', apiKey);
   
   // ✅ GOOD
   console.log('API Key retrieved successfully');
   ```

5. **वातावरणहरूमा उत्पादन पहिचानहरू साझा नगर्नुहोस्**
   ```bicep
   // ❌ BAD - same identity for dev and prod
   // ✅ GOOD - separate identities per environment
   ```

---

## समस्या निवारण मार्गदर्शिका

### समस्या: Azure Storage पहुँच गर्दा "Unauthorized"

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

1. **सही RBAC भूमिका दिनुहोस्:**
```bash
STORAGE_ID=$(az storage account show --name mystorageaccount --resource-group rg-myapp --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Storage Blob Data Contributor" \
  --scope $STORAGE_ID
```

2. **प्रसारण हुन समय दिनुहोस् (५–१० मिनेट लाग्न सक्छ):**
```bash
# Check role assignment status
az role assignment list --assignee $PRINCIPAL_ID --scope $STORAGE_ID
```

3. **एप्लिकेसन कोडले सही credential प्रयोग गरेको छ भनी प्रमाणित गर्नुहोस्:**
```javascript
// Make sure you're using DefaultAzureCredential
const credential = new DefaultAzureCredential();
```

---

### समस्या: Key Vault पहुँच अस्वीकृत भयो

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

1. **Key Vault मा RBAC सक्षम गर्नुहोस्:**
```bash
az keyvault update \
  --name $KV_NAME \
  --enable-rbac-authorization true
```

2. **Key Vault Secrets User भूमिका दिनुहोस्:**
```bash
KV_ID=$(az keyvault show --name $KV_NAME --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Key Vault Secrets User" \
  --scope $KV_ID
```

---

### समस्या: DefaultAzureCredential स्थानीय रूपमा असफल हुन्छ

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

1. **Azure CLI मा साइन इन गर्नुहोस्:**
```bash
az login
```

2. **Azure सदस्यता सेट गर्नुहोस्:**
```bash
az account set --subscription "Your Subscription Name"
```

3. **स्थानीय विकासका लागि वातावरणीय चरहरू प्रयोग गर्नुहोस्:**
```bash
export AZURE_TENANT_ID="your-tenant-id"
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
```

4. **वा स्थानीय रूपमा फरक credential प्रयोग गर्नुहोस्:**
```javascript
const { DefaultAzureCredential, AzureCliCredential } = require('@azure/identity');

// Use AzureCliCredential for local dev
const credential = process.env.NODE_ENV === 'production' 
  ? new DefaultAzureCredential()
  : new AzureCliCredential();
```

---

### समस्या: भूमिका असाइनमेन्ट प्रसारित हुन धेरै समय लाग्छ

**लक्षणहरू:**
- भूमिका सफलतापूर्वक असाइन गरिएको छ
- अझै 403 त्रुटिहरू आइरहेका छन्
- अनियमित पहुँच (कहिले काम गर्छ, कहिले गर्दैन)

**व्याख्या:**
Azure RBAC परिवर्तनहरू विश्वव्यापी रूपमा प्रसारित हुन ५–१० मिनेट लाग्न सक्छ।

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

## लागतसम्बन्धी विचारहरू

### Managed Identity को लागत

| स्रोत | लागत |
|----------|------|
| **Managed Identity** | 🆓 **निःशुल्क** - कुनै शुल्क लाग्दैन |
| **RBAC भूमिका असाइनमेन्टहरू** | 🆓 **निःशुल्क** - कुनै शुल्क लाग्दैन |
| **Microsoft Entra ID टोकन अनुरोधहरू** | 🆓 **निःशुल्क** - समावेश छ |
| **Key Vault सञ्चालनहरू** | $प्रति १०,००० सञ्चालनमा ०.०३ |
| **Key Vault secret भण्डारण** | हालको मूल्य जाँच्नुहोस्; प्रति secret मासिक भण्डारण शुल्क लाग्छ भनेर नमान्नुहोस् |

**managed identity ले यसरी पैसा बचत गर्छ:**
- ✅ सेवा-देखि-सेवा प्रमाणीकरणका लागि Key Vault सञ्चालनहरू हटाएर
- ✅ सुरक्षा घटनाहरू घटाएर (प्रमाणीकरण विवरण चुहावट नहुने)
- ✅ सञ्चालनसम्बन्धी अतिरिक्त काम घटाएर (म्यानुअल रूपमा घुमाउनु नपर्ने)

एप्लिकेसन अनुरोधको सङ्ख्या Key Vault सञ्चालनको सङ्ख्याबराबर हुँदैन: क्यासिङ र घुमाइका ढाँचाले secret पढ्ने लागत निर्धारण गर्छन्। पहिचानले कम्प्युट/भण्डारण शुल्क हटाउँदैन। जाँच्नुहोस् [Key Vault मूल्य निर्धारण](https://azure.microsoft.com/pricing/details/key-vault/) र तपाईंको क्षेत्रका लागि Azure Pricing Calculator प्रयोग गर्नुहोस्; अनुरोधको सङ्ख्याबाट मात्र मासिक बचतको अनुमान नगर्नुहोस्।

---

## थप जान्नुहोस्

### आधिकारिक दस्तावेज
- [Azure Managed Identity](https://learn.microsoft.com/entra/identity/managed-identities-azure-resources/overview)
- [Azure RBAC](https://learn.microsoft.com/azure/role-based-access-control/overview)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/overview)
- [DefaultAzureCredential](https://learn.microsoft.com/dotnet/api/azure.identity.defaultazurecredential)

### SDK दस्तावेज
- [@azure/identity (Node.js)](https://www.npmjs.com/package/@azure/identity)
- [Azure.Identity (C#)](https://www.nuget.org/packages/Azure.Identity/)
- [azure-identity (Python)](https://pypi.org/project/azure-identity/)

### यस पाठ्यक्रमका आगामी चरणहरू
- ← अघिल्लो: [कन्फिगरेसन व्यवस्थापन](configuration.md)
- → अर्को: [कोडको रूपमा पूर्वाधार](../chapter-04-infrastructure/README.md)
- 🏠 [पाठ्यक्रमको गृहपृष्ठ](../../README.md)

### सम्बन्धित उदाहरणहरू
- [Microsoft Foundry Models Chat उदाहरण](../../../../examples/azure-openai-chat) - Microsoft Foundry Models का लागि managed identity प्रयोग गर्छ
- [Microservices उदाहरण](../../../../examples/microservices) - बहु-सेवा प्रमाणीकरणका ढाँचाहरू

---

## सारांश

**तपाईंले सिक्नुभयो:**
- ✅ प्रमाणीकरणका तीन ढाँचाहरू (कनेक्सन स्ट्रिङ, Key Vault, managed identity)
- ✅ AZD मा managed identity कसरी सक्षम र कन्फिगर गर्ने
- ✅ Azure सेवाहरूका लागि RBAC भूमिका असाइनमेन्टहरू
- ✅ तेस्रो-पक्ष secrets का लागि Key Vault एकीकरण
- ✅ User-assigned र system-assigned पहिचानहरू
- ✅ सुरक्षा सम्बन्धी उत्तम अभ्यास र समस्या निवारण

**मुख्य निष्कर्षहरू:**
1. **उत्पादन वातावरणमा सधैँ managed identity प्रयोग गर्नुहोस्** - कुनै secrets छैनन्, स्वतः घुमाइ हुन्छ
2. **न्यूनतम-अधिकारका RBAC भूमिकाहरू प्रयोग गर्नुहोस्** - आवश्यक अनुमतिहरू मात्र दिनुहोस्
3. **तेस्रो-पक्ष कुञ्जीहरू Key Vault मा भण्डारण गर्नुहोस्** - केन्द्रीकृत secret व्यवस्थापन
4. **प्रत्येक वातावरणका लागि पहिचानहरू अलग राख्नुहोस्** - dev, स्टेजिङ, उत्पादन अलगाव
5. **अडिट लगिङ सक्षम गर्नुहोस्** - कसले के पहुँच गर्‍यो भनेर अभिलेख राख्नुहोस्

**आगामी चरणहरू:**
1. माथिका व्यावहारिक अभ्यासहरू पूरा गर्नुहोस्
2. अवस्थित एपलाई कनेक्सन स्ट्रिङबाट managed identity मा रूपान्तरण गर्नुहोस्
3. प्रारम्भिक डिप्लोयमेन्ट प्रवाह फेरि हेर्नुहोस्: [पहिलो प्रोजेक्ट](../chapter-01-foundation/first-project.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->