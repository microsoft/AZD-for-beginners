# அங்கீகார முறைகளும் நிர்வகிக்கப்பட்ட அடையாளமும்

⏱️ **மதிப்பிடப்பட்ட நேரம்**: 45–60 நிமிடங்கள் வாசிப்பு; பயிற்சிகளை ஒருங்கிணைக்க கூடுதல் நேரம் ஒதுக்கவும் | 💰 **செலவுத் தாக்கம்**: அடையாளம்/RBAC இலவசம்; பயன்படுத்தப்படும் கணினி வளங்கள், சேமிப்பகம், Key Vault ஆகியவற்றுக்குக் கட்டணம் விதிக்கப்படும் | ⭐ **சிக்கல்தன்மை**: இடைநிலை

> மதிப்பாய்வு செய்யப்பட்ட தேதி `azd 1.37.2` (நவம்பர் 2026). இந்தப் பாடத்தில் உள்ளவை **விளக்கத்திற்கான ஒருங்கிணைப்புத் துணுக்குகள்; முழுமையாகப் பதிவிறக்கக்கூடிய `secure-app` வார்ப்புரு**. குறிப்பிடப்பட்ட கோப்புகளை உருவாக்கி, பொருந்தும் உள்கட்டமைப்பை வழங்கி, பயன்படுத்துவதற்கு முன் ஒதுக்கிடங்களை மாற்றவும். மதிப்பாய்வின்போது Azure வளங்கள் எதுவும் உருவாக்கப்படவில்லை.

**📚 கற்றல் பாதை:**
- ← முந்தையது: [உள்ளமைவு மேலாண்மை](configuration.md) - சூழல் மாறிகளையும் இரகசியங்களையும் நிர்வகித்தல்
- 🎯 **நீங்கள் இங்கே இருக்கிறீர்கள்**: அங்கீகாரமும் பாதுகாப்பும் (நிர்வகிக்கப்பட்ட அடையாளம், Key Vault, பாதுகாப்பான முறைகள்)
- → அடுத்து: [உள்கட்டமைப்பை குறியீடாக](../chapter-04-infrastructure/README.md) - வளங்களை ஏற்படுத்தி பயன்படுத்துதல்
- 🏠 [பாடநெறி முகப்பு](../../README.md)

---

## நீங்கள் கற்றுக்கொள்வது

இந்தப் பாடத்தை முடிப்பதன் மூலம், நீங்கள்:
- Azure அங்கீகார முறைகளைப் புரிந்துகொள்வீர்கள் (விசைகள், இணைப்புச் சரங்கள், நிர்வகிக்கப்பட்ட அடையாளம்)
- செயல்படுத்துவீர்கள் **நிர்வகிக்கப்பட்ட அடையாளத்தை** கடவுச்சொல் இல்லாத அங்கீகாரத்திற்காக
- இரகசியங்களைப் பாதுகாப்பீர்கள் **Azure Key Vault** ஒருங்கிணைப்புடன்
- உள்ளமைப்பீர்கள் **பங்கு அடிப்படையிலான அணுகல் கட்டுப்பாட்டை (RBAC)** AZD பயன்படுத்தல்களுக்காக
- Container Apps மற்றும் Azure சேவைகளில் பாதுகாப்பு சிறந்த நடைமுறைகளைப் பின்பற்றுவீர்கள்
- விசை அடிப்படையிலான அங்கீகாரத்திலிருந்து அடையாள அடிப்படையிலான அங்கீகாரத்திற்கு மாறுவீர்கள்

## நிர்வகிக்கப்பட்ட அடையாளம் ஏன் முக்கியம்

### சிக்கல்: பாரம்பரிய அங்கீகாரம்

**நிர்வகிக்கப்பட்ட அடையாளத்திற்கு முன்பு:**
```javascript
// ❌ SECURITY RISK: Hardcoded secrets in code
const connectionString = "Server=mydb.database.windows.net;User=admin;Password=P@ssw0rd123";
const storageKey = "xK7mN9pQ2wR5tY8uI0oP3aS6dF1gH4jK...";
const cosmosKey = "C2x7B9n4M1p8Q5w3E6r0T2y5U8i1O4p7...";
```

**சிக்கல்கள்:**
- 🔴 **வெளிப்பட்ட இரகசியங்கள்** குறியீடு, கட்டமைப்புக் கோப்புகள், சூழல் மாறிகள் ஆகியவற்றில்
- 🔴 **சான்றுகளைச் சுழற்சி செய்தல்** குறியீட்டு மாற்றங்களும் மறுபயன்படுத்தலும் தேவைப்படும்
- 🔴 **தணிக்கை செய்வது கடினம்** - யார் எதை, எப்போது அணுகினார்கள்?
- 🔴 **சிதறிக் கிடத்தல்** - பல அமைப்புகளில் சிதறிக் கிடக்கும் இரகசியங்கள்
- 🔴 **இணக்க ஆபத்துகள்** - பாதுகாப்புத் தணிக்கைகளில் தோல்வியடையும்

### தீர்வு: நிர்வகிக்கப்பட்ட அடையாளம்

**நிர்வகிக்கப்பட்ட அடையாளத்திற்குப் பிறகு:**
```javascript
// ✅ SECURE: No secrets in code
const credential = new DefaultAzureCredential();
const client = new BlobServiceClient(
  "https://mystorageaccount.blob.core.windows.net",
  credential  // Azure automatically handles authentication
);
```

**நன்மைகள்:**
- ✅ **இரகசியங்கள் எதுவுமில்லை** குறியீட்டிலோ கட்டமைப்பிலோ
- ✅ **தானியங்கி சுழற்சி** - Azure இதைக் கையாளுகிறது
- ✅ **முழுமையான தணிக்கைப் பதிவு** Microsoft Entra ID பதிவுகளில்
- ✅ **மையப்படுத்தப்பட்ட பாதுகாப்பு** - Azure Portal-இல் நிர்வகிக்கவும்
- ✅ **இணக்கத்திற்குத் தயாராக** - பாதுகாப்புத் தரநிலைகளைப் பூர்த்தி செய்கிறது

**ஒப்புமை**: பாரம்பரிய அங்கீகாரம் என்பது வெவ்வேறு கதவுகளுக்குப் பல இயற்பியல் சாவிகளை எடுத்துச் செல்வதைப் போன்றது. நிர்வகிக்கப்பட்ட அடையாளம் என்பது, நீங்கள் யார் என்பதை அடிப்படையாகக் கொண்டு தானாகவே அணுகலை வழங்கும் பாதுகாப்பு அடையாள அட்டை போன்றது—தொலைக்கவோ, நகலெடுக்கவோ, சுழற்சி செய்யவோ சாவிகள் தேவையில்லை.

