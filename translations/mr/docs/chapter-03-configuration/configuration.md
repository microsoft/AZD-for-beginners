# कॉन्फिगरेशन मार्गदर्शक

**प्रकरण नेव्हिगेशन:**
- **📚 अभ्यासक्रमाचे मुख्यपृष्ठ**: [नवशिक्यांसाठी AZD](../../README.md)
- **📖 सध्याचे प्रकरण**: प्रकरण 3 - कॉन्फिगरेशन आणि प्रमाणीकरण
- **⬅मागील**: [तुमचा पहिला प्रकल्प](../chapter-01-foundation/first-project.md)
- **➡पुढील**: [डिप्लॉयमेंट मार्गदर्शक](../chapter-04-infrastructure/deployment-guide.md)
- **🚀 पुढील प्रकरण**: [प्रकरण 4: कोड स्वरूपातील पायाभूत सुविधा](../chapter-04-infrastructure/deployment-guide.md)

## परिचय

> याच्या आधारे पुनरावलोकन केले: `azd 1.37.2` (नोव्हेंबर 2026). Bash कमांड्ससाठी प्रकल्प आधीच azd सह सुरू केलेला असल्याचे गृहीत धरले आहे. संपूर्ण फाइल म्हणून स्पष्टपणे वर्णन केलेले नसल्यास, YAML/Bicep चे नमुने हे संबंधित प्रकल्प फाइल्समध्ये समाविष्ट करण्यासाठीचे तुकडे आहेत; ते स्वतंत्रपणे चालवता येणारे प्रकल्प नाहीत.

या सर्वसमावेशक मार्गदर्शकात विकास आणि डिप्लॉयमेंट कार्यप्रवाह अधिक प्रभावी करण्यासाठी Azure Developer CLI कॉन्फिगर करण्याच्या सर्व पैलूंचा समावेश आहे. तुम्ही कॉन्फिगरेशनची श्रेणीरचना, एन्व्हायर्नमेंट व्यवस्थापन, प्रमाणीकरण पद्धती आणि कार्यक्षम व सुरक्षित Azure डिप्लॉयमेंटसाठी उपयुक्त प्रगत कॉन्फिगरेशन पद्धती शिकाल.

## शिकण्याची उद्दिष्टे

हा धडा संपेपर्यंत तुम्ही:
- azd कॉन्फिगरेशनची श्रेणीरचना आत्मसात कराल आणि सेटिंग्जना प्राधान्य कसे दिले जाते ते समजून घ्याल
- ग्लोबल आणि प्रकल्प-विशिष्ट सेटिंग्ज प्रभावीपणे कॉन्फिगर कराल
- वेगवेगळ्या कॉन्फिगरेशनसह अनेक एन्व्हायर्नमेंट व्यवस्थापित कराल
- सुरक्षित प्रमाणीकरण आणि अधिकृतीकरण पद्धती अंमलात आणाल
- गुंतागुंतीच्या परिस्थितींसाठी प्रगत कॉन्फिगरेशन पद्धती समजून घ्याल

## अध्ययन निष्पत्ती

हा धडा पूर्ण केल्यानंतर तुम्ही पुढील गोष्टी करू शकाल:
- प्रभावी विकास कार्यप्रवाहांसाठी azd कॉन्फिगर करणे
- अनेक डिप्लॉयमेंट एन्व्हायर्नमेंट तयार करणे आणि व्यवस्थापित करणे
- सुरक्षित कॉन्फिगरेशन व्यवस्थापन पद्धती अंमलात आणणे
- कॉन्फिगरेशनशी संबंधित समस्यांचे निवारण करणे
- संस्थेच्या विशिष्ट गरजांनुसार azd चे वर्तन बदलणे

या सर्वसमावेशक मार्गदर्शकात विकास आणि डिप्लॉयमेंट कार्यप्रवाह अधिक प्रभावी करण्यासाठी Azure Developer CLI कॉन्फिगर करण्याच्या सर्व पैलूंचा समावेश आहे.

## azd प्रकल्पातील AI एजंट समजून घेणे

AI एजंट तुमच्यासाठी नवीन असतील, तर azd च्या संदर्भात त्यांच्याबद्दल विचार करण्याचा हा एक सोपा मार्ग आहे.

### एजंट म्हणजे काय?