---

## கட்டமைப்பின் மேலோட்டம்

### நிர்வகிக்கப்பட்ட அடையாளத்துடன் அங்கீகாரப் பாய்வு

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

### நிர்வகிக்கப்பட்ட அடையாளங்களின் வகைகள்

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

| அம்சம் | கணினி ஒதுக்கியது | பயனர் ஒதுக்கியது |
|---------|----------------|---------------|
| **வாழ்க்கைச் சுழற்சி** | வளத்துடன் இணைக்கப்பட்டது | சுயாதீனமானது |
| **உருவாக்கம்** | வளத்துடன் தானாக | கைமுறையாக உருவாக்குதல் |
| **நீக்குதல்** | வளத்துடன் நீக்கப்படும் | வளம் நீக்கப்பட்ட பிறகும் தொடரும் |
| **பகிர்தல்** | ஒரு வளம் மட்டுமே | பல வளங்கள் |
| **பயன்பாட்டு நிலை** | எளிய சூழல்கள் | பல வளங்களைக் கொண்ட சிக்கலான சூழல்கள் |
| **வார்ப்புரு தேர்வு** | உள்கட்டமைப்பில் வரையறுக்கப்பட்டது | உள்கட்டமைப்பில் வரையறுக்கப்பட்டது |

---

## முன்தேவைகள்

### தேவையான கருவிகள்

முந்தைய பாடங்களில் இருந்து இவை ஏற்கெனவே நிறுவப்பட்டிருக்க வேண்டும்:

```bash
# Verify Azure Developer CLI
azd version
# ✅ Expected: azd version 1.0.0 or higher

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher
```

### Azure தேவைகள்

- செயலில் உள்ள Azure சந்தா
- இதற்கான அனுமதிகள்:
  - நிர்வகிக்கப்பட்ட அடையாளங்களை உருவாக்குதல்
  - RBAC பாத்திரங்களை ஒதுக்குதல்
  - Key Vault வளங்களை உருவாக்குதல்
  - Container Apps-ஐ பயன்படுத்துதல்

### முன்தேவையான அறிவு

நீங்கள் இவற்றை முடித்திருக்க வேண்டும்:
- [நிறுவல் வழிகாட்டி](../chapter-01-foundation/installation.md) - AZD அமைப்பு
- [AZD அடிப்படைகள்](../chapter-01-foundation/azd-basics.md) - அடிப்படைக் கருத்துகள்
- [உள்ளமைவு மேலாண்மை](configuration.md) - சூழல் மாறிகள்

---

## பாடம் 1: அங்கீகார முறைகளைப் புரிந்துகொள்ளுதல்

### முறை 1: இணைப்புச் சரங்கள் (பழைய முறை - தவிர்க்கவும்)

**இது எவ்வாறு செயல்படுகிறது:**
```bash
# Connection string contains credentials
STORAGE_CONNECTION_STRING="DefaultEndpointsProtocol=https;AccountName=myaccount;AccountKey=xK7mN9pQ2wR5..."
COSMOS_CONNECTION_STRING="AccountEndpoint=https://myaccount.documents.azure.com:443/;AccountKey=C2x7..."
SQL_CONNECTION_STRING="Server=myserver.database.windows.net;User=admin;Password=P@ssw0rd..."
```

**சிக்கல்கள்:**
- ❌ சூழல் மாறிகளில் இரகசியங்கள் தெரியும்
- ❌ பயன்படுத்தல் அமைப்புகளில் பதிவாகும்
- ❌ சுழற்சி செய்வது கடினம்
- ❌ அணுகலுக்கான தணிக்கைப் பதிவு இல்லை

**எப்போது பயன்படுத்துவது:** இலக்கு சேவைக்கு விசை அடிப்படையிலான அங்கீகாரம் தேவைப்படும்போது. ஆதரவு இருந்தால் அடையாளத்தைப் பயன்படுத்தவும்; இல்லையெனில் விசைகளைப் பாதுகாப்பாகச் சேமித்து, உற்பத்திச் சூழல் உட்பட அவற்றைச் சுழற்சி செய்யவும்.

---

### முறை 2: Key Vault குறிப்புகள் (சிறந்தது)

**இது எவ்வாறு செயல்படுகிறது:**
**பகுதியளவு Bicep துணுக்குகள்:** தேவையான பெட்டகப் புலங்கள், Container App அடையாளம், அதன் `configuration.secrets` உள்ளீடு ஆகியவை விடுபட்டுள்ளன. `secretRef` Container App இரகசியத்தைக் குறிப்பிடுகிறது; அது **தானாகவே** Key Vault URI அல்ல. Key Vault-ஐப் பயன்படுத்த, அந்தப் பெயரிடப்பட்ட இரகசியத்தை இதனுடன் வரையறுக்கவும் `keyVaultUrl` மற்றும் அங்கீகரிக்கப்பட்ட `identity`.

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

**நன்மைகள்:**
- ✅ இரகசியங்கள் Key Vault-இல் பாதுகாப்பாகச் சேமிக்கப்படுகின்றன
- ✅ மையப்படுத்தப்பட்ட இரகசிய மேலாண்மை
- ✅ குறியீட்டு மாற்றமின்றிச் சுழற்சி செய்தல்

**வரம்புகள்:**
- ⚠️ இன்னும் விசைகளைப் பயன்படுத்துகிறது/கடவுச்சொற்கள்
- ⚠️ Key Vault அணுகலை நிர்வகிக்க வேண்டும்

**எப்போது பயன்படுத்துவது:** இணைப்புச் சரங்களிலிருந்து நிர்வகிக்கப்பட்ட அடையாளத்திற்கு மாறுவதற்கான இடைநிலைப் படி.

---

### முறை 3: நிர்வகிக்கப்பட்ட அடையாளம் (சிறந்த நடைமுறை)

**இது எவ்வாறு செயல்படுகிறது:**
**பகுதியளவு Bicep:** அடையாளத் தொகுதியை முழுமையான Container App-இல் இணைத்து, வழங்கவும் `storageAccount` மற்றும் பங்கு வரையறையை. பங்கு ஒதுக்கீட்டிற்கும் நிர்ணயிக்கப்பட்ட ஒன்று தேவைப்படும் `name`.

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

**பயன்பாட்டுக் குறியீடு:**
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

**நன்மைகள்:**
- ✅ குறியீட்டில் இரகசியங்கள் இல்லை/கட்டமைப்பு
- ✅ சான்றுகள் தானாகச் சுழற்சி செய்யப்படும்
- ✅ முழுமையான தணிக்கைப் பதிவு
- ✅ RBAC அடிப்படையிலான அனுமதிகள்
- ✅ இணக்கத்திற்குத் தயாராக