एजंट हा सॉफ्टवेअरचा असा भाग आहे जो विनंती स्वीकारू शकतो, तिच्यावर विचार करू शकतो आणि कृती करू शकतो—बहुतेकदा AI मॉडेलला कॉल करून, डेटा शोधून किंवा इतर सेवा वापरून. azd प्रकल्पात एजंट ही तुमच्या वेब फ्रंटएंड किंवा API बॅकएंडप्रमाणेच आणखी एक **सेवा** असते.

### azd प्रकल्पाच्या रचनेत एजंट कसे बसतात

azd प्रकल्प तीन स्तरांनी बनलेला असतो: **पायाभूत सुविधा**, **कोड**, आणि **कॉन्फिगरेशन**. इतर कोणत्याही सेवेप्रमाणेच एजंट या स्तरांशी जोडले जातात:

| स्तर | पारंपरिक अॅपसाठी काय करतो | एजंटसाठी काय करतो |
|-------|-------------------------------------|---------------------------|
| **पायाभूत सुविधा** (`infra/`) | वेब अॅप आणि डेटाबेस उपलब्ध करतो | AI मॉडेल एंडपॉइंट, शोध अनुक्रमणिका किंवा एजंट होस्ट उपलब्ध करतो |
| **कोड** (`src/`) | तुमच्या फ्रंटएंड आणि API चा सोर्स कोड असतो | तुमच्या एजंटचे लॉजिक आणि प्रॉम्प्ट व्याख्या असतात |
| **कॉन्फिगरेशन** (`azure.yaml`) | तुमच्या सेवा आणि त्यांची होस्टिंग ठिकाणे सूचीबद्ध करतो | तुमचा एजंट सेवा म्हणून सूचीबद्ध करून त्याचा कोड आणि होस्ट दर्शवतो |

### याची भूमिका: `azure.yaml`

आत्ता सिंटॅक्स पाठ करण्याची गरज नाही. संकल्पनात्मकदृष्ट्या, `azure.yaml` ही अशी फाइल आहे ज्यात तुम्ही azd ला सांगता: *"माझे अॅप्लिकेशन या सेवांनी बनलेले आहे आणि त्यांचा कोड येथे सापडेल."*

तुमच्या प्रकल्पात AI एजंट असल्यास, `azure.yaml` त्याला फक्त सेवांपैकी एक म्हणून सूचीबद्ध करते. त्यानंतर azd योग्य पायाभूत सुविधा उपलब्ध करतो (उदाहरणार्थ Microsoft Foundry Models एंडपॉइंट किंवा एजंट होस्ट करण्यासाठी Container App) आणि तुमचा एजंट कोड डिप्लॉय करतो—अगदी वेब अॅप किंवा API प्रमाणेच.

याचा अर्थ मूलभूत पातळीवर नवीन असे काही शिकण्याची गरज नाही. azd वेब सेवा कशी व्यवस्थापित करतो हे समजत असल्यास, तो एजंट कसा व्यवस्थापित करतो हेही तुम्हाला आधीच समजते.

## कॉन्फिगरेशनची श्रेणीरचना

azd मध्ये कॉन्फिगरेशनसाठी स्वतंत्र ठिकाणे आहेत; एकच सार्वत्रिक स्तर नाही:
- **ग्लोबल वापरकर्ता प्राधान्ये**: `~/.azd/config.json`, यांच्याद्वारे व्यवस्थापित: `azd config`.
- **प्रकल्पाची व्याख्या**: `azure.yaml` सेवा, पायाभूत सुविधा आणि हुक्स निर्दिष्ट करते.
- **स्थानिक एन्व्हायर्नमेंट निवड**: `.azure/config.json`.
- **प्रत्येक एन्व्हायर्नमेंटची मूल्ये**: `.azure/<name>/.env`, यांच्याद्वारे व्यवस्थापित: `azd env`; अतिरिक्त सेटिंग्ज त्या एन्व्हायर्नमेंटच्या येथे असतात: `config.json`.
- **फ्लॅग आणि प्रक्रिया व्हेरिएबल्स**: केवळ विशिष्ट कमांड/प्रदाता समर्थित करत असलेल्या सेटिंग्जना अधिलिखित करतात.

कोणतेही मनमानी `azd env set` मूल्य आपोआप पायाभूत सुविधेचा पॅरामीटर किंवा डिप्लॉय केलेल्या अॅप्लिकेशनची सेटिंग बनत नाही. पॅरामीटर फाइलमध्ये, समर्थित सेवा कॉन्फिगरेशनमध्ये किंवा हुकमध्ये त्याचा स्पष्ट संदर्भ द्या.

## ग्लोबल कॉन्फिगरेशन

### ग्लोबल डीफॉल्ट सेट करणे
```bash
# Set default subscription
azd config set defaults.subscription "12345678-1234-1234-1234-123456789abc"

# Set default location
azd config set defaults.location "eastus2"

# View all global configuration
azd config show

# Remove a configuration
azd config unset defaults.location
```

### सामान्य ग्लोबल सेटिंग्ज
```bash
# Discover supported settings instead of inventing configuration keys
azd config options
azd config list-alpha

# Explicit opt-in only: use Azure CLI credentials rather than azd's default login
azd config set auth.useAzCliAuth true
# Restore azd's default credential behavior
azd config unset auth.useAzCliAuth

# Use per-command flags for supported behavior
azd show --output json
azd deploy --timeout 1800   # seconds; stops waiting, not the Azure-side deployment
```

## 🏗️ प्रकल्प कॉन्फिगरेशन

### azure.yaml ची रचना
ही `azure.yaml` फाइल तुमच्या azd प्रकल्पाचा केंद्रबिंदू आहे:

```yaml
# Minimum configuration
name: my-awesome-app
metadata:
  template: my-template@1.0.0

# Service definitions
services:
  # Frontend service
  web:
    project: ./src/web              # Source code location
    language: js                    # Programming language
    host: appservice               # Azure service type
    dist: dist                     # Build output directory
    
  # Backend API service  
  api:
    project: ./src/api
    language: python
    host: containerapp
    docker:
      context: .
      path: Dockerfile
    
# Infrastructure configuration
infra:
  provider: bicep                   # Infrastructure provider
  path: ./infra                    # Infrastructure code location

# Deployment hooks
hooks:
  preprovision:                    # Before infrastructure deployment
    shell: sh
    run: |
      echo "Preparing infrastructure..."
      ./scripts/validate-config.sh
      
  postprovision:                   # After infrastructure deployment
    shell: pwsh
    run: |
      Write-Host "Infrastructure deployed successfully"
      ./scripts/setup-database.ps1
      
  predeploy:                       # Before application deployment
    shell: sh
    run: |
      echo "Building application..."
      npm run build
      
  postdeploy:                      # After application deployment
    shell: sh
    run: |
      echo "Running post-deployment tests..."
      npm run test:integration

# Pipeline configuration
pipeline:
  provider: github                 # CI/CD provider
  variables:
    - AZURE_CLIENT_ID
    - AZURE_TENANT_ID
  secrets:
    - AZURE_CLIENT_SECRET
```

हे **प्रकल्प व्याख्येचे उदाहरण**, आहे, पुरवलेला स्टार्टर नाही. ते चालवण्यापूर्वी संदर्भ दिलेल्या सोर्स डिरेक्टरी, हुक स्क्रिप्ट्स, पॅकेज स्क्रिप्ट्स आणि जुळणाऱ्या `infra/main.bicep`/`main.parameters.json` तयार करा. डेटाबेस पायाभूत सुविधांमध्ये असतात; `postgres` हा अंगभूत सेवा होस्ट नाही. पायाभूत सुविधांचे पॅरामीटर्स प्रदात्याच्या पॅरामीटर फाइलमध्ये जातात, यात नाही: `infra.parameters`.

### सेवा कॉन्फिगरेशन पर्याय

#### होस्ट प्रकार
```yaml
services:
  web-static:
    host: staticwebapp           # Azure Static Web Apps
    
  web-dynamic:
    host: appservice            # Azure App Service
    
  api-containers:
    host: containerapp          # Azure Container Apps
    
  api-functions:
    host: function              # Azure Functions
    
  api-spring:
    host: springapp             # Azure Spring Apps
```

#### भाषा-विशिष्ट बिल्ड हुक्स

पुढील सेवा तुकडे हुक्सचे उदाहरण दाखवतात; ते प्रत्येक सेवेच्या प्रत्यक्ष `project` आणि `host`. `buildCommand` आणि `startCommand` हे सर्वसाधारण azd सेवा गुणधर्म नाहीत. स्टार्टअप अॅप्लिकेशन, Dockerfile किंवा होस्टच्या पायाभूत सुविधांमध्ये कॉन्फिगर करा.