**எப்போது பயன்படுத்துவது:** Microsoft Entra அங்கீகாரத்தை ஆதரிக்கும் சேவைகளை அணுகும் Azure-இல் வழங்கப்பட்ட பயன்பாடுகளுக்கு இதையே முன்னுரிமையாகப் பயன்படுத்தவும்.

---

### முறை 4: சேவை முதன்மைகள் (தொடர்ச்சியான ஒருங்கிணைப்பு/தொடர்ச்சியான வழங்கல் மற்றும் தானியக்கம்)

Azure-க்குள் இயங்கும் வளங்களுக்கு நிர்வகிக்கப்பட்ட அடையாளமே மிகச் சிறந்த தேர்வாகும் *Azure-க்குள் இயங்கும் வளங்களுக்கு*. ஆனால் இயங்குபவைகள் பற்றி என்ன **வெளியே** Azure—எடுத்துக்காட்டாக, உருவாக்க முகவரில் இயங்கும் CI/CD பைப்லைன், அல்லது ஊடாடும் உள்நுழைவைப் பயன்படுத்த முடியாத உங்கள் மடிக்கணினியில் இயங்கும் ஸ்கிரிப்ட்? அத்தகைய சூழலில்தான் **சேவை முதன்மை** பயன்பாட்டுக்கு வருகிறது: தானியக்கச் செயல்முறை உள்நுழையக்கூடிய, தனக்கெனச் சான்றுகளைக் கொண்ட மனிதரல்லாத அடையாளம்.

**இது எவ்வாறு செயல்படுகிறது:**

வளக் குழுவுக்கான வரம்புடன் சேவை முதன்மையை உருவாக்கவும் (குறைந்தபட்ச அனுமதி):

```bash
az ad sp create-for-rbac \
  --name "myapp-cicd" \
  --role contributor \
  --scopes "/subscriptions/<sub-id>/resourceGroups/<rg-name>"
```

இது கிளையன்ட் ID, கிளையன்ட் இரகசியம், டெனன்ட் ID ஆகியவற்றை அச்சிடும். azd இவற்றைக் கொண்டு ஊடாடாத வகையில் உள்நுழையலாம்:

```bash
azd auth login \
  --client-id "<appId>" \
  --client-secret "<password>" \
  --tenant-id "<tenant>"
```

**கூட்டமைக்கப்பட்ட சான்றுகளுக்கு முன்னுரிமை கொடுங்கள் (OIDC) இரகசியங்களுக்குப் பதிலாக.** நீண்டகாலம் செல்லுபடியாகும் கிளையன்ட் இரகசியத்திற்குப் பதிலாக, பைப்லைன் குறுகியகால டோக்கனைப் பெறும் வகையில் கூட்டமைக்கப்பட்ட சான்றை உள்ளமைக்கவும்—கசியவிடவோ சுழற்சி செய்யவோ இரகசியம் இருக்காது:

```bash
azd auth login \
  --client-id "<appId>" \
  --federated-credential-provider "github" \
  --tenant-id "<tenant>"
```

> `azd pipeline config` இதை உங்களுக்காகத் தானாக அமைக்கிறது. CI/CD வழிகாட்டிகளைப் [அத்தியாயம் 8-இல்](../chapter-08-production/production-ai-practices.md).

**நன்மைகள்:**
- ✅ Azure-க்கு வெளியேயும் செயல்படும் (உருவாக்க முகவர்கள், வளாகத்திலுள்ள கணினிகள், பிற கிளவுட்கள்)
- ✅ ஒரே பங்குடன் ஒரு வளக் குழுவுக்கு மட்டும் வரம்பிடலாம்
- ✅ கூட்டமைக்கப்பட்ட (OIDC) மாறுபாட்டில் சேமிக்கப்பட்ட இரகசியம் பயன்படுத்தப்படாது

**பரிமாற்றங்கள்:**
- ⚠️ இரகசியம் சார்ந்த மாறுபாட்டிற்கு கவனமான சேமிப்பும் சுழற்சியும் தேவை
- ⚠️ கசியும் இரகசியம், SP செய்யக்கூடிய அனைத்தையும் செய்ய அனுமதிக்கும்—வரம்புகளை இறுக்கமாக வைத்திருங்கள்

**எப்போது பயன்படுத்துவது:** CI/நிர்வகிக்கப்பட்ட அடையாளத்தைப் பயன்படுத்த முடியாத CD பைப்லைன்களும் தானியக்கமும். எப்போதும் **கூட்டமைக்கப்பட்ட/OIDC** மாறுபாட்டுக்கு கிளையன்ட் இரகசியத்தைவிட முன்னுரிமை கொடுங்கள்; பணிச்சுமை Azure-க்குள் இயங்கும்போது நிர்வகிக்கப்பட்ட அடையாளத்தையே முன்னுரிமையாகப் பயன்படுத்துங்கள்.

**சான்றுகளைப் பாதுகாப்பாகச் சேமித்தல்:**
- இரகசியங்களை ஒருபோதும் கமிட் செய்யாதீர்கள்—உங்கள் பைப்லைனின் இரகசியச் சேமிப்பகத்தைப் பயன்படுத்துங்கள் (GitHub Actions secrets, Azure DevOps variable groups / Key Vault).
- SP-க்குத் தேவையான மிகக் குறைந்த பங்கையும் வளக் குழுவையும் மட்டும் ஒதுக்குங்கள்.
- காலாவதி தேதியை அமைத்துச் சுழற்சி செய்யுங்கள்; அல்லது OIDC மூலம் இரகசியத்தை முற்றிலுமாக நீக்குங்கள்.

---

## பாடம் 2: AZD மூலம் நிர்வகிக்கப்பட்ட அடையாளத்தைச் செயல்படுத்துதல்

### படிப்படியான செயல்படுத்தல்

பின்வரும் துணுக்குகள், Container App திட்டத்தில் நிர்வகிக்கப்பட்ட அடையாளத்தை ஒருங்கிணைப்பதைக் காட்டுகின்றன. இவை **நகலெடுத்து உடனே இயக்கக்கூடிய தொடக்கத் திட்டம் அல்ல**: Storage தொகுதி, முழுமையான நிர்வகிக்கப்பட்ட சூழல்/பதிவேட்டுக்கான உள்கட்டமைப்பு, Dockerfile, அளவுருக் கோப்பு ஆகிய அனைத்தும் இங்கே வழங்கப்படவில்லை. செயல்படும் Container Apps வார்ப்புருவிலிருந்து தொடங்கி, இந்த முறைகளை அதனுடன் இணைக்கும்போது அதன் பதிவேட்டு உள்ளமைவையும் சேவை குறிச்சொற்களையும் அப்படியே வைத்திருங்கள்.

### திட்ட அமைப்பு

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

### 1. AZD-ஐ உள்ளமைக்கவும் (azure.yaml)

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

### 2. உள்கட்டமைப்பு: நிர்வகிக்கப்பட்ட அடையாளத்தை இயக்கவும்

**கோப்பு: `infra/main.bicep`**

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

### 3. கணினி ஒதுக்கிய அடையாளத்துடன் Container App

**கோப்பு: `infra/app/container-app.bicep`**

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

### 4. RBAC பங்கு ஒதுக்கீட்டுத் தொகுதி

**கோப்பு: `infra/core/role-assignment.bicep`**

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

### 5. நிர்வகிக்கப்பட்ட அடையாளத்துடன் பயன்பாட்டுக் குறியீடு

**கோப்பு: `src/app.js`**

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

**கோப்பு: `src/package.json`**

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

### 6. பயன்படுத்தி சோதிக்கவும்

இந்தக் கட்டளைகளை இயக்குவது **முடித்த** பிறகே; விடுபட்ட உள்கட்டமைப்பு, Dockerfile, பொருந்தும் `main.parameters.json` ஆகியவற்றை உங்கள் சொந்தத் திட்டத்தில் நிறைவு செய்யுங்கள். azd-இல் அங்கீகரிக்க, `azd auth login`ஐப் பயன்படுத்தவும்; பின்னர் Azure CLI சோதனைகளுக்குத் தனியாக `az login` ஐக் கொண்டு உள்நுழையவும். காட்டப்பட்டுள்ள முனைப்புள்ளிகள் விளக்கத்திற்கானவை; பொதுப் பயன்பாட்டிற்கு முன் பொருத்தமான அணுகல் கட்டுப்பாடுகள் தேவை.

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

**✅ எதிர்பார்க்கப்படும் வெளியீடு:**
```json
{
  "status": "healthy",
  "authentication": "managed-identity"
}
```

**Blob பதிவேற்றத்தைச் சோதிக்கவும்:**
```bash
curl -X POST $APP_URL/upload
```

**✅ எதிர்பார்க்கப்படும் வெளியீடு:**
```json
{
  "success": true,
  "blobName": "file-1700404800000.txt",
  "message": "File uploaded using managed identity!"
}
```

**கொள்கலன் பட்டியலிடலைச் சோதிக்கவும்:**
```bash
curl $APP_URL/containers
```

**✅ எதிர்பார்க்கப்படும் வெளியீடு:**
```json
{
  "containers": ["uploads"],
  "count": 1,
  "message": "Containers listed using managed identity!"
}
```

---

## பொதுவான Azure RBAC பாத்திரங்கள்

### நிர்வகிக்கப்பட்ட அடையாளத்திற்கான உள்ளமைந்த பங்கு ID-கள்

| சேவை | பங்கு பெயர் | பங்கு ID | அனுமதிகள் |
|---------|-----------|---------|-------------|
| **Storage** | Storage Blob Data Reader | `2a2b9908-6ea1-4ae2-8e65-a410df84e7d1` | Blob-களையும் கொள்கலன்களையும் படித்தல் |
| **Storage** | Storage Blob Data Contributor | `ba92f5b4-2d11-453d-a403-e96b0029c9fe` | Blob-களைப் படித்தல், எழுதுதல், நீக்குதல் |
| **Storage** | Storage Queue Data Contributor | `974c5e8b-45b9-4653-ba55-5f855dd0fb88` | வரிசைகளைப் படித்தல், எழுதுதல், நீக்குதல்/செய்திகள் |
| **Key Vault** | Key Vault Secrets User | `4633458b-17de-408a-b874-0445c86b69e6` | இரகசியங்களைப் படித்தல் |
| **Key Vault** | Key Vault Secrets Officer | `b86a8fe4-44ce-4948-aee5-eccb2c155cd7` | இரகசியங்களைப் படித்தல், எழுதுதல், நீக்குதல் |
| **Cosmos DB** | Cosmos DB Built-in Data Reader | `00000000-0000-0000-0000-000000000001` | Cosmos DB தரவைப் படித்தல் |
| **Cosmos DB** | Cosmos DB Built-in Data Contributor | `00000000-0000-0000-0000-000000000002` | Cosmos DB தரவைப் படித்தல், எழுதுதல் |
| **SQL Database** | SQL DB Contributor | `9b7fa17d-e63e-47b0-bb0a-15c516ac86ec` | தரவுத்தள வளங்களை நிர்வகிக்கும்; SQL தரவை அணுக அனுமதி வழங்காது |
| **Service Bus** | Azure Service Bus Data Owner | `090c5cfd-751d-490a-894a-3ce6f1109419` | செய்திகளை அனுப்புதல், பெறுதல், நிர்வகித்தல் |

### பங்கு ID-களைக் கண்டறிவது எப்படி

மேலே உள்ள Cosmos DB for NoSQL-இன் இரண்டு ID-களும் **சொந்த Cosmos தரவுத் தளப் பங்கு வரையறைகள்**, Azure RBAC சந்தா பங்கு ID-கள் அல்ல. அவற்றை ஒதுக்க `az cosmosdb sql role assignment create` (அல்லது `Microsoft.DocumentDB/databaseAccounts/sqlRoleAssignments`)பயன்படுத்தவும்; `az role assignment create`அல்ல. SQL தரவை அணுக, Entra தரவுத்தளப் பயனரும் SQL அனுமதிகளும் தேவை.

```bash
# List all built-in roles
az role definition list --query "[].{Name:roleName, ID:name}" --output table

# Search for specific role
az role definition list --query "[?contains(roleName, 'Storage Blob')].{Name:roleName, ID:name}" --output table

# Get role details
az role definition list --name "Storage Blob Data Contributor"
```

---

## நடைமுறைப் பயிற்சிகள்

**மூன்று பயிற்சிகளுக்கும் ஒருங்கிணைப்புக்கான முன்தேவைகள்:** உங்கள் சொந்தத் திட்டத்தில் செயல்படும் Container App வார்ப்புரு, பொருந்தும் Bicep வளங்கள், Azure CLI/azd உள்நுழைவு, தேவையான பங்குகளை ஒதுக்கும் அதிகாரம் ஆகியவை தேவை. இவை வழிகாட்டப்பட்ட மாற்றங்கள்; தனித்த உள்ளூர் தொடக்கத் திட்டங்கள் அல்ல. மாதிரி வளப் பெயர்களுக்குப் பதிலாக, நீங்கள் பயன்படுத்திய வளப் பெயர்களை இடவும்.