```yaml
services:
  node-app:
    project: ./src/node
    host: appservice
    language: js
    hooks:
      prepackage:
        shell: sh
        run: npm run build
    
  python-app:
    project: ./src/python
    host: appservice
    language: python
    
  dotnet-app:
    project: ./src/dotnet
    host: appservice
    language: csharp
    
  java-app:
    project: ./src/java
    host: appservice
    language: java
```

## 🌟 एन्व्हायर्नमेंट व्यवस्थापन

### एन्व्हायर्नमेंट तयार करणे
```bash
# Create a new environment
azd env new development

# Create with specific location
azd env new staging --location "westus2"

# Create from template
azd env new production --subscription "prod-sub-id" --location "eastus"
```

### एन्व्हायर्नमेंट कॉन्फिगरेशन
एन्व्हायर्नमेंटची मुख्य मूल्ये येथे असतात: `.azure/<env-name>/.env`, ज्यात यांचा समावेश आहे: `AZURE_ENV_NAME`, `AZURE_SUBSCRIPTION_ID`, आणि `AZURE_LOCATION`. अतिरिक्त एन्व्हायर्नमेंट JSON सेटिंग्जसाठी वापरा: `azd env config get/set` . पुढील JSON हे **संकल्पनात्मक अॅप्लिकेशन स्थितीचे उदाहरण**, आहे, azd कॉन्फिगरेशन स्कीमा नाही; ते azd च्या फाइल्समध्ये कॉपी करू नका:

```json
{
  "version": 1,
  "environmentName": "development",
  "subscriptionId": "12345678-1234-1234-1234-123456789abc",
  "location": "eastus2",
  "resourceGroupName": "rg-myapp-dev-eastus2",
  "services": {
    "web": {
      "resourceId": "/subscriptions/.../resourceGroups/.../providers/Microsoft.Web/sites/web-abc123",
      "endpoints": ["https://web-abc123.azurewebsites.net"]
    },
    "api": {
      "resourceId": "/subscriptions/.../resourceGroups/.../providers/Microsoft.App/containerApps/api-def456",
      "endpoints": ["https://api-def456.azurecontainerapps.io"]
    }
  }
}
```

### एन्व्हायर्नमेंट व्हेरिएबल्स

**केवळ साध्या मजकुरातील प्रात्यक्षिक.** सामान्य `azd env set` मूल्ये येथे लिहिली जातात: `.azure/<name>/.env` आणि वाचन कमांड्सद्वारे प्रदर्शित होऊ शकतात. उदाहरणातील API की खरे क्रेडेन्शियल म्हणून वापरू नका. सीक्रेटसाठी वापरा: `azd env set-secret` आणि रनटाइमवर स्पष्ट जोडणी करा.

```bash
# Set environment-specific variables
azd env set DATABASE_URL "postgresql://user:pass@host:5432/db"
azd env set API_KEY "secret-api-key"
azd env set DEBUG "true"

# View environment variables
azd env get-values

# Expected output:
# DATABASE_URL=postgresql://user:pass@host:5432/db
# API_KEY=secret-api-key
# DEBUG=true

# Remove environment variable
azd env unset DEBUG

# Verify removal
azd env get-values | grep DEBUG
# (should return nothing)
```

### एन्व्हायर्नमेंट टेम्पलेट्स
सुसंगत सेटअपसाठी प्रकल्पाच्या रूटमध्ये एक **गोपनीय माहिती नसलेली, स्वतः देखभाल केलेली** `.env.example` तयार करा. azd या नावाची फाइल आपोआप लोड करत नाही: `env.template`:
```bash
# Required variables
AZURE_SUBSCRIPTION_ID=
AZURE_LOCATION=

# Application settings
DATABASE_NAME=
API_BASE_URL=
STORAGE_ACCOUNT_NAME=

# Optional development settings
DEBUG=false
LOG_LEVEL=info
```

### टीममध्ये एन्व्हायर्नमेंट शेअर करणे

एकापेक्षा जास्त व्यक्ती प्रकल्पावर काम करत असताना, तुम्हाला यावर सहमती करावी लागते: **रेपॉजिटरीसोबत काय जाईल आणि स्थानिक पातळीवर काय राहील**. azd प्रत्येक एन्व्हायर्नमेंट एका `.azure/` फोल्डरमध्ये ठेवतो आणि त्यातील सर्व काही कमिट करू नये.

**यामध्ये काय आहे: `.azure/`:**

```
.azure/
├── config.json              # which env is currently selected (local)
└── <env-name>/
    ├── config.json          # additional environment settings
    └── .env                 # subscription, location, outputs; may contain secrets!
```

**gitignore मध्ये काय ठेवावे.** azd चे डीफॉल्ट `.gitignore` आधीच हे वगळते: `.azure/`. तसेच ठेवा— `.env` फाइल्समध्ये सीक्रेट असू शकतात आणि रिसोर्स ID ते उपलब्ध करणाऱ्या व्यक्तीपुरते विशिष्ट असतात. प्रत्येक सहकारी स्थानिक पातळीवर **स्वतःचे** एन्व्हायर्नमेंट तयार करतो:

```bash
# Every developer runs this once to get their own isolated environment
azd env new dev-alice
azd up
```

**एन्व्हायर्नमेंट दरम्यान स्विच करणे.** अनेक एन्व्हायर्नमेंट व्यवस्थापित करणारा डेव्हलपर कमांड्स चालवण्यापूर्वी सक्रिय एन्व्हायर्नमेंट निवडतो:

```bash
azd env list                 # see all local environments and which is default
azd env select staging       # make 'staging' the active environment
azd env get-values           # confirm you're pointed at the right one
```

**टीमला गोपनीय माहिती नसलेली डीफॉल्ट मूल्ये देणे.** हे कमिट करा: `.env.example` वगळलेल्या या डिरेक्टरीबाहेर: `.azure/` . नवीन सहकारी ती स्थानिक वगळलेल्या फाइलमध्ये कॉपी करतात, मूल्ये भरतात आणि याच्या मदतीने स्पष्टपणे इम्पोर्ट करतात: `azd env set --file <local-file>`. कार्यरत एन्व्हायर्नमेंटवर रिकामे प्लेसहोल्डर कधीही इम्पोर्ट करू नका.

**CI मधील एन्व्हायर्नमेंट/CD.** पाइपलाइन तुमचा स्थानिक `.azure/` फोल्डर वाचत नाहीत. त्याऐवजी एन्व्हायर्नमेंटची मूल्ये पाइपलाइन व्हेरिएबल्स/सीक्रेट म्हणून द्या आणि azd ती प्रक्रियेच्या एन्व्हायर्नमेंटमधून वाचतो:

```bash
# In CI, azd reads these from the environment, not from .azure/
export AZURE_ENV_NAME=production
export AZURE_LOCATION=eastus2
export AZURE_SUBSCRIPTION_ID="<sub-id>"
azd provision --no-prompt
azd deploy --no-prompt
```

> **साधारण नियम:** पायाभूत सुविधांचा कोड (`infra/`, `azure.yaml`) Git मध्ये शेअर केला जातो; एन्व्हायर्नमेंटची *स्थिती आणि सीक्रेट* (`.azure/`) प्रत्येक डेव्हलपर आणि पाइपलाइनसाठी स्वतंत्र असतात. `azd pipeline config` तुमच्यासाठी पाइपलाइन व्हेरिएबल्स आपोआप सेट करते.

## 🔐 प्रमाणीकरण कॉन्फिगरेशन

### Azure CLI एकत्रीकरण
```bash
# Explicit opt-in; NOT the default
azd config set auth.useAzCliAuth true

# Login with specific tenant
az login --tenant "<tenant-id>"

# Set default subscription
az account set --subscription "<subscription-id>"
```

### Service Principal प्रमाणीकरण
CI/CD पाइपलाइनसाठी:
```bash
# Set environment variables
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
export AZURE_TENANT_ID="your-tenant-id"

# Authenticate azd explicitly (prefer pipeline federation over a long-lived secret)
azd auth login --client-id "$AZURE_CLIENT_ID" \
  --client-secret "$AZURE_CLIENT_SECRET" --tenant-id "$AZURE_TENANT_ID"
```

### Managed Identity
Azure वर होस्ट केलेल्या एन्व्हायर्नमेंटसाठी:
```bash
# Enable managed identity authentication
azd auth login --managed-identity
# Alternative: choose an identity assigned to the host by client ID
azd auth login --managed-identity --client-id "<managed-identity-client-id>"
```

## 🏗️ पायाभूत सुविधा कॉन्फिगरेशन

### Bicep पॅरामीटर्स
पायाभूत सुविधांचे पॅरामीटर्स येथे कॉन्फिगर करा: `infra/main.parameters.json`:
```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": {
      "value": "${AZURE_ENV_NAME}"
    },
    "location": {
      "value": "${AZURE_LOCATION}"
    },
    "appServiceSkuName": {
      "value": "B1"
    },
    "databaseSkuName": {
      "value": "Standard_B1ms"
    }
  }
}
```