### பயிற்சி 1: ஏற்கெனவே உள்ள பயன்பாட்டிற்கு நிர்வகிக்கப்பட்ட அடையாளத்தை இயக்குதல் ⭐⭐ (நடுத்தரம்)

**இலக்கு**: ஏற்கெனவே உள்ள Container App பயன்படுத்தலில் நிர்வகிக்கப்பட்ட அடையாளத்தைச் சேர்த்தல்

**சூழல்**: இணைப்புச் சரங்களைப் பயன்படுத்தும் Container App உங்களிடம் உள்ளது. அதை நிர்வகிக்கப்பட்ட அடையாளத்திற்கு மாற்றுங்கள்.

**தொடக்க நிலை**: பின்வரும் உள்ளமைவுடன் கூடிய Container App:

```bicep
// ❌ Current: Using connection string
env: [
  {
    name: 'STORAGE_CONNECTION_STRING'
    secretRef: 'storage-connection'
  }
]
```

**படிகள்**:

1. **Bicep-இல் நிர்வகிக்கப்பட்ட அடையாளத்தை இயக்கவும்:**

```bicep
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'myapp'
  identity: {
    type: 'SystemAssigned'  // Add this
  }
  // ... rest of configuration
}
```

2. **Storage அணுகலை வழங்கவும்:**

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

3. **பயன்பாட்டுக் குறியீட்டைப் புதுப்பிக்கவும்:**

**முன்பு (இணைப்புச் சரம்):**
```javascript
const { BlobServiceClient } = require('@azure/storage-blob');

const blobServiceClient = BlobServiceClient.fromConnectionString(
  process.env.STORAGE_CONNECTION_STRING
);
```

**பிறகு (நிர்வகிக்கப்பட்ட அடையாளம்):**
```javascript
const { DefaultAzureCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');

const credential = new DefaultAzureCredential();
const blobServiceClient = new BlobServiceClient(
  `https://${process.env.STORAGE_ACCOUNT_NAME}.blob.core.windows.net`,
  credential
);
```

4. **சூழல் மாறிகளைப் புதுப்பிக்கவும்:**

```bicep
env: [
  {
    name: 'STORAGE_ACCOUNT_NAME'
    value: storageAccountName  // Just the name, no secrets!
  }
  // Remove STORAGE_CONNECTION_STRING
]
```

5. **பயன்படுத்திச் சோதிக்கவும்:**

```bash
# Redeploy
azd up

# Test that it still works
APP_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail -X POST "$APP_URL/upload"
```

**✅ வெற்றிக்கான அளவுகோல்கள்:**
- ✅ பயன்பாடு பிழையின்றிப் பயன்படுத்தப்படுகிறது
- ✅ Storage செயல்பாடுகள் இயங்குகின்றன (பதிவேற்றம், பட்டியலிடல், பதிவிறக்கம்)
- ✅ சூழல் மாறிகளில் இணைப்புச் சரங்கள் இல்லை
- ✅ Azure Portal-இன் "Identity" பலகத்தில் அடையாளம் தெரிகிறது

**சரிபார்ப்பு:**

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

**நேரம்**: 20–30 நிமிடங்கள்

---

### பயிற்சி 2: பயனர் ஒதுக்கிய அடையாளத்துடன் பல சேவைகளை அணுகுதல் ⭐⭐⭐ (மேம்பட்டது)

**இலக்கு**: பல Container Apps பகிர்ந்து பயன்படுத்தும் பயனர் ஒதுக்கிய அடையாளத்தை உருவாக்குதல்

**சூழல்**: ஒரே Storage கணக்கு மற்றும் Key Vault-ஐ அணுக வேண்டிய 3 சிறுநிரல்கள் உங்களிடம் உள்ளன.

**படிகள்**:

1. **பயனர் ஒதுக்கிய அடையாளத்தை உருவாக்கவும்:**

**கோப்பு: `infra/core/identity.bicep`**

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

2. **பயனர் ஒதுக்கிய அடையாளத்திற்கு பங்குகளை ஒதுக்கவும்:**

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

3. **பல Container Apps-களுக்கு அடையாளத்தை ஒதுக்கவும்:**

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

4. **பயன்பாட்டுக் குறியீடு (அனைத்து சேவைகளும் ஒரே முறையைப் பயன்படுத்துகின்றன):**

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

ஒவ்வொரு Container App-இன் இயக்கநேரத்தையும் அமைக்கவும் `AZURE_CLIENT_ID` என `userIdentity.outputs.clientId` மற்றும் `STORAGE_ACCOUNT_NAME` Bicep-இல் உங்கள் சேமிப்பகப் பெயராக அமைக்கவும். அடையாளத்தை மட்டும் ஒதுக்குவதோ அல்லது இயக்குவதோ `azd env set` இந்த இயக்கநேர மதிப்புகளை உள்ளமைக்காது.

5. **பயன்படுத்தவும் சரிபார்க்கவும்:**

```bash
azd up