### Terraform कॉन्फिगरेशन
Terraform प्रकल्पांसाठी azd यातील प्लेसहोल्डर बदलतो: `infra/main.tfvars.json`. ही नावे घोषित केलेल्या Terraform इनपुट व्हेरिएबल्सशी जुळली पाहिजेत:
```json
{
  "environment_name": "${AZURE_ENV_NAME}",
  "location": "${AZURE_LOCATION}",
  "app_service_sku": "B1"
}
```

## 🚀 डिप्लॉयमेंट कॉन्फिगरेशन

### बिल्ड कॉन्फिगरेशन
```yaml
# In azure.yaml
services:
  web:
    project: ./src/web
    host: appservice
    language: js
    dist: build
    hooks:
      prepackage:
        shell: sh
        run: |
          set -e
          NODE_ENV=production REACT_APP_API_URL="$API_URL" npm run build:prod
    
  api:
    project: ./src/api
    host: appservice
    language: python
    hooks:
      prepackage:
        shell: sh
        run: |
          set -e
          python -m pip install -r requirements.txt
          PYTHONPATH=src python -m pytest tests/
```

### Docker कॉन्फिगरेशन
```yaml
services:
  api:
    project: ./src/api
    host: containerapp
    docker:
      context: .
      path: Dockerfile
      buildArgs:
        - NODE_ENV=production
        - API_VERSION=v1.0.0
```
पथ सेवा प्रकल्पाच्या सापेक्ष आहेत. Dockerfile ने वापरात असलेली कोणतीही `ARG` मूल्ये घोषित केली पाहिजेत. मल्टी-स्टेज बिल्डसाठी डिप्लॉय करण्यायोग्य टप्पा शेवटी ठेवा किंवा कस्टम पॅकेजिंग कार्यप्रवाह वापरा; `docker.target` हा पुनरावलोकन केलेल्या स्कीमामध्ये समर्थित गुणधर्म नाही.

## 🔧 प्रगत कॉन्फिगरेशन

### कस्टम रिसोर्स नामकरण
```yaml
# azure.yaml fragment: override resource-group discovery where appropriate
resourceGroup: rg-${AZURE_ENV_NAME}
```

प्रत्यक्ष रिसोर्स नावे Bicep/Terraform मध्ये परिभाषित करा आणि रिसोर्स ग्रुपची निर्मिती या सेटिंगशी सुसंगत ठेवा. सर्वसाधारण `naming.storageAccount` किंवा `naming.keyVault` कॉन्फिगरेशन की उपलब्ध नाहीत.

### नेटवर्क कॉन्फिगरेशन
```json
{
  "vnetAddressPrefix": { "value": "10.0.0.0/16" },
  "subnetAddressPrefix": { "value": "10.0.1.0/24" },
  "enablePrivateEndpoints": { "value": true }
}
```

या **उदाहरणादाखल पॅरामीटर नोंदी** यामध्ये समाविष्ट करा: `infra/main.parameters.json` येथे: `parameters`, आणि संबंधित पॅरामीटर्स Bicep मध्ये घोषित करून वापरा. या नोंदी स्वतःहून काही करत नाहीत.