# Test all services can access storage
# Replace with the actual ingress URLs reported for your three services
curl --fail -X POST "$API_GATEWAY_URL/upload"
curl --fail -X POST "$PRODUCT_SERVICE_URL/upload"
curl --fail -X POST "$ORDER_SERVICE_URL/upload"
```

**✅ வெற்றிக்கான அளவுகோல்கள்:**
- ✅ 3 சேவைகளிலும் பகிரப்படும் ஒரே அடையாளம்
- ✅ அனைத்து சேவைகளும் Storage மற்றும் Key Vault-ஐ அணுக முடியும்
- ✅ ஒரு சேவையை நீக்கினாலும் அடையாளம் நிலைத்திருக்கும்
- ✅ அனுமதி மேலாண்மை மையப்படுத்தப்பட்டுள்ளது

**பயனர் ஒதுக்கிய அடையாளத்தின் நன்மைகள்:**
- நிர்வகிக்க ஒரே அடையாளம்
- சேவைகள் முழுவதும் ஒரே மாதிரியான அனுமதிகள்
- சேவையை நீக்கினாலும் நிலைத்திருக்கும்
- சிக்கலான கட்டமைப்புகளுக்கு ஏற்றது

**நேரம்**: 30-40 நிமிடங்கள்

---

### பயிற்சி 3: Key Vault ரகசிய சுழற்சியைச் செயல்படுத்துதல் ⭐⭐⭐ (மேம்பட்டது)

**நோக்கம்**: மூன்றாம் தரப்பு API விசைகளை Key Vault-இல் சேமித்து, நிர்வகிக்கப்பட்ட அடையாளத்தைப் பயன்படுத்தி அணுகவும்

**சூழல்**: உங்கள் பயன்பாடு வெளிப்புற API-ஐ அழைக்க வேண்டும் (OpenAI, Stripe, SendGrid) இதற்கு API விசைகள் தேவை.

**படிகள்**:

1. **RBAC உடன் Key Vault உருவாக்கவும்:**

**கோப்பு: `infra/core/keyvault.bicep`**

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

2. **ரகசியங்களை Key Vault-இல் சேமிக்கவும்:**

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

3. **ரகசியங்களைப் பெறுவதற்கான பயன்பாட்டுக் குறியீடு:**

**கோப்பு: `src/config.js`**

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

4. **பயன்பாட்டில் ரகசியங்களைப் பயன்படுத்தவும்:**

**கோப்பு: `src/app.js`**

இந்த **மாற்று பயன்பாட்டுக் குறியீட்டுத் துணுக்கு** தேவைப்படுவது `npm install openai`, உண்மையான மூன்றாம் தரப்பு விசை, அணுகக்கூடிய மாதிரி, மேலும் உங்கள் செயல்படும் திட்டத்திலுள்ள உள்கட்டமைப்பு. இது Azure OpenAI deployment-ஐ அல்ல, OpenAI-ஐ நேரடியாக அழைக்கிறது. கீழே உள்ள மாதிரி விசைகள் கோரிக்கையை அங்கீகரிக்காது.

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

5. **பயன்படுத்தி சோதிக்கவும்:**

```bash
azd up

# Test that API keys work
curl -X POST https://myapp.azurecontainerapps.io/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello AI"}'
```

**✅ வெற்றிக்கான அளவுகோல்கள்:**
- ✅ குறியீட்டிலோ சூழல் மாறிகளிலோ API விசைகள் இல்லை
- ✅ பயன்பாடு Key Vault-இலிருந்து விசைகளைப் பெறுகிறது
- ✅ மூன்றாம் தரப்பு API-கள் சரியாகச் செயல்படுகின்றன
- ✅ குறியீட்டை மாற்றாமல் விசைகளைச் சுழற்றலாம்

**ஒரு ரகசியத்தைச் சுழற்றுதல்:**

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

**நேரம்**: 25-35 நிமிடங்கள்

---

## அறிவுச் சோதனை

### 1. அங்கீகார முறைகள் ✓

உங்கள் புரிதலைச் சோதிக்கவும்:

- [ ] **கே1**: மூன்று முக்கிய அங்கீகார முறைகள் யாவை? 
  - **ப**: இணைப்புச் சரங்கள் (மரபுவழி)Key Vault குறிப்புகள் (மாற்றநிலை)நிர்வகிக்கப்பட்ட அடையாளம் (சிறந்தது)

- [ ] **கே2**: இணைப்புச் சரங்களைவிட நிர்வகிக்கப்பட்ட அடையாளம் ஏன் சிறந்தது?
  - **ப**: குறியீட்டில் ரகசியங்கள் இல்லை, தானியங்கி சுழற்சி, முழுமையான தணிக்கைப் பதிவு, RBAC அனுமதிகள்

- [ ] **கே3**: கணினி ஒதுக்கிய அடையாளத்திற்குப் பதிலாக பயனர் ஒதுக்கிய அடையாளத்தை எப்போது பயன்படுத்துவீர்கள்?
  - **ப**: பல வளங்களுக்கிடையே அடையாளத்தைப் பகிரும்போது அல்லது அடையாளத்தின் ஆயுட்காலம் வளத்தின் ஆயுட்காலத்திலிருந்து தனித்திருக்கும்போது

**நடைமுறைச் சரிபார்ப்பு:**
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

### 2. RBAC மற்றும் அனுமதிகள் ✓

உங்கள் புரிதலைச் சோதிக்கவும்:

- [ ] **கே1**: “Storage Blob Data Contributor” என்பதற்கான பங்கு ID என்ன?
  - **ப**: `ba92f5b4-2d11-453d-a403-e96b0029c9fe`

- [ ] **கே2**: “Key Vault Secrets User” என்ன அனுமதிகளை வழங்குகிறது?
  - **ப**: ரகசியங்களைப் படிக்க மட்டுமே அணுகல் (உருவாக்கவோ, புதுப்பிக்கவோ, நீக்கவோ முடியாது)

- [ ] **கே3**: Container App-க்கு Azure SQL அணுகலை எப்படிக் கொடுப்பீர்கள்?
  - **ப**: Microsoft Entra அங்கீகாரத்தை உள்ளமைத்து, அடையாளத்தைத் தரவுத்தளப் பயனராக உருவாக்கி, தேவையான SQL அனுமதிகளை வழங்கவும். “SQL DB Contributor” Azure வளங்களை மட்டுமே நிர்வகிக்கும்; அது வினவல்களை அங்கீகரிக்காது.

**நடைமுறைச் சரிபார்ப்பு:**
```bash
# Find specific role
az role definition list --name "Storage Blob Data Contributor"

# Check what roles are assigned to your identity
PRINCIPAL_ID=$(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv)
az role assignment list --assignee $PRINCIPAL_ID --output table
```

---

### 3. Key Vault ஒருங்கிணைப்பு ✓

உங்கள் புரிதலைச் சோதிக்கவும்:

- [ ] **கே1**: அணுகல் கொள்கைகளுக்குப் பதிலாக Key Vault-இல் RBAC-ஐ எப்படிச் செயல்படுத்துவீர்கள்?
  - **ப**: Bicep-இல் `enableRbacAuthorization: true` அமைக்கவும்

- [ ] **கே2**: நிர்வகிக்கப்பட்ட அடையாள அங்கீகாரத்தைக் கையாளும் Azure SDK நூலகம் எது?
  - **ப**: `@azure/identity` உடன் `DefaultAzureCredential` வகுப்பு

- [ ] **கே3**: Key Vault ரகசியங்கள் எவ்வளவு நேரம் தற்காலிக நினைவகத்தில் இருக்கும்?
  - **ப**: பயன்பாட்டைப் பொறுத்தது; உங்கள் சொந்த தற்காலிகச் சேமிப்பு உத்தியைக் செயல்படுத்தவும்

**நடைமுறைச் சரிபார்ப்பு:**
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

## பாதுகாப்பு சிறந்த நடைமுறைகள்

### ✅ செய்யவேண்டியவை:

1. **உற்பத்திச் சூழலில் எப்போதும் நிர்வகிக்கப்பட்ட அடையாளத்தைப் பயன்படுத்தவும்**
   ```bicep
   identity: {
     type: 'SystemAssigned'
   }
   ```

2. **குறைந்தபட்ச அனுமதியுள்ள RBAC பங்குகளைப் பயன்படுத்தவும்**
   - முடிந்தவரை “Reader” பங்குகளைப் பயன்படுத்தவும்
   - தேவையில்லையெனில் “Owner” அல்லது “Contributor” பங்குகளைத் தவிர்க்கவும்

3. **மூன்றாம் தரப்பு விசைகளை Key Vault-இல் சேமிக்கவும்**
   ```javascript
   const apiKey = await secretClient.getSecret('ThirdPartyApiKey');
   ```

4. **தணிக்கைப் பதிவைச் செயல்படுத்தவும்** (பகுதி வளக் குறியீட்டுத் துணுக்கு; உங்கள் vault மற்றும் workspace அறிவிப்புகளுடன் இணைக்கவும்)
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

5. **dev-க்கு வெவ்வேறு அடையாளங்களைப் பயன்படுத்தவும்/staging/prod**
   ```bash
   azd env new dev
   azd env new staging
   azd env new prod
   ```

6. **ரகசியங்களைத் தவறாமல் சுழற்றவும்**
   - Key Vault ரகசியங்களுக்கு காலாவதி தேதிகளை அமைக்கவும்
   - Azure Functions மூலம் சுழற்சியைத் தானியக்கமாக்கவும்

### ❌ செய்யக்கூடாதவை:

1. **ரகசியங்களை ஒருபோதும் குறியீட்டில் நேரடியாக எழுதாதீர்கள்**
   ```javascript
   // ❌ BAD
   const apiKey = "sk-proj-xxxxxxxxxxxxx";
   ```

2. **உற்பத்திச் சூழலில் இணைப்புச் சரங்களைப் பயன்படுத்தாதீர்கள்**
   ```javascript
   // ❌ BAD
   BlobServiceClient.fromConnectionString(process.env.STORAGE_CONNECTION_STRING)
   ```

3. **அதிகப்படியான அனுமதிகளை வழங்காதீர்கள்**
   ```bicep
   // ❌ BAD - too much access
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8e3af657-a8ff-443c-a75c-2fe8c4bcb635')
   
   // ✅ GOOD - least privilege
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '2a2b9908-6ea1-4ae2-8e65-a410df84e7d1')
   ```

4. **ரகசியங்களைப் பதிவுசெய்யாதீர்கள்**
   ```javascript
   // ❌ BAD
   console.log('API Key:', apiKey);
   
   // ✅ GOOD
   console.log('API Key retrieved successfully');
   ```

5. **சூழல்களுக்கிடையே உற்பத்தி அடையாளங்களைப் பகிராதீர்கள்**
   ```bicep
   // ❌ BAD - same identity for dev and prod
   // ✅ GOOD - separate identities per environment
   ```

---

## சிக்கல் தீர்க்கும் வழிகாட்டி

### சிக்கல்: Azure Storage-ஐ அணுகும்போது “Unauthorized” பிழை

**அறிகுறிகள்:**
```
Error: Unauthorized (403)
AuthorizationPermissionMismatch: This request is not authorized to perform this operation
```

**கண்டறிதல்:**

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

**தீர்வுகள்:**

1. **சரியான RBAC பங்கை வழங்கவும்:**
```bash
STORAGE_ID=$(az storage account show --name mystorageaccount --resource-group rg-myapp --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Storage Blob Data Contributor" \
  --scope $STORAGE_ID
```

2. **பரப்பப்படுவதற்குக் காத்திருக்கவும் (இதற்கு 5-10 நிமிடங்கள் ஆகலாம்):**
```bash
# Check role assignment status
az role assignment list --assignee $PRINCIPAL_ID --scope $STORAGE_ID
```

3. **பயன்பாட்டுக் குறியீடு சரியான சான்றைப் பயன்படுத்துகிறதா எனச் சரிபார்க்கவும்:**
```javascript
// Make sure you're using DefaultAzureCredential
const credential = new DefaultAzureCredential();
```

---

### சிக்கல்: Key Vault அணுகல் மறுக்கப்பட்டது

**அறிகுறிகள்:**
```
Error: Forbidden (403)
The user, group or application does not have secrets get permission
```

**கண்டறிதல்:**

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

**தீர்வுகள்:**

1. **Key Vault-இல் RBAC-ஐச் செயல்படுத்தவும்:**
```bash
az keyvault update \
  --name $KV_NAME \
  --enable-rbac-authorization true
```

2. **Key Vault Secrets User பங்கை வழங்கவும்:**
```bash
KV_ID=$(az keyvault show --name $KV_NAME --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Key Vault Secrets User" \
  --scope $KV_ID
```

---

### சிக்கல்: DefaultAzureCredential உள்ளூரில் தோல்வியடைகிறது

**அறிகுறிகள்:**
```
Error: DefaultAzureCredential failed to retrieve a token
CredentialUnavailableError: No credential available
```

**கண்டறிதல்:**

```bash
# Check if you're logged in
az account show

# Check Azure CLI authentication
az ad signed-in-user show
```

**தீர்வுகள்:**

1. **Azure CLI-இல் உள்நுழையவும்:**
```bash
az login
```

2. **Azure சந்தாவை அமைக்கவும்:**
```bash
az account set --subscription "Your Subscription Name"
```

3. **உள்ளூர் மேம்பாட்டிற்கு சூழல் மாறிகளைப் பயன்படுத்தவும்:**
```bash
export AZURE_TENANT_ID="your-tenant-id"
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
```

4. **அல்லது உள்ளூரில் வேறு சான்றைப் பயன்படுத்தவும்:**
```javascript
const { DefaultAzureCredential, AzureCliCredential } = require('@azure/identity');

// Use AzureCliCredential for local dev
const credential = process.env.NODE_ENV === 'production' 
  ? new DefaultAzureCredential()
  : new AzureCliCredential();
```

---

### சிக்கல்: பங்கு ஒதுக்கீடு பரவுவதற்கு மிக அதிக நேரம் ஆகிறது

**அறிகுறிகள்:**
- பங்கு வெற்றிகரமாக ஒதுக்கப்பட்டது
- இன்னும் 403 பிழைகள் வருகின்றன
- இடையிடையே அணுகல் கிடைக்கிறது (சில நேரங்களில் செயல்படும், சில நேரங்களில் செயல்படாது)

**விளக்கம்:**
Azure RBAC மாற்றங்கள் உலகளவில் பரவுவதற்கு 5-10 நிமிடங்கள் ஆகலாம்.

**தீர்வு:**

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

## செலவுக் கருத்துகள்

### நிர்வகிக்கப்பட்ட அடையாளச் செலவுகள்

| வளம் | செலவு |
|----------|------|
| **நிர்வகிக்கப்பட்ட அடையாளம்** | 🆓 **இலவசம்** - கட்டணம் இல்லை |
| **RBAC பங்கு ஒதுக்கீடுகள்** | 🆓 **இலவசம்** - கட்டணம் இல்லை |
| **Microsoft Entra ID டோக்கன் கோரிக்கைகள்** | 🆓 **இலவசம்** - சேர்க்கப்பட்டுள்ளது |
| **Key Vault செயல்பாடுகள்** | $10,000 செயல்பாடுகளுக்கு 0.03 |
| **Key Vault ரகசியச் சேமிப்பு** | தற்போதைய விலையைச் சரிபார்க்கவும்; ஒவ்வொரு ரகசியத்திற்கும் மாதாந்திர சேமிப்புக் கட்டணம் உண்டு என்று கருதாதீர்கள் |

**நிர்வகிக்கப்பட்ட அடையாளம் பணத்தைச் சேமிப்பது::**
- ✅ சேவைகளுக்கிடையிலான அங்கீகாரத்திற்கான Key Vault செயல்பாடுகளை நீக்குவதன் மூலம்
- ✅ பாதுகாப்புச் சம்பவங்களைக் குறைப்பதன் மூலம் (சான்றுகள் கசியாது)
- ✅ செயல்பாட்டுச் சுமையைக் குறைப்பதன் மூலம் (கைமுறை சுழற்சி தேவையில்லை)

பயன்பாட்டுக் கோரிக்கைகளின் எண்ணிக்கை Key Vault செயல்பாடுகளின் எண்ணிக்கைக்குச் சமமல்ல: தற்காலிகச் சேமிப்பு மற்றும் சுழற்சி முறைகளே ரகசிய வாசிப்புச் செலவுகளைத் தீர்மானிக்கின்றன. அடையாளம் கணக்கீட்டுச் செலவுகளை நீக்காது/சேமிப்புச் செலவுகள். உங்கள் பிராந்தியத்திற்கான [Key Vault விலை](https://azure.microsoft.com/pricing/details/key-vault/) மற்றும் Azure விலை கணிப்பானைச் சரிபார்க்கவும்; கோரிக்கை எண்ணிக்கையை மட்டும் வைத்து மாதாந்திரச் சேமிப்பை ஊகிக்காதீர்கள்.

---

## மேலும் அறிக

### அதிகாரப்பூர்வ ஆவணங்கள்
- [Azure Managed Identity](https://learn.microsoft.com/entra/identity/managed-identities-azure-resources/overview)
- [Azure RBAC](https://learn.microsoft.com/azure/role-based-access-control/overview)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/overview)
- [DefaultAzureCredential](https://learn.microsoft.com/dotnet/api/azure.identity.defaultazurecredential)

### SDK ஆவணங்கள்
- [@azure/identity (Node.js)](https://www.npmjs.com/package/@azure/identity)
- [Azure.Identity (C#)](https://www.nuget.org/packages/Azure.Identity/)
- [azure-identity (Python)](https://pypi.org/project/azure-identity/)

### இந்தப் பாடத்திட்டத்தின் அடுத்த படிகள்
- ← முந்தையது: [உள்ளமைவு மேலாண்மை](configuration.md)
- → அடுத்து: [குறியீடாக உள்கட்டமைப்பு](../chapter-04-infrastructure/README.md)
- 🏠 [பாடத்திட்ட முகப்பு](../../README.md)

### தொடர்புடைய எடுத்துக்காட்டுகள்
- [Microsoft Foundry Models அரட்டை எடுத்துக்காட்டு](../../../../examples/azure-openai-chat) - Microsoft Foundry Models-க்கு நிர்வகிக்கப்பட்ட அடையாளத்தைப் பயன்படுத்துகிறது
- [மைக்ரோசேவைகள் எடுத்துக்காட்டு](../../../../examples/microservices) - பல சேவைகளுக்கான அங்கீகார முறைகள்

---

## சுருக்கம்

**நீங்கள் கற்றுக்கொண்டவை:**
- ✅ மூன்று அங்கீகார முறைகள் (இணைப்புச் சரங்கள், Key Vault, நிர்வகிக்கப்பட்ட அடையாளம்)
- ✅ AZD-இல் நிர்வகிக்கப்பட்ட அடையாளத்தைச் செயல்படுத்தி உள்ளமைப்பது எப்படி
- ✅ Azure சேவைகளுக்கான RBAC பங்கு ஒதுக்கீடுகள்
- ✅ மூன்றாம் தரப்பு ரகசியங்களுக்கான Key Vault ஒருங்கிணைப்பு
- ✅ பயனர் ஒதுக்கிய மற்றும் கணினி ஒதுக்கிய அடையாளங்கள்
- ✅ பாதுகாப்புச் சிறந்த நடைமுறைகள் மற்றும் சிக்கல் தீர்த்தல்

**முக்கியக் குறிப்புகள்:**
1. **உற்பத்திச் சூழலில் எப்போதும் நிர்வகிக்கப்பட்ட அடையாளத்தைப் பயன்படுத்தவும்** - ரகசியங்கள் இல்லை, தானியங்கி சுழற்சி
2. **குறைந்தபட்ச அனுமதியுள்ள RBAC பங்குகளைப் பயன்படுத்தவும்** - தேவையான அனுமதிகளை மட்டும் வழங்கவும்
3. **மூன்றாம் தரப்பு விசைகளை Key Vault-இல் சேமிக்கவும்** - மையப்படுத்தப்பட்ட ரகசிய மேலாண்மை
4. **ஒவ்வொரு சூழலுக்கும் தனித்த அடையாளங்களைப் பயன்படுத்தவும்** - dev, staging, prod ஆகியவற்றைத் தனிமைப்படுத்தவும்
5. **தணிக்கைப் பதிவைச் செயல்படுத்தவும்** - யார் எதை அணுகினார்கள் என்பதைக் கண்காணிக்கவும்

**அடுத்த படிகள்:**
1. மேலுள்ள நடைமுறைப் பயிற்சிகளை முடிக்கவும்
2. ஏற்கனவே உள்ள பயன்பாட்டை இணைப்புச் சரங்களிலிருந்து நிர்வகிக்கப்பட்ட அடையாளத்திற்கு மாற்றவும்
3. தொடக்கநிலை deployment செயல்முறையை மீண்டும் பார்க்கவும்: [முதல் திட்டம்](../chapter-01-foundation/first-project.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->