### मॉनिटरिंग कॉन्फिगरेशन
Application Insights आणि Log Analytics Bicep/Terraform मध्ये उपलब्ध करा आणि तुमच्या SDK मध्ये अॅप्लिकेशन टेलिमेट्री कॉन्फिगर करा. या रिसोर्सची निर्मिती करणारा सर्वसाधारण उच्च-स्तरीय `monitoring` ब्लॉक यामध्ये नाही: `azure.yaml` . पहा: [मॉनिटरिंग पायाभूत सुविधा](../chapter-04-infrastructure/provisioning.md#-monitoring-and-observability).

## 🎯 एन्व्हायर्नमेंट-विशिष्ट कॉन्फिगरेशन

### विकास एन्व्हायर्नमेंट
```bash
# .azure/development/.env
DEBUG=true
LOG_LEVEL=debug
ENABLE_HOT_RELOAD=true
MOCK_EXTERNAL_APIS=true
```

### स्टेजिंग एन्व्हायर्नमेंट
```bash
# .azure/staging/.env
DEBUG=false
LOG_LEVEL=info
ENABLE_MONITORING=true
USE_PRODUCTION_APIS=true
```

### प्रॉडक्शन एन्व्हायर्नमेंट
```bash
# .azure/production/.env
DEBUG=false
LOG_LEVEL=error
ENABLE_MONITORING=true
ENABLE_SECURITY_HEADERS=true
```

## 🔍 कॉन्फिगरेशन पडताळणी

### कॉन्फिगरेशन पडताळा
```bash
# Inspect supported global settings and current project
azd config options
azd show

# Test environment variables
azd env get-values

# Validate infrastructure
azd provision --preview
```

### कॉन्फिगरेशन स्क्रिप्ट्स
पडताळणी स्क्रिप्ट्स येथे तयार करा: `scripts/`:

```bash
#!/bin/bash
# scripts/validate-config.sh

echo "Validating configuration..."

# Check required environment variables
if [ -z "$AZURE_SUBSCRIPTION_ID" ]; then
  echo "Error: AZURE_SUBSCRIPTION_ID not set"
  exit 1
fi

# Ask azd to load the project (not full schema or infrastructure validation)
if ! azd show --output json; then
  echo "Error: Could not load the azd project"
  exit 1
fi

echo "Configuration validation passed!"
```

## 🎓 सर्वोत्तम पद्धती

### 1. एन्व्हायर्नमेंट व्हेरिएबल्स वापरा
```yaml
# Good: Use environment variables
database:
  connectionString: ${DATABASE_CONNECTION_STRING}

```

संवेदनशील मूल्ये थेट कोडमध्ये लिहिणे टाळा (स्वतंत्र उदाहरणात्मक कॉन्फिगरेशन; त्याच फाइलमधील दुसरी `database` की नाही):

```yaml
# Avoid: Hardcode sensitive values
database:
  connectionString: "Server=myserver;Database=mydb;User=myuser;Password=mypassword"
```

### 2. कॉन्फिगरेशन फाइल्स व्यवस्थित ठेवा
```
.azure/
├── config.json              # Global project config
├── development/
│   ├── config.json         # Dev environment config
│   └── .env                # Dev environment variables
├── staging/
│   ├── config.json         # Staging environment config
│   └── .env                # Staging environment variables
└── production/
    ├── config.json         # Production environment config
    └── .env                # Production environment variables
```

### 3. आवृत्ती नियंत्रणासाठी विचारात घेण्याच्या बाबी
```bash
# .gitignore
.azure/*/config.json         # Environment configs (contain resource IDs)
.azure/*/.env               # Environment variables (may contain secrets)
.env                        # Local environment file
```

### 4. कॉन्फिगरेशन दस्तऐवजीकरण
तुमच्या कॉन्फिगरेशनचे दस्तऐवजीकरण येथे करा: `CONFIG.md`:
```markdown
# Configuration Guide

## Required Environment Variables
- `DATABASE_CONNECTION_STRING`: Connection string for the database
- `API_KEY`: API key for external service
- `STORAGE_ACCOUNT_KEY`: Azure Storage account key

## Environment-Specific Settings
- Development: Uses local database, debug logging enabled
- Staging: Uses staging database, info logging
- Production: Uses production database, error logging only
```

## 🎯 प्रत्यक्ष सरावाचे व्यायाम

### व्यायाम 1: अनेक एन्व्हायर्नमेंटचे कॉन्फिगरेशन (15 मिनिटे)

**उद्दिष्ट**: वेगवेगळ्या मूल्यांसह तीन स्थानिक एन्व्हायर्नमेंट तयार आणि कॉन्फिगर करा. आधीच सुरू केलेल्या प्रकल्पात सुरुवात करा; ही नावे आधीपासून असल्यास न वापरलेली नावे वापरा. तुमचे टेम्पलेट ही अॅप्लिकेशन-विशिष्ट मूल्ये वापरेपर्यंत ती टेलिमेट्री/रनटाइम सेटिंग्ज बदलत नाहीत.

```bash
# Create development environment
azd env new dev
azd env set LOG_LEVEL debug
azd env set ENABLE_TELEMETRY false
azd env set APP_INSIGHTS_SAMPLING 100

# Create staging environment
azd env new staging
azd env set LOG_LEVEL info
azd env set ENABLE_TELEMETRY true
azd env set APP_INSIGHTS_SAMPLING 50

# Create production environment
azd env new production
azd env set LOG_LEVEL error
azd env set ENABLE_TELEMETRY true
azd env set APP_INSIGHTS_SAMPLING 10

# Verify each environment
azd env select dev && azd env get-values
azd env select staging && azd env get-values
azd env select production && azd env get-values
```

**यशाचे निकष:**
- [ ] तीन एन्व्हायर्नमेंट यशस्वीपणे तयार झाली
- [ ] प्रत्येक एन्व्हायर्नमेंटचे कॉन्फिगरेशन वेगळे आहे
- [ ] त्रुटींशिवाय एन्व्हायर्नमेंट दरम्यान स्विच करता येते
- [ ] `azd env list` तिन्ही एन्व्हायर्नमेंट दाखवते

### व्यायाम 2: Key Vault सीक्रेट संदर्भ (10-20 मिनिटे)

**उद्दिष्ट**: साध्या मजकुराऐवजी Key Vault संदर्भ साठवा. **सुरुवातीची स्थिती:** सुरू केलेले एन्व्हायर्नमेंट, Azure साइन-इन आणि चाचणी सीक्रेट तयार करण्याची/वाचण्याची परवानगी असलेला Key Vault प्रवेश. Vault ऑपरेशन्ससाठी शुल्क लागू शकते.

```bash
# Follow the interactive prompts; use a dummy training value, not a production key
azd env set-secret TRAINING_API_KEY

# Set non-secret config
azd env set DB_HOST "mydb.postgres.database.azure.com"
azd env set DB_NAME "production_db"

# Inspect .azure/<environment>/.env locally: TRAINING_API_KEY should
# contain an azd Key Vault reference, not the dummy secret text.
# Do not print resolved values in CI or shared terminal logs.
```

**यशाचे निकष:**
- [ ] परस्परसंवादी कमांड निवडलेला vault आणि सीक्रेट संदर्भ दाखवते
- [ ] स्थानिक `.env` मध्ये चाचणी सीक्रेटऐवजी संदर्भ आहे
- [ ] रनटाइम ओळख/RBAC आणि वापर अजूनही कॉन्फिगर करणे आवश्यक आहे हे स्पष्ट करता येते

**सामान्य समस्या:** 403 त्रुटीसाठी vault ची योग्य डेटा-प्लेन भूमिका आणि बदल लागू होण्यासाठी वेळ आवश्यक असतो; `azd env set ... --secret` ही वैध कमांड नाही. सामान्य `get-values`/`get-value` आउटपुटमधील संवेदनशील माहिती लपवली असेल असे गृहीत धरू नका. प्रशिक्षणासाठीचा संदर्भ याने काढा: `azd env unset TRAINING_API_KEY`; यामुळे vault मधील सीक्रेट हटत नाही. ते तुम्ही तयार केले असल्यास स्वतंत्रपणे हटवले पाहिजे.

## पुढील पावले

- [तुमचा पहिला प्रकल्प](../chapter-01-foundation/first-project.md) - कॉन्फिगरेशन प्रत्यक्षात वापरा
- [डिप्लॉयमेंट मार्गदर्शक](../chapter-04-infrastructure/deployment-guide.md) - डिप्लॉयमेंटसाठी कॉन्फिगरेशन वापरा
- [रिसोर्स उपलब्ध करणे](../chapter-04-infrastructure/provisioning.md) - प्रॉडक्शनसाठी तयार कॉन्फिगरेशन

## संदर्भ

- [azd कॉन्फिगरेशन संदर्भ](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [azure.yaml स्कीमा](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-schema)
- [एन्व्हायर्नमेंट व्हेरिएबल्स](https://learn.microsoft.com/azure/developer/azure-developer-cli/manage-environment-variables)

---

**प्रकरण नेव्हिगेशन:**
- **📚 अभ्यासक्रमाचे मुख्यपृष्ठ**: [नवशिक्यांसाठी AZD](../../README.md)
- **📖 सध्याचा अध्याय**: अध्याय 3 - कॉन्फिगरेशन आणि प्रमाणीकरण
- **⬅️ मागील**: [तुमचा पहिला प्रकल्प](../chapter-01-foundation/first-project.md)
- **➡️ पुढील अध्याय**: [अध्याय 4: कोड म्हणून पायाभूत सुविधा](../chapter-04-infrastructure/deployment-guide.md)
- **पुढील धडा**: [प्रमाणीकरण आणि सुरक्षा](authsecurity.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->