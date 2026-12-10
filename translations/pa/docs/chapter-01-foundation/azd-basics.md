# AZD ਦੀਆਂ ਬੁਨਿਆਦੀ ਗੱਲਾਂ - ਮੁੱਖ ਧਾਰਨਾਵਾਂ ਅਤੇ ਬੁਨਿਆਦ

**ਅਧਿਆਇ ਨੈਵੀਗੇਸ਼ਨ:**
- **📚 ਕੋਰਸ ਦਾ ਮੁੱਖ ਪੰਨਾ**: [ਸ਼ੁਰੂਆਤੀ ਵਰਤੋਂਕਾਰਾਂ ਲਈ AZD](../../README.md)
- **📖 ਮੌਜੂਦਾ ਅਧਿਆਇ**: ਅਧਿਆਇ 1 - ਬੁਨਿਆਦ ਅਤੇ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ
- **⬅️ ਪਿਛਲਾ**: [ਕੋਰਸ ਦੀ ਝਲਕ](../../README.md#-chapter-1-foundation--quick-start)
- **➡️ ਅਗਲਾ**: [ਇੰਸਟਾਲੇਸ਼ਨ ਅਤੇ ਸੈੱਟਅੱਪ](installation.md)
- **🚀 ਅਗਲਾ ਅਧਿਆਇ**: [ਅਧਿਆਇ 2: AI-ਪਹਿਲਾਂ ਵਿਕਾਸ](../chapter-02-ai-development/microsoft-foundry-integration.md)

## ਜਾਣ-ਪਛਾਣ

> ਇਸ ਦੇ ਆਧਾਰ 'ਤੇ ਸਮੀਖਿਆ ਕੀਤੀ ਗਈ `azd 1.37.2` (ਨਵੰਬਰ 2026). Bash ਕਮਾਂਡਾਂ ਵਿੱਚ ਹਵਾਲਾ-ਚਿੰਨ੍ਹਾਂ ਵਾਲੇ ਪਲੇਸਹੋਲਡਰ ਹੁੰਦੇ ਹਨ, ਜਿਨ੍ਹਾਂ ਨੂੰ ਤੁਹਾਨੂੰ ਬਦਲਣਾ ਲਾਜ਼ਮੀ ਹੈ। ਟੈਂਪਲੇਟ ਵਰਕਫਲੋ ਵਰਤਦੇ ਹਨ `.` ਮੌਜੂਦਾ ਡਾਇਰੈਕਟਰੀ ਸ਼ੁਰੂ ਕਰਨ ਲਈ; ਡਾਇਰੈਕਟਰੀ ਆਰਗੂਮੈਂਟ ਨਾ ਦੇਣ 'ਤੇ, ਟੈਂਪਲੇਟ ਸ਼ੁਰੂ ਕਰਨ ਨਾਲ ਇੱਕ ਸਬਡਾਇਰੈਕਟਰੀ ਬਣਦੀ ਹੈ ਅਤੇ ਤੁਹਾਡੇ ਸ਼ੈੱਲ ਦੀ ਮੌਜੂਦਾ ਵਰਕਿੰਗ ਡਾਇਰੈਕਟਰੀ ਨਹੀਂ ਬਦਲਦੀ। ਉੱਨਤ ਸਨਿੱਪਟ ਸਿਰਫ਼ ਉਦਾਹਰਨਾਂ ਹਨ, ਪੂਰੇ ਪ੍ਰੋਜੈਕਟ ਨਹੀਂ।

ਇਹ ਪਾਠ ਤੁਹਾਨੂੰ Azure Developer CLI ਨਾਲ ਜਾਣੂ ਕਰਵਾਉਂਦਾ ਹੈ (ਅਜ਼ਡ), ਇੱਕ ਸ਼ਕਤੀਸ਼ਾਲੀ ਕਮਾਂਡ-ਲਾਈਨ ਟੂਲ ਜੋ ਸਥਾਨਕ ਵਿਕਾਸ ਤੋਂ Azure 'ਤੇ ਡਿਪਲੌਇਮੈਂਟ ਤੱਕ ਦੇ ਤੁਹਾਡੇ ਸਫ਼ਰ ਨੂੰ ਤੇਜ਼ ਕਰਦਾ ਹੈ। ਤੁਸੀਂ ਬੁਨਿਆਦੀ ਧਾਰਨਾਵਾਂ, ਮੁੱਖ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਸਿੱਖੋਗੇ ਅਤੇ ਸਮਝੋਗੇ ਕਿ azd ਕਲਾਊਡ-ਨੇਟਿਵ ਐਪਲੀਕੇਸ਼ਨਾਂ ਦੀ ਡਿਪਲੌਇਮੈਂਟ ਨੂੰ ਕਿਵੇਂ ਆਸਾਨ ਬਣਾਉਂਦਾ ਹੈ।

## ਸਿੱਖਣ ਦੇ ਟੀਚੇ

ਇਸ ਪਾਠ ਦੇ ਅੰਤ ਤੱਕ, ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:
- ਸਮਝਣਾ ਕਿ Azure Developer CLI ਕੀ ਹੈ ਅਤੇ ਇਸਦਾ ਮੁੱਖ ਉਦੇਸ਼ ਕੀ ਹੈ
- ਟੈਂਪਲੇਟਾਂ, ਵਾਤਾਵਰਣਾਂ ਅਤੇ ਸੇਵਾਵਾਂ ਦੀਆਂ ਮੁੱਖ ਧਾਰਨਾਵਾਂ ਸਿੱਖਣਾ
- ਟੈਂਪਲੇਟ-ਅਧਾਰਿਤ ਵਿਕਾਸ ਅਤੇ Infrastructure as Code ਸਮੇਤ ਮੁੱਖ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਬਾਰੇ ਜਾਣਨਾ
- azd ਪ੍ਰੋਜੈਕਟ ਦੀ ਬਣਤਰ ਅਤੇ ਵਰਕਫਲੋ ਸਮਝਣਾ
- ਆਪਣੇ ਵਿਕਾਸ ਵਾਤਾਵਰਣ ਲਈ azd ਇੰਸਟਾਲ ਅਤੇ ਕੌਂਫਿਗਰ ਕਰਨ ਲਈ ਤਿਆਰ ਹੋਣਾ

## ਸਿੱਖਣ ਦੇ ਨਤੀਜੇ

ਇਹ ਪਾਠ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:
- ਆਧੁਨਿਕ ਕਲਾਊਡ ਵਿਕਾਸ ਵਰਕਫਲੋ ਵਿੱਚ azd ਦੀ ਭੂਮਿਕਾ ਸਮਝਾਉਣਾ
- azd ਪ੍ਰੋਜੈਕਟ ਦੀ ਬਣਤਰ ਦੇ ਹਿੱਸਿਆਂ ਦੀ ਪਛਾਣ ਕਰਨਾ
- ਦੱਸਣਾ ਕਿ ਟੈਂਪਲੇਟ, ਵਾਤਾਵਰਣ ਅਤੇ ਸੇਵਾਵਾਂ ਇਕੱਠੇ ਕਿਵੇਂ ਕੰਮ ਕਰਦੇ ਹਨ
- azd ਨਾਲ Infrastructure as Code ਦੇ ਲਾਭ ਸਮਝਣਾ
- ਵੱਖ-ਵੱਖ azd ਕਮਾਂਡਾਂ ਅਤੇ ਉਨ੍ਹਾਂ ਦੇ ਉਦੇਸ਼ ਪਛਾਣਨਾ

## Azure Developer CLI ਕੀ ਹੈ (ਅਜ਼ਡ)?

Azure Developer CLI (ਅਜ਼ਡ) ਇੱਕ ਕਮਾਂਡ-ਲਾਈਨ ਟੂਲ ਹੈ, ਜੋ ਸਥਾਨਕ ਵਿਕਾਸ ਤੋਂ Azure 'ਤੇ ਡਿਪਲੌਇਮੈਂਟ ਤੱਕ ਦੇ ਤੁਹਾਡੇ ਸਫ਼ਰ ਨੂੰ ਤੇਜ਼ ਕਰਨ ਲਈ ਬਣਾਇਆ ਗਿਆ ਹੈ। ਇਹ Azure 'ਤੇ ਕਲਾਊਡ-ਨੇਟਿਵ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣ, ਡਿਪਲੌਇ ਕਰਨ ਅਤੇ ਪ੍ਰਬੰਧਿਤ ਕਰਨ ਦੀ ਪ੍ਰਕਿਰਿਆ ਨੂੰ ਆਸਾਨ ਬਣਾਉਂਦਾ ਹੈ।

### azd ਨਾਲ ਤੁਸੀਂ ਕੀ ਡਿਪਲੌਇ ਕਰ ਸਕਦੇ ਹੋ?

azd ਕਈ ਤਰ੍ਹਾਂ ਦੇ ਵਰਕਲੋਡਾਂ ਨੂੰ ਸਹਾਰਾ ਦਿੰਦਾ ਹੈ—ਅਤੇ ਇਹ ਸੂਚੀ ਲਗਾਤਾਰ ਵਧ ਰਹੀ ਹੈ। ਅੱਜ ਤੁਸੀਂ azd ਦੀ ਵਰਤੋਂ ਇਹ ਡਿਪਲੌਇ ਕਰਨ ਲਈ ਕਰ ਸਕਦੇ ਹੋ:

| ਵਰਕਲੋਡ ਦੀ ਕਿਸਮ | ਉਦਾਹਰਨਾਂ | ਕੀ ਵਰਕਫਲੋ ਇੱਕੋ ਜਿਹਾ ਹੈ? |
|---------------|----------|----------------|
| **ਰਵਾਇਤੀ ਐਪਲੀਕੇਸ਼ਨਾਂ** | ਵੈੱਬ ਐਪਾਂ, REST API, ਸਥਿਰ ਸਾਈਟਾਂ | ✅ `azd up` |
| **ਸੇਵਾਵਾਂ ਅਤੇ ਮਾਈਕ੍ਰੋਸੇਵਾਵਾਂ** | Container Apps, Function Apps, ਕਈ-ਸੇਵਾਵਾਂ ਵਾਲੇ ਬੈਕਐਂਡ | ✅ `azd up` |
| **AI-ਸਮਰੱਥ ਐਪਲੀਕੇਸ਼ਨਾਂ** | Microsoft Foundry Models ਨਾਲ ਚੈਟ ਐਪਾਂ, AI Search ਨਾਲ RAG ਹੱਲ | ✅ `azd up` |
| **ਬੁੱਧੀਮਾਨ ਏਜੰਟ** | Foundry 'ਤੇ ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ, ਕਈ-ਏਜੰਟਾਂ ਦਾ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ | ✅ `azd up` |

ਮੁੱਖ ਗੱਲ ਇਹ ਹੈ ਕਿ **ਤੁਸੀਂ ਜੋ ਵੀ ਡਿਪਲੌਇ ਕਰ ਰਹੇ ਹੋਵੋ, azd ਦਾ ਜੀਵਨ-ਚੱਕਰ ਇੱਕੋ ਜਿਹਾ ਰਹਿੰਦਾ ਹੈ**. ਤੁਸੀਂ ਪ੍ਰੋਜੈਕਟ ਸ਼ੁਰੂ ਕਰਦੇ ਹੋ, ਬੁਨਿਆਦੀ ਢਾਂਚਾ ਮੁਹੱਈਆ ਕਰਦੇ ਹੋ, ਆਪਣਾ ਕੋਡ ਡਿਪਲੌਇ ਕਰਦੇ ਹੋ, ਆਪਣੀ ਐਪ ਦੀ ਨਿਗਰਾਨੀ ਕਰਦੇ ਹੋ ਅਤੇ ਸਰੋਤਾਂ ਦੀ ਸਫ਼ਾਈ ਕਰਦੇ ਹੋ—ਭਾਵੇਂ ਇਹ ਸਧਾਰਨ ਵੈੱਬਸਾਈਟ ਹੋਵੇ ਜਾਂ ਉੱਨਤ AI ਏਜੰਟ।

ਇਹ ਨਿਰੰਤਰਤਾ ਜਾਣ-ਬੁੱਝ ਕੇ ਰੱਖੀ ਗਈ ਹੈ। azd AI ਸਮਰੱਥਾਵਾਂ ਨੂੰ ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਵੱਲੋਂ ਵਰਤੀ ਜਾ ਸਕਣ ਵਾਲੀ ਇੱਕ ਹੋਰ ਕਿਸਮ ਦੀ ਸੇਵਾ ਮੰਨਦਾ ਹੈ, ਨਾ ਕਿ ਬੁਨਿਆਦੀ ਤੌਰ 'ਤੇ ਵੱਖਰੀ ਚੀਜ਼। azd ਦੇ ਨਜ਼ਰੀਏ ਤੋਂ, Microsoft Foundry Models ਨਾਲ ਚੱਲਣ ਵਾਲਾ ਚੈਟ ਐਂਡਪੌਇੰਟ ਕੌਂਫਿਗਰ ਅਤੇ ਡਿਪਲੌਇ ਕਰਨ ਲਈ ਬਸ ਇੱਕ ਹੋਰ ਸੇਵਾ ਹੈ।

### 🎯 AZD ਕਿਉਂ ਵਰਤਣਾ ਹੈ? ਅਸਲ-ਦੁਨੀਆ ਦੀ ਤੁਲਨਾ

ਆਓ ਡਾਟਾਬੇਸ ਵਾਲੀ ਸਧਾਰਨ ਵੈੱਬ ਐਪ ਡਿਪਲੌਇ ਕਰਨ ਦੀ ਤੁਲਨਾ ਕਰੀਏ:

#### ❌ AZD ਤੋਂ ਬਿਨਾਂ: Azure 'ਤੇ ਹੱਥੀਂ ਡਿਪਲੌਇਮੈਂਟ (30+ ਮਿੰਟ)

**Bash ਦੀ ਤੁਲਨਾ ਸਿਰਫ਼ ਸਮਝਾਉਣ ਲਈ ਹੈ, ਚਲਾਉਣਯੋਗ ਐਪਲੀਕੇਸ਼ਨ ਸਟਾਰਟਰ ਨਹੀਂ.** ਇਹ ਮੰਨਿਆ ਗਿਆ ਹੈ ਕਿ ਐਪਲੀਕੇਸ਼ਨ ਕੋਡ ਪਹਿਲਾਂ ਤੋਂ ਮੌਜੂਦ ਹੈ, ਸਰੋਤਾਂ ਦੇ ਨਾਂ ਵਿਲੱਖਣ ਹਨ, Azure CLI ਨਾਲ ਪ੍ਰਮਾਣੀਕਰਨ ਹੋ ਚੁੱਕਾ ਹੈ ਅਤੇ ਲੋੜੀਂਦੀਆਂ CLI ਐਕਸਟੈਂਸ਼ਨਾਂ ਮੌਜੂਦ ਹਨ। ਸਿਰੇ ਤੋਂ ਸਿਰੇ ਤੱਕ ਸਮਰਥਿਤ ਰਾਹ ਲਈ ਹੇਠਾਂ ਦਿੱਤੀ ਟੈਂਪਲੇਟ ਕਸਰਤ ਵਰਤੋ।

```bash
# Step 1: Create resource group
az group create --name myapp-rg --location eastus

# Step 2: Create App Service Plan
az appservice plan create --name myapp-plan \
  --resource-group myapp-rg \
  --sku B1 --is-linux

# Step 3: Create Web App
az webapp create --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --plan myapp-plan \
  --runtime "NODE:22-lts"

# Step 4: Create Cosmos DB account (10-15 minutes)
az cosmosdb create --name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --kind MongoDB

# Step 5: Create database
az cosmosdb mongodb database create \
  --account-name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --name tododb

# Step 6: Create collection
az cosmosdb mongodb collection create \
  --account-name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --database-name tododb \
  --name todos

# Step 7: Get connection string
CONN_STR=$(az cosmosdb keys list \
  --name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --type connection-strings \
  --query "connectionStrings[0].connectionString" -o tsv)

# Step 8: Configure app settings
az webapp config appsettings set \
  --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --settings MONGODB_URI="$CONN_STR"

# Step 9: Enable logging
az webapp log config --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --application-logging filesystem \
  --detailed-error-messages true

# Step 10: Set up Application Insights
az monitor app-insights component create \
  --app myapp-insights \
  --location eastus \
  --resource-group myapp-rg

# Step 11: Link App Insights to Web App
INSTRUMENTATION_KEY=$(az monitor app-insights component show \
  --app myapp-insights \
  --resource-group myapp-rg \
  --query "instrumentationKey" -o tsv)

az webapp config appsettings set \
  --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --settings APPINSIGHTS_INSTRUMENTATIONKEY="$INSTRUMENTATION_KEY"

# Step 12: Build application locally
npm install
npm run build

# Step 13: Create deployment package
zip -r app.zip . -x "*.git*" "node_modules/*"

# Step 14: Deploy application
az webapp deployment source config-zip \
  --resource-group myapp-rg \
  --name myapp-web-unique123 \
  --src app.zip

# Step 15: Wait and pray it works 🙏
# (No automated validation, manual testing required)
```

**ਸਮੱਸਿਆਵਾਂ:**
- ❌ ਕ੍ਰਮ ਅਨੁਸਾਰ ਯਾਦ ਰੱਖਣ ਅਤੇ ਚਲਾਉਣ ਲਈ 15+ ਕਮਾਂਡਾਂ
- ❌ 30-45 ਮਿੰਟ ਦਾ ਹੱਥੀਂ ਕੰਮ
- ❌ ਗ਼ਲਤੀਆਂ ਹੋਣ ਦੀ ਸੰਭਾਵਨਾ (ਟਾਈਪ ਦੀਆਂ ਗ਼ਲਤੀਆਂ, ਗ਼ਲਤ ਪੈਰਾਮੀਟਰ)
- ❌ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਨੂੰ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਸੰਭਾਲਣਾ ਲਾਜ਼ਮੀ ਹੈ; ਡੀਬੱਗ ਲੌਗ ਅਤੇ ਸ਼ੈੱਲ ਟ੍ਰੇਸਿੰਗ ਉਨ੍ਹਾਂ ਨੂੰ ਉਜਾਗਰ ਕਰ ਸਕਦੇ ਹਨ
- ❌ ਕੁਝ ਗ਼ਲਤ ਹੋਣ 'ਤੇ ਆਪਣੇ ਆਪ ਵਾਪਸ ਕਰਨ ਦੀ ਕੋਈ ਵਿਵਸਥਾ ਨਹੀਂ
- ❌ ਟੀਮ ਦੇ ਮੈਂਬਰਾਂ ਲਈ ਦੁਬਾਰਾ ਬਣਾਉਣਾ ਔਖਾ
- ❌ ਹਰ ਵਾਰ ਵੱਖਰਾ (ਦੁਹਰਾਉਣਾ ਸੰਭਵ ਨਹੀਂ)

#### ✅ AZD ਨਾਲ: ਸਵੈਚਾਲਿਤ ਡਿਪਲੌਇਮੈਂਟ (5 ਕਮਾਂਡਾਂ, 10-15 ਮਿੰਟ)

```bash
# Step 1: Initialize from template
azd init --template todo-nodejs-mongo .

# Step 2: Authenticate
azd auth login

# Step 3: Select the environment created during init
azd env select dev

# Step 4: Preview changes (optional but recommended)
azd provision --preview

# Step 5: Deploy everything
azd up

# ✨ Done! Everything is deployed, configured, and monitored
```

**ਫ਼ਾਇਦੇ:**
- ✅ **5 ਕਮਾਂਡਾਂ** 15+ ਹੱਥੀਂ ਕਦਮਾਂ ਦੇ ਮੁਕਾਬਲੇ
- ✅ **10-15 ਮਿੰਟ** ਕੁੱਲ ਸਮਾਂ (ਜ਼ਿਆਦਾਤਰ ਸਮਾਂ Azure ਦੀ ਉਡੀਕ ਵਿੱਚ)
- ✅ **ਹੱਥੀਂ ਗ਼ਲਤੀਆਂ ਘੱਟ** - ਇਕਸਾਰ, ਟੈਂਪਲੇਟ-ਅਧਾਰਿਤ ਵਰਕਫਲੋ
- ✅ **ਰਹੱਸਾਂ ਦੀ ਸੁਰੱਖਿਅਤ ਸੰਭਾਲ** - ਕਈ ਟੈਂਪਲੇਟ Azure-ਪ੍ਰਬੰਧਿਤ ਰਹੱਸ-ਸਟੋਰੇਜ ਵਰਤਦੇ ਹਨ
- ✅ **ਦੁਹਰਾਈ ਜਾ ਸਕਣ ਵਾਲੀਆਂ ਡਿਪਲੌਇਮੈਂਟਾਂ** - ਹਰ ਵਾਰ ਇੱਕੋ ਵਰਕਫਲੋ
- ✅ **ਦੁਹਰਾਈ ਜਾ ਸਕਣ ਵਾਲੀਆਂ ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਦੀਆਂ ਪਰਿਭਾਸ਼ਾਵਾਂ** - ਕੋਟੇ, ਖੇਤਰ ਦੀ ਉਪਲਬਧਤਾ ਅਤੇ ਟੈਂਪਲੇਟ ਵਰਜਨਾਂ ਦੇ ਅਧੀਨ
- ✅ **ਟੀਮ ਲਈ ਤਿਆਰ** - ਕੋਈ ਵੀ ਇੱਕੋ ਕਮਾਂਡਾਂ ਨਾਲ ਡਿਪਲੌਇ ਕਰ ਸਕਦਾ ਹੈ
- ✅ **Infrastructure as Code** - ਵਰਜਨ ਕੰਟਰੋਲ ਹੇਠ Bicep ਟੈਂਪਲੇਟ
- ✅ **ਟੈਂਪਲੇਟ ਵਿੱਚ ਪਰਿਭਾਸ਼ਿਤ ਨਿਗਰਾਨੀ** - ਜਦੋਂ ਟੈਂਪਲੇਟ ਵਿੱਚ ਸ਼ਾਮਲ ਹੋਵੇ ਤਾਂ Application Insights

### ਸਮਾਂ ਅਤੇ ਭਰੋਸੇਯੋਗਤਾ

ਉੱਪਰ ਦਿੱਤੇ ਸਮੇਂ ਅੰਦਾਜ਼ੇ ਹਨ, ਬੈਂਚਮਾਰਕ ਨਹੀਂ। azd ਤੁਹਾਡੇ ਵੱਲੋਂ ਆਪਸ ਵਿੱਚ ਤਾਲਮੇਲ ਕਰਨ ਵਾਲੀਆਂ ਕਮਾਂਡਾਂ ਘਟਾਉਂਦਾ ਹੈ, ਪਰ ਡਿਪਲੌਇਮੈਂਟ ਦਾ ਸਮਾਂ ਯਕੀਨੀ ਨਹੀਂ ਬਣਾਉਂਦਾ, ਗ਼ਲਤੀਆਂ ਖ਼ਤਮ ਨਹੀਂ ਕਰਦਾ ਅਤੇ ਐਪਲੀਕੇਸ਼ਨ ਜਾਂ/ਡਾਟਾਬੇਸ ਨੂੰ ਆਪਣੇ ਆਪ ਪਿਛਲੀ ਹਾਲਤ ਵਿੱਚ ਨਹੀਂ ਲਿਆਉਂਦਾ। ਕੰਮ ਕਰਨ ਵਾਲੇ ਵਰਜਨਾਂ ਨੂੰ ਸਰੋਤ ਕੰਟਰੋਲ ਵਿੱਚ ਰੱਖੋ ਅਤੇ ਰਿਕਵਰੀ ਦੀਆਂ ਪ੍ਰਕਿਰਿਆਵਾਂ ਦੀ ਜਾਂਚ ਕਰੋ।

## ਮੁੱਖ ਧਾਰਨਾਵਾਂ

### ਟੈਂਪਲੇਟ
ਟੈਂਪਲੇਟ azd ਦੀ ਬੁਨਿਆਦ ਹਨ। ਇਨ੍ਹਾਂ ਵਿੱਚ ਸ਼ਾਮਲ ਹੁੰਦਾ ਹੈ:
- **ਐਪਲੀਕੇਸ਼ਨ ਕੋਡ** - ਤੁਹਾਡਾ ਸਰੋਤ ਕੋਡ ਅਤੇ ਨਿਰਭਰਤਾਵਾਂ
- **ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਦੀਆਂ ਪਰਿਭਾਸ਼ਾਵਾਂ** - Bicep ਜਾਂ Terraform ਵਿੱਚ ਪਰਿਭਾਸ਼ਿਤ Azure ਸਰੋਤ
- **ਕੌਂਫਿਗਰੇਸ਼ਨ ਫ਼ਾਈਲਾਂ** - ਸੈਟਿੰਗਾਂ ਅਤੇ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ
- **ਡਿਪਲੌਇਮੈਂਟ ਸਕ੍ਰਿਪਟਾਂ** - ਸਵੈਚਾਲਿਤ ਡਿਪਲੌਇਮੈਂਟ ਵਰਕਫਲੋ

### ਵਾਤਾਵਰਣ
ਵਾਤਾਵਰਣ ਵੱਖ-ਵੱਖ ਡਿਪਲੌਇਮੈਂਟ ਟੀਚਿਆਂ ਨੂੰ ਦਰਸਾਉਂਦੇ ਹਨ:
- **ਵਿਕਾਸ** - ਜਾਂਚ ਅਤੇ ਵਿਕਾਸ ਲਈ
- **ਸਟੇਜਿੰਗ** - ਪ੍ਰੋਡਕਸ਼ਨ ਤੋਂ ਪਹਿਲਾਂ ਦਾ ਵਾਤਾਵਰਣ
- **ਪ੍ਰੋਡਕਸ਼ਨ** - ਚੱਲ ਰਿਹਾ ਪ੍ਰੋਡਕਸ਼ਨ ਵਾਤਾਵਰਣ

ਹਰੇਕ ਵਾਤਾਵਰਣ ਦੀਆਂ ਆਪਣੀਆਂ ਇਹ ਚੀਜ਼ਾਂ ਹੁੰਦੀਆਂ ਹਨ:
- ਵਾਤਾਵਰਣ ਦਾ ਨਾਂ ਅਤੇ ਮੁੱਲ; ਸਰੋਤਾਂ ਦੀ ਅਲੱਗਤਾ ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਦੇ ਟੈਂਪਲੇਟ 'ਤੇ ਨਿਰਭਰ ਕਰਦੀ ਹੈ
- ਕੌਂਫਿਗਰੇਸ਼ਨ ਸੈਟਿੰਗਾਂ
- ਡਿਪਲੌਇਮੈਂਟ ਦੀ ਸਥਿਤੀ

### ਸੇਵਾਵਾਂ
ਵਿੱਚ ਸੇਵਾਵਾਂ `azure.yaml` ਡਿਪਲੌਇ ਕੀਤੇ ਜਾ ਸਕਣ ਵਾਲੇ ਐਪਲੀਕੇਸ਼ਨ ਹਿੱਸਿਆਂ ਦਾ ਵਰਣਨ ਕਰਦੀਆਂ ਹਨ:
- **ਫਰੰਟਐਂਡ** - ਵੈੱਬ ਐਪਲੀਕੇਸ਼ਨਾਂ, SPA
- **ਬੈਕਐਂਡ** - API, ਮਾਈਕ੍ਰੋਸੇਵਾਵਾਂ

ਡਾਟਾਬੇਸ ਅਤੇ ਸਟੋਰੇਜ ਆਮ ਤੌਰ 'ਤੇ ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਦੇ ਸਰੋਤਾਂ ਵਜੋਂ ਮੁਹੱਈਆ ਕੀਤੇ ਜਾਂਦੇ ਹਨ, ਨਾ ਕਿ `host: postgres`.

## ਮੁੱਖ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ

### 1. ਟੈਂਪਲੇਟ-ਅਧਾਰਿਤ ਵਿਕਾਸ
```bash
# Browse available templates
azd template list

# Initialize from a template
azd init --template "<template-name>" .
```

### 2. Infrastructure as Code
- **Bicep** - Azure ਦੀ ਡੋਮੇਨ-ਵਿਸ਼ੇਸ਼ ਭਾਸ਼ਾ
- **Terraform** - ਕਈ ਕਲਾਊਡਾਂ ਲਈ ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਦਾ ਟੂਲ
- Bicep ARM ਟੈਂਪਲੇਟਾਂ ਵਿੱਚ ਕੰਪਾਇਲ ਹੁੰਦਾ ਹੈ; ਕੱਚਾ ARM JSON ਵੱਖਰੀ ਬਿਲਟ-ਇਨ ਵਿਸ਼ੇਸ਼ਤਾ ਨਹੀਂ ਹੈ `infra.provider`.

### 3. ਏਕੀਕ੍ਰਿਤ ਵਰਕਫਲੋ
```bash
# Complete deployment workflow
azd up            # Provision + Deploy this is hands off for first time setup

# 🧪 NEW: Preview infrastructure changes before deployment (SAFE)
azd provision --preview    # Simulate infrastructure deployment without making changes

azd provision     # Create Azure resources if you update the infrastructure use this
azd deploy        # Deploy application code or redeploy application code once update
azd down          # Clean up resources
```

#### 🛡️ ਪ੍ਰੀਵਿਊ ਨਾਲ ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਦੀ ਸੁਰੱਖਿਅਤ ਯੋਜਨਾਬੰਦੀ
ਇਹ `azd provision --preview` ਕਮਾਂਡ ਸੁਰੱਖਿਅਤ ਡਿਪਲੌਇਮੈਂਟਾਂ ਲਈ ਵੱਡਾ ਬਦਲਾਅ ਲਿਆਉਂਦੀ ਹੈ:
- **ਡ੍ਰਾਈ-ਰਨ ਵਿਸ਼ਲੇਸ਼ਣ** - ਦਿਖਾਉਂਦੀ ਹੈ ਕਿ ਕੀ ਬਣੇਗਾ, ਬਦਲੇਗਾ ਜਾਂ ਮਿਟੇਗਾ
- **ਬੁਨਿਆਦੀ ਢਾਂਚੇ 'ਤੇ ਕੋਈ ਤਬਦੀਲੀ ਲਾਗੂ ਨਹੀਂ ਹੁੰਦੀ** - ਪ੍ਰੋਵਾਈਡਰ ਦੀਆਂ ਤਬਦੀਲੀਆਂ ਦੀ ਸਮੀਖਿਆ ਕਰਦੀ ਹੈ; ਪਹਿਲਾਂ ਪ੍ਰੋਜੈਕਟ ਹੁੱਕਾਂ ਦੀ ਜਾਂਚ ਕਰੋ, ਕਿਉਂਕਿ ਹੁੱਕ ਅਜਿਹੀਆਂ ਕਮਾਂਡਾਂ ਚਲਾ ਸਕਦੇ ਹਨ ਜਿਨ੍ਹਾਂ ਦੇ ਮਾੜੇ ਅਸਰ ਹੋ ਸਕਦੇ ਹਨ
- **ਟੀਮ ਦਾ ਸਹਿਯੋਗ** - ਡਿਪਲੌਇਮੈਂਟ ਤੋਂ ਪਹਿਲਾਂ ਪ੍ਰੀਵਿਊ ਨਤੀਜੇ ਸਾਂਝੇ ਕਰੋ
- **ਲਾਗਤ ਯੋਜਨਾਬੰਦੀ ਲਈ ਜਾਣਕਾਰੀ** - ਸੁਝਾਏ SKU ਦੀ ਜਾਂਚ ਕਰੋ, ਫਿਰ Azure Pricing Calculator ਨਾਲ ਉਨ੍ਹਾਂ ਦੀ ਕੀਮਤ ਪਤਾ ਕਰੋ; ਪ੍ਰੀਵਿਊ ਕੀਮਤਾਂ ਦੀ ਗਣਨਾ ਨਹੀਂ ਕਰਦਾ

```bash
# Example preview workflow
azd provision --preview           # See what will change
# Review the output, discuss with team
azd provision                     # Apply changes with confidence
```

### 📊 ਦ੍ਰਿਸ਼: AZD ਵਿਕਾਸ ਵਰਕਫਲੋ

```mermaid
graph LR
    %% Initialization Phase
    subgraph Setup & Init
        A[azd init] -->|Initialize project| B[azd auth login]
        B -->|Authenticate| C[azd env new]
        C -->|Create environment| D{First deployment?}
    end

    %% Deployment Phase
    D -->|Yes| E[azd up]
    D -->|No| F[azd provision --preview]
    
    F -->|Review changes| G[azd provision]
    
    %% Operational Phase
    E -->|Provisions & deploys| H((Resources running))
    G -->|Updates infrastructure| H
    
    H -->|Monitor logs/metrics| I[azd monitor]
    
    %% Daily Dev Loop
    J[azd deploy] -->|Redeploy code only| H
    H -->|Make code changes| J
    
    %% Cleanup
    H -->|Teardown resources| K[azd down]

    %% Styling
    style A fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    style E fill:#c8e6c9,stroke:#2e7d32,stroke-width:2px
    style F fill:#fff9c4,stroke:#fbc02d,stroke-width:2px
    style H fill:#d1c4e9,stroke:#512da8,stroke-width:2px
    style J fill:#e1f5fe,stroke:#01579b,stroke-width:1px
    style K fill:#ffcdd2,stroke:#c62828,stroke-width:2px
```

**ਵਰਕਫਲੋ ਦੀ ਵਿਆਖਿਆ:**
1. **Init** - ਟੈਂਪਲੇਟ ਜਾਂ ਨਵੇਂ ਪ੍ਰੋਜੈਕਟ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ
2. **Auth** - Azure ਨਾਲ ਪ੍ਰਮਾਣੀਕਰਨ ਕਰੋ
3. **Environment** - ਅਲੱਗ ਡਿਪਲੌਇਮੈਂਟ ਵਾਤਾਵਰਣ ਬਣਾਓ
4. **Preview** - 🆕 ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਦੀਆਂ ਤਬਦੀਲੀਆਂ ਦਾ ਪਹਿਲਾਂ ਪ੍ਰੀਵਿਊ ਹਮੇਸ਼ਾ ਕਰੋ (ਸੁਰੱਖਿਅਤ ਤਰੀਕਾ)
5. **Provision** - ਬਣਾਓ/Azure ਸਰੋਤ ਅੱਪਡੇਟ ਕਰੋ
6. **Deploy** - ਆਪਣਾ ਐਪਲੀਕੇਸ਼ਨ ਕੋਡ ਭੇਜੋ
7. **Monitor** - ਐਪਲੀਕੇਸ਼ਨ ਦੀ ਕਾਰਗੁਜ਼ਾਰੀ 'ਤੇ ਨਜ਼ਰ ਰੱਖੋ
8. **Iterate** - ਤਬਦੀਲੀਆਂ ਕਰੋ ਅਤੇ ਕੋਡ ਮੁੜ ਡਿਪਲੌਇ ਕਰੋ
9. **Cleanup** - ਕੰਮ ਮੁੱਕਣ 'ਤੇ ਸਰੋਤ ਹਟਾਓ

### 4. ਵਾਤਾਵਰਣ ਪ੍ਰਬੰਧਨ
```bash
# Create and manage environments
azd env new "<environment-name>"
azd env select "<environment-name>"
azd env list
```

### 5. ਐਕਸਟੈਂਸ਼ਨਾਂ ਅਤੇ AI ਕਮਾਂਡਾਂ

ਮੁੱਖ CLI ਤੋਂ ਅੱਗੇ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਜੋੜਨ ਲਈ azd ਇੱਕ ਐਕਸਟੈਂਸ਼ਨ ਸਿਸਟਮ ਵਰਤਦਾ ਹੈ। ਇਹ AI ਵਰਕਲੋਡਾਂ ਲਈ ਖ਼ਾਸ ਤੌਰ 'ਤੇ ਲਾਭਦਾਇਕ ਹੈ:

```bash
# List available extensions
azd extension list

# Install the GA Foundry bundle (requires azd >= 1.37.0)
azd ext install microsoft.foundry

# Initialize an AI agent project interactively
azd ai agent init

# Test a deployed agent (shows latency and time-to-first-byte)
azd ai agent invoke

# Start the MCP server for AI-assisted development (Alpha)
azd mcp start
```

**ਏਜੰਟ ਦਾ ਜੀਵਨ-ਚੱਕਰ, ਸ਼ੁਰੂ ਤੋਂ ਅੰਤ ਤੱਕ.** GA `microsoft.foundry` ਬੰਡਲ ਵਿੱਚ ਸ਼ਾਮਲ ਹਨ `azure.ai.agents` ਅਤੇ ਛੇ ਹੋਰ ਮੁੱਖ ਐਕਸਟੈਂਸ਼ਨਾਂ। ਇੰਸਟਾਲ ਕਰੋ `azure.ai.evaluations` ਮੁਲਾਂਕਣ ਲਈ ਵੱਖਰੇ ਤੌਰ 'ਤੇ। ਇਸ ਵਰਕਫਲੋ ਲਈ ਵਰਤੋ `azd >= 1.37.0` । ਪਹਿਲੇ ਦਿਨ ਹੀ ਤੁਹਾਨੂੰ ਇਹ ਸਭ ਲੋੜੀਂਦੇ ਨਹੀਂ:

| ਪੜਾਅ | ਕਮਾਂਡ | ਇਹ ਕੀ ਕਰਦੀ ਹੈ |
|-------|---------|--------------|
| **ਢਾਂਚਾ ਤਿਆਰ ਕਰੋ** | `azd ai agent init --template <path-to-azure.yaml>` | ਮੌਜੂਦਾ ਏਜੰਟ ਪ੍ਰੋਜੈਕਟ ਟੈਂਪਲੇਟ ਅਪਣਾਓ |
| **ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਚਲਾਓ** | `azd ai agent run`, ਫਿਰ `azd ai agent invoke --local "Test prompt"` ਦੂਜੇ ਟਰਮੀਨਲ ਵਿੱਚ | Agent Inspector ਵਿੱਚ ਸਥਾਨਕ ਸਰਗਰਮੀ ਵੇਖੋ; ਮਾਡਲ ਕਾਲਾਂ ਹਾਲੇ ਵੀ Azure ਵਰਤਦੀਆਂ ਹਨ |
| **ਡਿਪਲੌਇ ਕਰੋ** | `azd deploy` | ਕੋਡ-ਮੋਡ ਹੋਸਟ ਕੀਤੇ ਏਜੰਟਾਂ ਲਈ, ਰਿਮੋਟ Foundry ਬਿਲਡ ਵਾਸਤੇ ਸਰੋਤ ਕੋਡ ਅੱਪਲੋਡ ਕਰੋ |
| **ਜਾਂਚੋ** | `azd ai agent invoke` | ਏਜੰਟ ਨੂੰ ਕਾਲ ਕਰੋ ਅਤੇ ਜਵਾਬ ਦਾ ਸਮਾਂ ਵੇਖੋ |
| **ਮਾਪੋ** | `azd ai eval init`, `generate`, `run start` | ਵੱਖਰੀ ਐਕਸਟੈਂਸ਼ਨ ਨਾਲ ਮੁਲਾਂਕਣ ਕੌਂਫਿਗਰ ਕਰੋ, ਡਿਪਲੌਇ ਕਰੋ ਅਤੇ ਚਲਾਓ |
| **ਸੁਧਾਰੋ** | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | ਏਜੰਟ ਨੂੰ ਅਨੁਕੂਲ ਬਣਾਉਣ ਲਈ ਅਨੁਕੂਲ ਮੁਲਾਂਕਣ ਮੁੜ ਵਰਤੋ |
| **ਜਾਂਚੋ** | `azd ai agent endpoint show` | ਲਾਈਵ ਐਂਡਪੌਇੰਟ ਦੀ ਕੌਂਫਿਗਰੇਸ਼ਨ ਵੇਖੋ |
| **ਸਾਫ਼ ਕਰੋ** | `azd ai agent delete` | ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ ਅਤੇ ਉਸਦੇ ਸਾਰੇ ਵਰਜਨ ਮਿਟਾਓ |

> ਇਸ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ [GA ਹੋਸਟ ਕੀਤੇ-ਏਜੰਟ ਦੀ ਕਦਮ-ਦਰ-ਕਦਮ ਰਹਿਨੁਮਾਈ](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga), ਜਿਸ ਵਿੱਚ ਪੂਰਵ-ਲੋੜਾਂ, ਸਰੋਤ ਮੁਹੱਈਆ ਕਰਨਾ ਅਤੇ ਸੁਰੱਖਿਅਤ ਸਫ਼ਾਈ ਸ਼ਾਮਲ ਹੈ। ਐਕਸਟੈਂਸ਼ਨਾਂ ਬਾਰੇ ਹੋਰ ਜਾਣਕਾਰੀ [AZD AI CLI ਕਮਾਂਡਾਂ](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) ਹਵਾਲੇ ਵਿੱਚ ਦਿੱਤੀ ਗਈ ਹੈ।

## 📁 ਪ੍ਰੋਜੈਕਟ ਦੀ ਬਣਤਰ

ਇੱਕ ਆਮ azd ਪ੍ਰੋਜੈਕਟ ਦੀ ਬਣਤਰ:
```
my-app/
├── .azure/                  # Local environments and selected-environment config
│   ├── config.json
│   └── dev/.env
├── .devcontainer/          # Development container config
├── .github/workflows/      # GitHub Actions
├── .vscode/               # VS Code settings
├── infra/                 # Infrastructure code
│   ├── main.bicep        # Main infrastructure template
│   ├── main.parameters.json
│   └── modules/          # Reusable modules
├── src/                  # Application source code
│   ├── api/             # Backend services
│   └── web/             # Frontend application
├── azure.yaml           # azd project configuration
└── README.md
```

## 🔧 ਕੌਂਫਿਗਰੇਸ਼ਨ ਫ਼ਾਈਲਾਂ

### azure.yaml
ਮੁੱਖ ਪ੍ਰੋਜੈਕਟ ਕੌਂਫਿਗਰੇਸ਼ਨ ਫ਼ਾਈਲ:
```yaml
name: my-awesome-app
metadata:
  template: my-template@1.0.0

services:
  web:
    project: ./src/web
    language: js
    host: appservice
  api:
    project: ./src/api
    language: js
    host: appservice

hooks:
  preprovision:
    shell: pwsh
    run: echo "Preparing to provision..."
```

### .azure/config.json
ਪ੍ਰੋਜੈਕਟ-ਸਥਾਨਕ ਡਿਫ਼ਾਲਟ ਵਾਤਾਵਰਣ ਦੀ ਚੋਣ (ਸਿਰਫ਼ ਉਦਾਹਰਨ ਲਈ; azd ਇਸਦਾ ਪ੍ਰਬੰਧ ਕਰਦਾ ਹੈ):
```json
{
  "defaultEnvironment": "dev"
}
```

## 🎪 ਅਭਿਆਸਾਂ ਸਮੇਤ ਆਮ ਵਰਕਫਲੋ

> **💡 ਸਿੱਖਣ ਲਈ ਸੁਝਾਅ:** ਆਪਣੇ AZD ਹੁਨਰਾਂ ਨੂੰ ਪੜਾਅਵਾਰ ਵਧਾਉਣ ਲਈ ਇਹ ਅਭਿਆਸ ਦਿੱਤੇ ਕ੍ਰਮ ਵਿੱਚ ਕਰੋ।

### 🎯 ਅਭਿਆਸ 1: ਆਪਣਾ ਪਹਿਲਾ ਪ੍ਰੋਜੈਕਟ ਸ਼ੁਰੂ ਕਰੋ

**ਟੀਚਾ:** ਇੱਕ AZD ਪ੍ਰੋਜੈਕਟ ਬਣਾਓ ਅਤੇ ਇਸਦੀ ਬਣਤਰ ਵੇਖੋ

**ਕਦਮ:**
```bash
# Use a proven template
mkdir azd-basics-practice
cd azd-basics-practice
# Choose "dev" for the environment name when prompted
azd init --template todo-nodejs-mongo .

# Explore the generated files
ls -la  # View all files including hidden ones

# Key files created:
# - azure.yaml (main config)
# - infra/ (infrastructure code)
# - src/ (application code)
```

**✅ ਸਫ਼ਲਤਾ:** ਤੁਹਾਡੇ ਕੋਲ azure.yaml, infra/, ਅਤੇ src/ ਡਾਇਰੈਕਟਰੀਆਂ ਹਨ

---

### 🎯 ਅਭਿਆਸ 2: Azure 'ਤੇ ਡਿਪਲੌਇ ਕਰੋ

**ਟੀਚਾ:** ਸਿਰੇ ਤੋਂ ਅੰਤ ਤੱਕ ਡਿਪਲੌਇਮੈਂਟ ਪੂਰੀ ਕਰੋ

**ਕਦਮ:**
```bash
# 1. Authenticate
azd auth login

# 2. Select the dev environment created in Exercise 1
azd env select dev
azd env set AZURE_LOCATION eastus

# 3. Preview changes (RECOMMENDED)
azd provision --preview

# 4. Deploy everything
azd up

# 5. Verify deployment
azd show    # View your app URL
```

**ਅਨੁਮਾਨਿਤ ਸਮਾਂ:** 10-15 ਮਿੰਟ  
**✅ ਸਫ਼ਲਤਾ:** ਐਪਲੀਕੇਸ਼ਨ ਦਾ URL ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਖੁੱਲ੍ਹਦਾ ਹੈ

---

### 🎯 ਅਭਿਆਸ 3: ਕਈ ਵਾਤਾਵਰਣ

**ਟੀਚਾ:** dev ਅਤੇ staging 'ਤੇ ਡਿਪਲੌਇ ਕਰੋ

**ਕਦਮ:**
```bash
# Already have dev, create staging
azd env new staging
azd env set AZURE_LOCATION westus2
azd up

# Switch between them
azd env list
azd env select dev
```

**✅ ਸਫ਼ਲਤਾ:** Azure Portal ਵਿੱਚ ਦੋ ਵੱਖਰੇ ਸਰੋਤ ਗਰੁੱਪ

**ਸਫ਼ਾਈ:** ਅਭਿਆਸ 3 ਨਾਲ ਬਿਲ ਆਉਣ ਵਾਲੀ ਦੂਜੀ ਡਿਪਲੌਇਮੈਂਟ ਬਣਦੀ ਹੈ। ਕੰਮ ਮੁੱਕਣ 'ਤੇ ਦੋਵੇਂ ਮਿਟਾਓ:

```bash
azd down --environment dev
azd down --environment staging
```

---

### 🛡️ ਵਿਨਾਸ਼ਕਾਰੀ ਸਫ਼ਾਈ: `azd down --force --purge`

ਜਦੋਂ ਤੁਸੀਂ ਚੁਣੇ ਹੋਏ ਵਾਤਾਵਰਣ ਦੇ Azure ਸਰੋਤ ਜਾਣ-ਬੁੱਝ ਕੇ ਮਿਟਾਉਣਾ ਚਾਹੋ:

```bash
azd down --force --purge
```

**ਇਹ ਕੀ ਕਰਦਾ ਹੈ:**
- `--force`: ਪੁਸ਼ਟੀ ਲਈ ਕੋਈ ਪ੍ਰੌਂਪਟ ਨਹੀਂ
- `--purge`: ਸਮਰਥਿਤ ਸਾਫ਼ਟ-ਡੀਲੀਟ ਕੀਤੇ ਸਰੋਤ ਵੀ ਸਥਾਈ ਤੌਰ 'ਤੇ ਮਿਟਾਉਂਦਾ ਹੈ (ਉਦਾਹਰਨ ਲਈ Key Vaults); ਜਿੱਥੇ ਪੁਰਜ ਸੁਰੱਖਿਆ ਇਸਦੀ ਇਜਾਜ਼ਤ ਦੇਵੇ। ਇਹ ਸਥਾਨਕ `.azure/` ਡਾਇਰੈਕਟਰੀ ਨੂੰ ਨਹੀਂ ਮਿਟਾਉਂਦਾ।

**ਇਸਦੀ ਵਰਤੋਂ ਕਰੋ ਜਦੋਂ:** ਡਿਸਪੋਜ਼ੇਬਲ ਵਾਤਾਵਰਣ ਦਾ ਕੰਮ ਮੁੱਕ ਜਾਵੇ। ਪ੍ਰਮਾਣੀਕਰਨ, ਕੋਟੇ ਜਾਂ ਕੌਂਫਿਗਰੇਸ਼ਨ ਦੀ ਗ਼ਲਤੀ 'ਤੇ ਸਭ ਤੋਂ ਪਹਿਲਾਂ ਵਿਨਾਸ਼ਕਾਰੀ ਸਫ਼ਾਈ ਨਾ ਕਰੋ।

---

## 🎪 ਮੂਲ ਵਰਕਫਲੋ ਹਵਾਲਾ

### ਨਵਾਂ ਪ੍ਰੋਜੈਕਟ ਸ਼ੁਰੂ ਕਰਨਾ
```bash
# Method 1: Use existing template
azd init --template todo-nodejs-mongo .

# Method 2: Start from scratch
azd init

# Method 3: Use current directory
azd init .
```

### ਵਿਕਾਸ ਚੱਕਰ
```bash
# Set up development environment
azd auth login
azd env new dev
azd env select dev

# Deploy everything
azd up

# Make changes and redeploy
azd deploy

# Clean up when done
azd down --force --purge # Deletes this environment's discovered Azure resources; review before forcing deletion.
```

## ਨੂੰ ਸਮਝਣਾ `azd down --force --purge`
ਕਮਾਂਡ ਤੁਹਾਡੇ azd ਵਾਤਾਵਰਣ ਅਤੇ ਇਸ ਨਾਲ ਜੁੜੇ ਸਾਰੇ ਸਰੋਤਾਂ ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਹਟਾਉਣ ਦਾ ਇੱਕ ਸ਼ਕਤੀਸ਼ਾਲੀ ਤਰੀਕਾ ਹੈ। ਹਰ ਫ਼ਲੈਗ ਕੀ ਕਰਦਾ ਹੈ, ਇਸਦੀ ਵਿਆਖਿਆ ਇਹ ਹੈ: `azd down --force --purge` ਕਮਾਂਡ ਤੁਹਾਡੇ azd ਵਾਤਾਵਰਣ ਅਤੇ ਇਸ ਨਾਲ ਜੁੜੇ ਸਾਰੇ ਸਰੋਤਾਂ ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਹਟਾਉਣ ਦਾ ਇੱਕ ਸ਼ਕਤੀਸ਼ਾਲੀ ਤਰੀਕਾ ਹੈ। ਹਰ ਫ਼ਲੈਗ ਕੀ ਕਰਦਾ ਹੈ, ਇਸਦੀ ਵਿਆਖਿਆ ਇਹ ਹੈ:
```
--force
```
- ਪੁਸ਼ਟੀ ਵਾਲੇ ਪ੍ਰੌਂਪਟ ਛੱਡ ਦਿੰਦਾ ਹੈ।
- ਜਿੱਥੇ ਹੱਥੀਂ ਇਨਪੁੱਟ ਦੇਣਾ ਸੰਭਵ ਨਾ ਹੋਵੇ, ਉੱਥੇ ਸਵੈਚਾਲਨ ਜਾਂ ਸਕ੍ਰਿਪਟਿੰਗ ਲਈ ਲਾਭਦਾਇਕ ਹੈ।
- ਇਹ ਅਧਿਕਾਰਾਂ, ਪੁਰਜ ਸੁਰੱਖਿਆ ਜਾਂ ਮਿਟਾਉਣ ਦੀਆਂ ਅਸਫ਼ਲਤਾਵਾਂ ਨੂੰ ਬਾਈਪਾਸ ਨਹੀਂ ਕਰਦਾ।

```
--purge
```
ਸਮਰਥਿਤ ਸਾਫ਼ਟ-ਡੀਲੀਟ ਕੀਤੇ Azure ਸਰੋਤਾਂ ਨੂੰ ਬਿਨਾਂ ਹੋਰ ਪੁਸ਼ਟੀ ਦੇ ਸਥਾਈ ਤੌਰ 'ਤੇ ਮਿਟਾਉਂਦਾ ਹੈ। ਪੁਰਜ ਸੁਰੱਖਿਆ ਅਤੇ ਅਧਿਕਾਰ ਫਿਰ ਵੀ ਲਾਗੂ ਹੁੰਦੇ ਹਨ। ਇਹ **ਨਹੀਂ** ਸਥਾਨਕ ਵਾਤਾਵਰਣਾਂ ਜਾਂ `.azure/` ਫੋਲਡਰ ਨੂੰ ਹਟਾਉਂਦਾ।


### ਦੋਵੇਂ ਕਿਉਂ ਵਰਤਣੇ?
ਦੋਵੇਂ ਸਿਰਫ਼ ਉਦੋਂ ਵਰਤੋ ਜਦੋਂ ਤੁਸੀਂ ਚੁਣੇ ਹੋਏ ਵਾਤਾਵਰਣ ਦੇ Azure ਸਰੋਤ ਮਿਟਾਉਣਾ ਅਤੇ ਮੁੜ-ਪ੍ਰਾਪਤ ਕੀਤੇ ਜਾ ਸਕਣ ਵਾਲੇ ਸਰੋਤਾਂ ਨੂੰ ਪੁਰਜ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹੋਵੋ। ਇਹ ਵਿਨਾਸ਼ਕਾਰੀ ਸਫ਼ਾਈ ਹੈ, ਆਮ ਮੁਰੰਮਤ ਜਾਂ ਸਥਾਨਕ ਸਥਿਤੀ ਰੀਸੈੱਟ ਕਰਨ ਦਾ ਤਰੀਕਾ ਨਹੀਂ।

Azure ਪੋਰਟਲ ਵਿੱਚ ਸਰੋਤ ਹੱਥੀਂ ਮਿਟਾਉਣ ਤੋਂ ਬਾਅਦ ਜਾਂ ਟੈਂਪਲੇਟਾਂ, ਵਾਤਾਵਰਣਾਂ ਜਾਂ ਸਰੋਤ ਗਰੁੱਪਾਂ ਦੇ ਨਾਂਕਰਨ ਦੇ ਤਰੀਕਿਆਂ ਵਿਚਕਾਰ ਬਦਲਦੇ ਸਮੇਂ ਇਹ ਖ਼ਾਸ ਤੌਰ 'ਤੇ ਲਾਭਦਾਇਕ ਹੈ।


### ਕਈ ਵਾਤਾਵਰਣਾਂ ਦਾ ਪ੍ਰਬੰਧਨ
```bash
# Create staging environment
azd env new staging
azd env select staging
azd up

# Switch back to dev
azd env select dev

# Compare environments
azd env list
```

## 🔐 ਪ੍ਰਮਾਣੀਕਰਨ ਅਤੇ ਪ੍ਰਮਾਣ-ਪੱਤਰ

ਡਿਪਲੌਇਮੈਂਟ ਪ੍ਰਮਾਣੀਕਰਨ ਨੂੰ (`azd auth login`) ਐਪਲੀਕੇਸ਼ਨ SDK ਪ੍ਰਮਾਣੀਕਰਨ ਤੋਂ ਵੱਖਰਾ ਸਮਝੋ (`DefaultAzureCredential`). ਇਹ ਵੱਖ-ਵੱਖ ਹਨ। azd ਮੂਲ ਰੂਪ ਵਿੱਚ Azure CLI ਦੇ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਨਹੀਂ ਵਰਤਦਾ।

### Azure CLI ਪ੍ਰਮਾਣੀਕਰਨ (`az login`)

ਚਲਾਓ `azd auth login` azd ਲਈ। ਹੇਠਾਂ ਦਿੱਤੀਆਂ Azure CLI ਕਮਾਂਡਾਂ ਵਿਕਲਪਿਕ ਹਨ ਅਤੇ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਪ੍ਰਮਾਣੀਕਰਨ ਕਰਦੀਆਂ ਹਨ `az` ਕਮਾਂਡਾਂ ਲਈ:

```bash
# Interactive login (opens browser)
az login

# Login with specific tenant
az login --tenant "<tenant-id>"

# Login with service principal
az login --service-principal -u "<app-id>" -p "<password>" --tenant "<tenant-id>"

# Check current login status
az account show

# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id>"
```

### ਪ੍ਰਮਾਣੀਕਰਨ ਦਾ ਪ੍ਰਵਾਹ
1. **ਇੰਟਰਐਕਟਿਵ ਲੌਗਇਨ**: ਪ੍ਰਮਾਣੀਕਰਨ ਲਈ ਤੁਹਾਡਾ ਡਿਫ਼ਾਲਟ ਬ੍ਰਾਊਜ਼ਰ ਖੋਲ੍ਹਦਾ ਹੈ
2. **ਡਿਵਾਈਸ ਕੋਡ ਫਲੋ**: ਬ੍ਰਾਊਜ਼ਰ ਦੀ ਪਹੁੰਚ ਤੋਂ ਬਿਨਾਂ ਵਾਲੇ ਵਾਤਾਵਰਣਾਂ ਲਈ
3. **ਸਰਵਿਸ ਪ੍ਰਿੰਸੀਪਲ**: ਆਟੋਮੇਸ਼ਨ ਅਤੇ CI/CD ਸਥਿਤੀਆਂ ਲਈ
4. **ਮੈਨੇਜਡ ਆਈਡੈਂਟਿਟੀ**: Azure-ਹੋਸਟ ਕੀਤੀਆਂ ਐਪਲੀਕੇਸ਼ਨਾਂ ਲਈ

### DefaultAzureCredential ਚੇਨ

`DefaultAzureCredential` ਇੱਕ ਕ੍ਰੈਡੈਂਸ਼ਲ ਕਿਸਮ ਹੈ ਜੋ ਇੱਕ ਨਿਰਧਾਰਤ ਕ੍ਰਮ ਵਿੱਚ ਕਈ ਕ੍ਰੈਡੈਂਸ਼ਲ ਸਰੋਤਾਂ ਨੂੰ ਆਪਣੇ ਆਪ ਅਜ਼ਮਾਉਣ ਰਾਹੀਂ ਪ੍ਰਮਾਣੀਕਰਨ ਨੂੰ ਸਰਲ ਬਣਾਉਂਦੀ ਹੈ:

#### ਐਪਲੀਕੇਸ਼ਨ SDK ਕ੍ਰੈਡੈਂਸ਼ਲ ਚੇਨ

ਸਹੀ ਚੇਨ Azure Identity SDK ਦੀ ਭਾਸ਼ਾ, ਵਰਜਨ, ਇੰਸਟਾਲ ਕੀਤੇ ਪਲੱਗਇਨਾਂ ਅਤੇ ਵਿਕਲਪਾਂ 'ਤੇ ਨਿਰਭਰ ਕਰਦੀ ਹੈ। ਇਹ ਡਾਇਗ੍ਰਾਮ ਸੰਕਲਪਾਤਮਕ ਹੈ, azd ਪ੍ਰਮਾਣੀਕਰਨ ਦਾ ਨਿਸ਼ਚਿਤ ਕ੍ਰਮ ਨਹੀਂ; ਨਵੇਂ SDK ਵਿੱਚ Azure Developer CLI ਕ੍ਰੈਡੈਂਸ਼ਲ ਵੀ ਸ਼ਾਮਲ ਹੋ ਸਕਦੇ ਹਨ।
```mermaid
graph TD
    A[DefaultAzureCredential] --> B[Environment Variables]
    B --> C[Workload Identity]
    C --> D[Managed Identity]
    D --> E[Visual Studio]
    E --> F[Visual Studio Code]
    F --> G[Azure CLI]
    G --> H[Azure PowerShell]
    H --> I[Interactive Browser]
```

#### 1. ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ
```bash
# Set environment variables for service principal
export AZURE_CLIENT_ID="<app-id>"
export AZURE_CLIENT_SECRET="<password>"
export AZURE_TENANT_ID="<tenant-id>"
```

#### 2. ਵਰਕਲੋਡ ਆਈਡੈਂਟਿਟੀ (Kubernetes/GitHub Actions)
ਇਨ੍ਹਾਂ ਵਿੱਚ ਆਪਣੇ ਆਪ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ:
- Azure Kubernetes Service (AKS) ਵਰਕਲੋਡ ਆਈਡੈਂਟਿਟੀ ਨਾਲ
- OIDC ਫੈਡਰੇਸ਼ਨ ਵਾਲਾ GitHub Actions
- ਹੋਰ ਫੈਡਰੇਟਿਡ ਆਈਡੈਂਟਿਟੀ ਸਥਿਤੀਆਂ

#### 3. ਮੈਨੇਜਡ ਆਈਡੈਂਟਿਟੀ
ਇਨ੍ਹਾਂ ਵਰਗੇ Azure ਸਰੋਤਾਂ ਲਈ:
- ਵਰਚੁਅਲ ਮਸ਼ੀਨਾਂ
- App Service
- Azure Functions
- Container Instances

```bash
# Inspect a deployed Container App's configured identity (requires az login)
az containerapp show --name "<app-name>" --resource-group "<rg-name>" --query identity
```

#### 4. ਡਿਵੈਲਪਰ ਟੂਲਾਂ ਨਾਲ ਏਕੀਕਰਨ
- **Visual Studio**: ਸਾਈਨ-ਇਨ ਕੀਤੇ ਖਾਤੇ ਦੀ ਆਪਣੇ ਆਪ ਵਰਤੋਂ ਕਰਦਾ ਹੈ
- **VS Code**: ਸਹਾਇਤਾ SDK ਅਤੇ ਇਸਦੇ ਸਮਰਥਿਤ ਬ੍ਰੋਕਰ 'ਤੇ ਨਿਰਭਰ ਕਰਦੀ ਹੈ/ਪਲੱਗਇਨ ਸੈੱਟਅੱਪ
- **Azure CLI**: ਵਰਤਦਾ ਹੈ `az login` ਕ੍ਰੈਡੈਂਸ਼ਲ (ਸਥਾਨਕ ਵਿਕਾਸ ਲਈ ਸਭ ਤੋਂ ਆਮ)

### AZD ਪ੍ਰਮਾਣੀਕਰਨ ਸੈੱਟਅੱਪ

```bash
# Method 1: Direct azd authentication (recommended)
azd auth login

# Method 2: Direct azd authentication
azd auth login --use-device-code  # For headless environments

# Method 3: Check authentication status
azd auth login --check-status

# Method 4: Logout and re-authenticate
azd auth logout
azd auth login
```

### ਪ੍ਰਮਾਣੀਕਰਨ ਦੇ ਸਭ ਤੋਂ ਵਧੀਆ ਤਰੀਕੇ

#### ਸਥਾਨਕ ਵਿਕਾਸ ਲਈ
```bash
# 1. Log in to azd
azd auth login

# 2. Select the subscription for this initialized environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# 3. Check azd sign-in details (read the status message)
azd auth login --check-status
```

#### CI ਲਈ/CD ਪਾਈਪਲਾਈਨਾਂ
```yaml
# Partial GitHub Actions steps: assumes checkout, azd installation,
# required AZURE_* environment values, and pipeline secret configuration.
- name: Deploy with azd
  run: |
    azd auth login --client-id ${{ secrets.AZURE_CLIENT_ID }} \
                    --client-secret ${{ secrets.AZURE_CLIENT_SECRET }} \
                    --tenant-id ${{ secrets.AZURE_TENANT_ID }}
    azd up --no-prompt
```

#### ਉਤਪਾਦਨ ਵਾਤਾਵਰਣਾਂ ਲਈ
- ਵਰਤੋ **ਮੈਨੇਜਡ ਆਈਡੈਂਟਿਟੀ** ਜਦੋਂ Azure ਸਰੋਤਾਂ 'ਤੇ ਚੱਲ ਰਿਹਾ ਹੋਵੇ
- ਵਰਤੋ **ਸਰਵਿਸ ਪ੍ਰਿੰਸੀਪਲ** ਆਟੋਮੇਸ਼ਨ ਸਥਿਤੀਆਂ ਲਈ
- ਕੋਡ ਜਾਂ ਕੌਂਫਿਗਰੇਸ਼ਨ ਫ਼ਾਈਲਾਂ ਵਿੱਚ ਕ੍ਰੈਡੈਂਸ਼ਲ ਸਟੋਰ ਕਰਨ ਤੋਂ ਬਚੋ
- ਵਰਤੋ **Azure Key Vault** ਸੰਵੇਦਨਸ਼ੀਲ ਕੌਂਫਿਗਰੇਸ਼ਨ ਲਈ

### ਪ੍ਰਮਾਣੀਕਰਨ ਦੀਆਂ ਆਮ ਸਮੱਸਿਆਵਾਂ ਅਤੇ ਹੱਲ

#### ਸਮੱਸਿਆ: "ਕੋਈ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਨਹੀਂ ਮਿਲੀ"
```bash
# Solution: Set default subscription
az account list --output table
az account set --subscription "<subscription-id>"
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"
```

#### ਸਮੱਸਿਆ: "ਨਾਕਾਫ਼ੀ ਅਨੁਮਤੀਆਂ"
```bash
# Solution: Check and assign required roles
az role assignment list --assignee $(az account show --query user.name --output tsv)

# Common required roles:
# - Contributor (for resource management)
# - User Access Administrator (for role assignments)
```

#### ਸਮੱਸਿਆ: "ਟੋਕਨ ਦੀ ਮਿਆਦ ਪੁੱਗ ਗਈ"
```bash
# Solution: Re-authenticate
az logout
az login
azd auth logout
azd auth login
```

### ਵੱਖ-ਵੱਖ ਸਥਿਤੀਆਂ ਵਿੱਚ ਪ੍ਰਮਾਣੀਕਰਨ

#### ਸਥਾਨਕ ਵਿਕਾਸ
```bash
# Personal development account
az login
azd auth login
```

#### ਟੀਮ ਵੱਲੋਂ ਵਿਕਾਸ
```bash
# Use specific tenant for organization
az login --tenant contoso.onmicrosoft.com
azd auth login --tenant-id "<tenant-id>"
```

#### ਮਲਟੀ-ਟੈਨੈਂਟ ਸਥਿਤੀਆਂ
```bash
# Switch between tenants
az login --tenant tenant1.onmicrosoft.com
azd auth login --tenant-id "<tenant-1-id>"
# Select an environment configured with tenant 1's subscription
azd env select tenant1-dev
# Deploy to tenant 1
azd up

az login --tenant tenant2.onmicrosoft.com  
azd auth login --tenant-id "<tenant-2-id>"
azd env select tenant2-dev
# Deploy to tenant 2
azd up
```

### ਸੁਰੱਖਿਆ ਸੰਬੰਧੀ ਵਿਚਾਰ

1. **ਕ੍ਰੈਡੈਂਸ਼ਲ ਸਟੋਰੇਜ**: ਸੋਰਸ ਕੋਡ ਵਿੱਚ ਕਦੇ ਵੀ ਕ੍ਰੈਡੈਂਸ਼ਲ ਸਟੋਰ ਨਾ ਕਰੋ
2. **ਸਕੋਪ ਦੀ ਸੀਮਾ**: ਸਰਵਿਸ ਪ੍ਰਿੰਸੀਪਲਾਂ ਲਈ ਘੱਟੋ-ਘੱਟ ਵਿਸ਼ੇਸ਼ ਅਧਿਕਾਰ ਦਾ ਸਿਧਾਂਤ ਵਰਤੋ
3. **ਟੋਕਨ ਰੋਟੇਸ਼ਨ**: ਸਰਵਿਸ ਪ੍ਰਿੰਸੀਪਲ ਦੇ ਸੀਕ੍ਰੇਟ ਨਿਯਮਿਤ ਤੌਰ 'ਤੇ ਬਦਲੋ
4. **ਆਡਿਟ ਟ੍ਰੇਲ**: ਪ੍ਰਮਾਣੀਕਰਨ ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ ਗਤੀਵਿਧੀਆਂ ਦੀ ਨਿਗਰਾਨੀ ਕਰੋ
5. **ਨੈੱਟਵਰਕ ਸੁਰੱਖਿਆ**: ਜਿੱਥੇ ਸੰਭਵ ਹੋਵੇ, ਪ੍ਰਾਈਵੇਟ ਐਂਡਪੌਇੰਟ ਵਰਤੋ

### ਪ੍ਰਮਾਣੀਕਰਨ ਦੀ ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

```bash
# Debug authentication issues
azd auth login --check-status
az account show
az account get-access-token

# Common diagnostic commands
whoami                          # Current user context
az ad signed-in-user show      # Microsoft Entra ID user details
az group list                  # Test resource access
```

## ਕਮਾਂਡਾਂ ਦੀ ਖੋਜ

### ਖੋਜ
```bash
azd template list              # Browse templates
azd template list --help       # Template discovery options
azd init --help               # Initialization options
```

### ਪ੍ਰੋਜੈਕਟ ਪ੍ਰਬੰਧਨ
```bash
azd show                     # Project overview
azd env list                # Available environments and selected default
azd config show            # Configuration settings
```

### ਨਿਗਰਾਨੀ
```bash
azd monitor                  # Open Azure portal monitoring
azd monitor --logs           # View application logs
azd monitor --live           # View live metrics
azd pipeline config          # Set up CI/CD
```

## ਸਭ ਤੋਂ ਵਧੀਆ ਤਰੀਕੇ

### 1. ਅਰਥਪੂਰਨ ਨਾਮ ਵਰਤੋ
```bash
# Good
azd env new production-east
azd init --template todo-nodejs-mongo .

# Avoid
azd env new env1
azd init --template template1 .
```

### 2. ਟੈਂਪਲੇਟਾਂ ਦਾ ਲਾਭ ਲਵੋ
- ਮੌਜੂਦਾ ਟੈਂਪਲੇਟਾਂ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ
- ਆਪਣੀਆਂ ਲੋੜਾਂ ਮੁਤਾਬਕ ਸੋਧੋ
- ਆਪਣੀ ਸੰਸਥਾ ਲਈ ਮੁੜ ਵਰਤਣਯੋਗ ਟੈਂਪਲੇਟ ਬਣਾਓ

### 3. ਵਾਤਾਵਰਣਾਂ ਨੂੰ ਅਲੱਗ ਰੱਖੋ
- ਵਿਕਾਸ ਲਈ ਵੱਖਰਾ ਵਾਤਾਵਰਣ ਵਰਤੋ/ਸਟੇਜਿੰਗ/ਉਤਪਾਦਨ
- ਸਥਾਨਕ ਮਸ਼ੀਨ ਤੋਂ ਸਿੱਧਾ ਉਤਪਾਦਨ ਵਿੱਚ ਕਦੇ ਵੀ ਡਿਪਲੌਇ ਨਾ ਕਰੋ
- CI/ਉਤਪਾਦਨ ਡਿਪਲੌਇਮੈਂਟਾਂ ਲਈ CD ਪਾਈਪਲਾਈਨਾਂ ਵਰਤੋ

### 4. ਕੌਂਫਿਗਰੇਸ਼ਨ ਪ੍ਰਬੰਧਨ
- ਸੀਕ੍ਰੇਟਾਂ ਲਈ ਮੈਨੇਜਡ ਆਈਡੈਂਟਿਟੀ ਅਤੇ Key Vault ਵਰਤੋ; ਆਮ `azd env set` ਮੁੱਲ ਸਥਾਨਕ ਫ਼ਾਈਲ ਵਿੱਚ ਸਾਦੇ ਟੈਕਸਟ ਵਜੋਂ ਹੁੰਦੇ ਹਨ
- ਕੌਂਫਿਗਰੇਸ਼ਨ ਨੂੰ ਵਰਜਨ ਕੰਟਰੋਲ ਵਿੱਚ ਰੱਖੋ
- ਵਾਤਾਵਰਣ-ਵਿਸ਼ੇਸ਼ ਸੈਟਿੰਗਾਂ ਦਾ ਦਸਤਾਵੇਜ਼ ਬਣਾਓ

## ਸਿੱਖਣ ਦੀ ਤਰੱਕੀ

### ਸ਼ੁਰੂਆਤੀ (ਹਫ਼ਤਾ 1-2)
1. azd ਇੰਸਟਾਲ ਕਰੋ ਅਤੇ ਪ੍ਰਮਾਣੀਕਰਨ ਕਰੋ
2. ਇੱਕ ਸਧਾਰਨ ਟੈਂਪਲੇਟ ਡਿਪਲੌਇ ਕਰੋ
3. ਪ੍ਰੋਜੈਕਟ ਦੀ ਬਣਤਰ ਸਮਝੋ
4. ਮੁੱਢਲੀਆਂ ਕਮਾਂਡਾਂ ਸਿੱਖੋ (up, down, deploy)

### ਦਰਮਿਆਨਾ (ਹਫ਼ਤਾ 3-4)
1. ਟੈਂਪਲੇਟਾਂ ਨੂੰ ਸੋਧੋ
2. ਕਈ ਵਾਤਾਵਰਣਾਂ ਦਾ ਪ੍ਰਬੰਧਨ ਕਰੋ
3. ਇੰਫ੍ਰਾਸਟ੍ਰਕਚਰ ਕੋਡ ਸਮਝੋ
4. CI ਸੈੱਟ ਅੱਪ ਕਰੋ/CD ਪਾਈਪਲਾਈਨਾਂ

### ਉੱਨਤ (ਹਫ਼ਤਾ 5+)
1. ਕਸਟਮ ਟੈਂਪਲੇਟ ਬਣਾਓ
2. ਉੱਨਤ ਇੰਫ੍ਰਾਸਟ੍ਰਕਚਰ ਪੈਟਰਨ
3. ਕਈ ਖੇਤਰਾਂ ਵਿੱਚ ਡਿਪਲੌਇਮੈਂਟ
4. ਐਂਟਰਪ੍ਰਾਈਜ਼-ਪੱਧਰੀ ਕੌਂਫਿਗਰੇਸ਼ਨਾਂ

## ਅਗਲੇ ਕਦਮ

**📖 ਅਧਿਆਇ 1 ਦੀ ਸਿੱਖਿਆ ਜਾਰੀ ਰੱਖੋ:**
- [ਇੰਸਟਾਲੇਸ਼ਨ ਅਤੇ ਸੈੱਟਅੱਪ](installation.md) azd ਇੰਸਟਾਲ ਅਤੇ ਕੌਂਫਿਗਰ ਕਰੋ
- [ਤੁਹਾਡਾ ਪਹਿਲਾ ਪ੍ਰੋਜੈਕਟ](first-project.md) ਅਮਲੀ ਟਿਊਟੋਰਿਅਲ ਪੂਰਾ ਕਰੋ
- [ਕੌਂਫਿਗਰੇਸ਼ਨ ਗਾਈਡ](../chapter-03-configuration/configuration.md) ਉੱਨਤ ਕੌਂਫਿਗਰੇਸ਼ਨ ਵਿਕਲਪ

**🎯 ਅਗਲੇ ਅਧਿਆਇ ਲਈ ਤਿਆਰ?**
- [ਅਧਿਆਇ 2: AI-ਪਹਿਲਾਂ ਵਿਕਾਸ](../chapter-02-ai-development/microsoft-foundry-integration.md) AI ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣਾ ਸ਼ੁਰੂ ਕਰੋ

## ਵਾਧੂ ਸਰੋਤ

- [Azure Developer CLI ਬਾਰੇ ਜਾਣਕਾਰੀ](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [ਟੈਂਪਲੇਟ ਗੈਲਰੀ](https://azure.github.io/awesome-azd/)
- [ਕਮਿਊਨਿਟੀ ਦੇ ਨਮੂਨੇ](https://github.com/Azure-Samples)

---

## 🙋 ਅਕਸਰ ਪੁੱਛੇ ਜਾਂਦੇ ਸਵਾਲ

### ਆਮ ਸਵਾਲ

**ਸਵਾਲ: AZD ਅਤੇ Azure CLI ਵਿੱਚ ਕੀ ਫ਼ਰਕ ਹੈ?**

ਜਵਾਬ: Azure CLI (`az`) ਵੱਖ-ਵੱਖ Azure ਸਰੋਤਾਂ ਦਾ ਪ੍ਰਬੰਧਨ ਕਰਨ ਲਈ ਹੈ। AZD (`azd`) ਪੂਰੀਆਂ ਐਪਲੀਕੇਸ਼ਨਾਂ ਦਾ ਪ੍ਰਬੰਧਨ ਕਰਨ ਲਈ ਹੈ:

```bash
# Azure CLI - Low-level resource management
az webapp create --name myapp --resource-group rg
az sql server create --name myserver --resource-group rg
# ...many more commands needed

# AZD - Application-level management
azd up  # Deploys entire app with all resources
```

**ਇਸਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਸਮਝੋ:**
- `az` = ਵੱਖ-ਵੱਖ Lego ਇੱਟਾਂ ਨਾਲ ਕੰਮ ਕਰਨਾ
- `azd` = ਪੂਰੇ Lego ਸੈੱਟਾਂ ਨਾਲ ਕੰਮ ਕਰਨਾ

---

**ਸਵਾਲ: ਕੀ AZD ਵਰਤਣ ਲਈ ਮੈਨੂੰ Bicep ਜਾਂ Terraform ਆਉਣਾ ਲਾਜ਼ਮੀ ਹੈ?**

ਜਵਾਬ: ਨਹੀਂ! ਟੈਂਪਲੇਟਾਂ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ:
```bash
# Use existing template - no IaC knowledge needed
azd init --template todo-nodejs-mongo .
azd up
```

ਇੰਫ੍ਰਾਸਟ੍ਰਕਚਰ ਨੂੰ ਸੋਧਣ ਲਈ ਤੁਸੀਂ ਬਾਅਦ ਵਿੱਚ Bicep ਸਿੱਖ ਸਕਦੇ ਹੋ। ਟੈਂਪਲੇਟ ਸਿੱਖਣ ਲਈ ਕੰਮ ਕਰਦੀਆਂ ਉਦਾਹਰਨਾਂ ਦਿੰਦੇ ਹਨ।

---

**ਸਵਾਲ: AZD ਟੈਂਪਲੇਟ ਚਲਾਉਣ ਦਾ ਖ਼ਰਚਾ ਕਿੰਨਾ ਹੈ?**

ਜਵਾਬ: ਖ਼ਰਚਾ ਖੇਤਰ, SKU, ਅਪਟਾਈਮ, ਡਾਟਾਬੇਸ ਮੋਡ ਅਤੇ ਮਾਡਲ ਦੀ ਵਰਤੋਂ ਮੁਤਾਬਕ ਬਦਲਦਾ ਹੈ। ਵਿਕਾਸ ਵਾਤਾਵਰਣ ਨਿਸ਼ਕਿਰਿਆ ਹੋਣ 'ਤੇ ਵੀ ਮਹੀਨਾਵਾਰ ਕਾਫ਼ੀ ਖ਼ਰਚਾ ਕਰ ਸਕਦਾ ਹੈ; ਇਹ ਨਾ ਮੰਨੋ ਕਿ ਇੱਕੋ ਜਿਹੀ ਸਰਬਵਿਆਪੀ $50-150 ਦੀ ਰੇਂਜ ਹੈ:

```bash
# Preview resource changes (not prices)
azd provision --preview

# Always cleanup when not using
azd down --force --purge  # Removes all resources
```

**ਮਾਹਰ ਸੁਝਾਅ:** ਜਿੱਥੇ ਉਪਲਬਧ ਹੋਣ, ਮੁਫ਼ਤ ਟੀਅਰ ਵਰਤੋ:
- App Service: F1 (ਮੁਫ਼ਤ) ਟੀਅਰ
- Azure OpenAI: ਆਮ ਤੌਰ 'ਤੇ ਗਾਰੰਟੀਸ਼ੁਦਾ ਮਹੀਨਾਵਾਰ ਮੁਫ਼ਤ ਟੋਕਨ ਭੱਤਾ ਨਹੀਂ; ਮੌਜੂਦਾ ਮਾਡਲ ਅਤੇ ਪੇਸ਼ਕਸ਼ ਦੀ ਕੀਮਤ ਵੇਖੋ
- Cosmos DB: ਯੋਗ ਪ੍ਰੋਵਿਜ਼ਨਡ-ਥਰੂਪੁੱਟ ਖਾਤੇ ਮੁਫ਼ਤ ਟੀਅਰ ਚੁਣ ਸਕਦੇ ਹਨ; ਸਰਵਰਲੈੱਸ ਟੈਂਪਲੇਟ ਆਪਣੇ ਆਪ ਇਸ ਲਈ ਯੋਗ ਨਹੀਂ ਹੁੰਦੇ

---

**ਸਵਾਲ: ਕੀ ਮੈਂ ਮੌਜੂਦਾ Azure ਸਰੋਤਾਂ ਨਾਲ AZD ਵਰਤ ਸਕਦਾ ਹਾਂ?**

ਜਵਾਬ: ਹਾਂ, ਪਰ ਨਵੀਂ ਸ਼ੁਰੂਆਤ ਕਰਨੀ ਆਸਾਨ ਹੈ। AZD ਸਭ ਤੋਂ ਵਧੀਆ ਤਦ ਕੰਮ ਕਰਦਾ ਹੈ ਜਦੋਂ ਇਹ ਪੂਰੇ ਜੀਵਨ-ਚੱਕਰ ਦਾ ਪ੍ਰਬੰਧਨ ਕਰਦਾ ਹੈ। ਮੌਜੂਦਾ ਸਰੋਤਾਂ ਲਈ:

```bash
# Option 1: Import existing resources (advanced)
azd init
# Then modify infra/ to reference existing resources

# Option 2: Start fresh (recommended)
azd init --template "<verified-template-name>" .
azd up  # Creates new environment
```

---

**ਸਵਾਲ: ਮੈਂ ਆਪਣਾ ਪ੍ਰੋਜੈਕਟ ਟੀਮ ਦੇ ਸਾਥੀਆਂ ਨਾਲ ਕਿਵੇਂ ਸਾਂਝਾ ਕਰਾਂ?**

ਜਵਾਬ: AZD ਪ੍ਰੋਜੈਕਟ ਨੂੰ Git ਵਿੱਚ ਕਮਿਟ ਕਰੋ (ਪਰ .azure ਫੋਲਡਰ ਨੂੰ ਨਹੀਂ):

```bash
# Already in .gitignore by default
.azure/        # Contains secrets and environment data
*.env          # Environment variables

# Team members then:
git clone "<your-repo>"
# Change into the cloned repository before running the remaining commands.
azd auth login
azd env new "<their-name>-dev"
azd up
```

ਹਰ ਕਿਸੇ ਨੂੰ ਇੱਕੋ ਟੈਂਪਲੇਟਾਂ ਤੋਂ ਇਕੋ ਜਿਹਾ ਇੰਫ੍ਰਾਸਟ੍ਰਕਚਰ ਮਿਲਦਾ ਹੈ।

---

### ਸਮੱਸਿਆ-ਨਿਵਾਰਣ ਸੰਬੰਧੀ ਸਵਾਲ

**ਸਵਾਲ: "azd up" ਅੱਧ ਵਿਚਾਲੇ ਅਸਫਲ ਹੋ ਗਿਆ। ਮੈਂ ਕੀ ਕਰਾਂ?**

ਜਵਾਬ: ਗਲਤੀ ਵੇਖੋ, ਇਸਨੂੰ ਠੀਕ ਕਰੋ, ਫਿਰ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰੋ:

```bash
# Capture detailed diagnostics (redact sensitive values before sharing)
azd up --debug

# Common fixes:

# 1. If quota exceeded:
azd env set AZURE_LOCATION "westus2"  # Try different region

# 2. If resource name conflict:
azd down --force --purge  # Clean slate
azd up  # Retry

# 3. If auth expired:
az login
azd auth login
azd up
```

**ਸਭ ਤੋਂ ਆਮ ਸਮੱਸਿਆ:** ਗਲਤ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਚੁਣੀ ਗਈ
```bash
az account list --output table
az account set --subscription "<correct-subscription>"
azd env set AZURE_SUBSCRIPTION_ID "<correct-subscription-id>"
```

---

**ਸਵਾਲ: ਮੁੜ ਪ੍ਰੋਵਿਜ਼ਨ ਕੀਤੇ ਬਿਨਾਂ ਸਿਰਫ਼ ਕੋਡ ਵਿੱਚ ਤਬਦੀਲੀਆਂ ਕਿਵੇਂ ਡਿਪਲੌਇ ਕਰਾਂ?**

ਜਵਾਬ: ਵਰਤੋ `azd deploy` ਦੀ ਥਾਂ `azd up`:

```bash
azd up          # First time: provision + deploy (slow)

# Make code changes...

azd deploy      # Subsequent times: deploy only (fast)
```

ਗਤੀ ਦੀ ਤੁਲਨਾ:
- `azd up`: 10-15 ਮਿੰਟ (ਇੰਫ੍ਰਾਸਟ੍ਰਕਚਰ ਪ੍ਰੋਵਿਜ਼ਨ ਕਰਦਾ ਹੈ)
- `azd deploy`: 2-5 ਮਿੰਟ (ਸਿਰਫ਼ ਕੋਡ)

---

**ਸਵਾਲ: ਕੀ ਮੈਂ ਇੰਫ੍ਰਾਸਟ੍ਰਕਚਰ ਟੈਂਪਲੇਟਾਂ ਨੂੰ ਆਪਣੀ ਲੋੜ ਮੁਤਾਬਕ ਬਦਲ ਸਕਦਾ ਹਾਂ?**

ਜਵਾਬ: ਹਾਂ! Bicep ਫ਼ਾਈਲਾਂ ਨੂੰ ਇਸ ਵਿੱਚ ਸੋਧੋ `infra/`:

```bash
# After azd init
cd infra/
code main.bicep  # Edit in VS Code

# Preview changes
azd provision --preview

# Apply changes
azd provision
```

**ਸੁਝਾਅ:** ਛੋਟੇ ਬਦਲਾਅ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ—ਪਹਿਲਾਂ SKU ਬਦਲੋ:
```bicep
// infra/main.bicep
sku: {
  name: 'B1'  // Change to 'P1V2' for production
}
```

---

**ਸਵਾਲ: AZD ਵੱਲੋਂ ਬਣਾਈ ਹਰ ਚੀਜ਼ ਨੂੰ ਕਿਵੇਂ ਮਿਟਾਵਾਂ?**

ਜਵਾਬ: ਇੱਕ ਕਮਾਂਡ ਸਾਰੇ ਸਰੋਤ ਹਟਾ ਦਿੰਦੀ ਹੈ:

```bash
azd down --force --purge

# This deletes:
# - Azure resources/resource groups discovered for the selected environment
# - Supported soft-deleted resources, if purge protection allows
# Local .azure files remain; shared/external resources may remain too.
```

**ਇਹ ਕਮਾਂਡ ਹਮੇਸ਼ਾ ਚਲਾਓ ਜਦੋਂ:**
- ਟੈਂਪਲੇਟ ਦੀ ਜਾਂਚ ਪੂਰੀ ਹੋ ਜਾਵੇ
- ਕਿਸੇ ਹੋਰ ਪ੍ਰੋਜੈਕਟ 'ਤੇ ਜਾ ਰਹੇ ਹੋਵੋ
- ਨਵੀਂ ਸ਼ੁਰੂਆਤ ਕਰਨੀ ਹੋਵੇ

**ਖ਼ਰਚੇ ਦੀ ਜਾਂਚ:** Azure ਵਿੱਚ ਮਿਟਾਉਣ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ ਬਚੇ ਹੋਏ/ਸਾਂਝੇ ਸਰੋਤਾਂ ਦੀ ਜਾਂਚ ਕਰੋ। ਪਹਿਲਾਂ ਹੋਏ ਖ਼ਰਚੇ ਲਾਗੂ ਰਹਿਣਗੇ।

---

**ਸਵਾਲ: ਜੇ ਮੈਂ ਗਲਤੀ ਨਾਲ Azure Portal ਵਿੱਚ ਸਰੋਤ ਮਿਟਾ ਦਿੱਤੇ ਤਾਂ ਕੀ ਹੋਵੇਗਾ?**

ਜਵਾਬ: AZD ਦੀ ਸਥਿਤੀ ਦਾ ਤਾਲਮੇਲ ਟੁੱਟ ਸਕਦਾ ਹੈ। ਸਭ ਕੁਝ ਸਾਫ਼ ਕਰਨ ਦਾ ਤਰੀਕਾ:

```bash
# 1. Delete remaining resources only if that is your intent
azd down --force --purge

# 2. Start fresh
azd up

# Alternative: Let AZD detect and fix
azd provision  # Will create missing resources
```

---

### ਉੱਨਤ ਸਵਾਲ

**ਸਵਾਲ: ਕੀ ਮੈਂ CI/CD ਪਾਈਪਲਾਈਨਾਂ ਵਿੱਚ AZD ਵਰਤ ਸਕਦਾ ਹਾਂ?**

ਜਵਾਬ: ਹਾਂ! GitHub Actions ਦੀ ਉਦਾਹਰਨ:

```yaml
# .github/workflows/deploy.yml
name: Deploy with AZD

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Install azd
        run: curl -fsSL https://aka.ms/install-azd.sh | bash
      
      - name: Azure Login
        run: |
          azd auth login \
            --client-id ${{ secrets.AZURE_CLIENT_ID }} \
            --client-secret ${{ secrets.AZURE_CLIENT_SECRET }} \
            --tenant-id ${{ secrets.AZURE_TENANT_ID }}
      
      - name: Deploy
        env:
          AZURE_ENV_NAME: dev
          AZURE_LOCATION: ${{ vars.AZURE_LOCATION }}
          AZURE_SUBSCRIPTION_ID: ${{ vars.AZURE_SUBSCRIPTION_ID }}
        run: azd up --no-prompt
```

---

**ਸਵਾਲ: ਮੈਂ ਸੀਕ੍ਰੇਟਾਂ ਅਤੇ ਸੰਵੇਦਨਸ਼ੀਲ ਡਾਟੇ ਨੂੰ ਕਿਵੇਂ ਸੰਭਾਲਾਂ?**

ਜਵਾਬ: Key Vault ਨੂੰ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਵਰਤੋ। `azd env set` ਆਮ ਮੁੱਲ ਸਥਾਨਕ ਵਾਤਾਵਰਣ ਫ਼ਾਈਲ ਵਿੱਚ ਲਿਖਦਾ ਹੈ; ਇਹ ਆਪਣੇ ਆਪ ਵਾਲਟ ਨਹੀਂ ਬਣਾਉਂਦਾ, ਭੂਮਿਕਾਵਾਂ ਨਿਰਧਾਰਤ ਨਹੀਂ ਕਰਦਾ ਅਤੇ ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਸੀਕ੍ਰੇਟ ਸ਼ਾਮਲ ਨਹੀਂ ਕਰਦਾ।

```bash
# Interactive: create/select a Key Vault secret and save its reference
azd env set-secret DATABASE_PASSWORD
```

ਤੁਹਾਨੂੰ ਵਾਲਟ ਦੀਆਂ ਢੁੱਕਵੀਆਂ ਅਨੁਮਤੀਆਂ ਦੀ ਲੋੜ ਹੈ। ਤੁਹਾਡੇ ਇੰਫ੍ਰਾਸਟ੍ਰਕਚਰ/ਐਪਲੀਕੇਸ਼ਨ ਨੂੰ ਹਾਲੇ ਵੀ ਸੀਕ੍ਰੇਟ ਨੂੰ ਵਰਤੋਂਕਾਰ ਨਾਲ ਜੋੜਨਾ ਅਤੇ ਰਨਟਾਈਮ ਆਈਡੈਂਟਿਟੀ ਨੂੰ ਪਹੁੰਚ ਦੇਣੀ ਪਵੇਗੀ। ਹੱਲ ਕੀਤੇ ਸੀਕ੍ਰੇਟ ਮੁੱਲ ਲੌਗਾਂ ਵਿੱਚ ਨਾ ਛਾਪੋ।

**ਕਦੇ ਵੀ ਕਮਿਟ ਨਾ ਕਰੋ:**
- `.azure/` ਫੋਲਡਰ (ਵਾਤਾਵਰਣ ਡਾਟਾ ਰੱਖਦਾ ਹੈ)
- `.env` ਫ਼ਾਈਲਾਂ (ਸਥਾਨਕ ਸੀਕ੍ਰੇਟ)
- ਕਨੈਕਸ਼ਨ ਸਟ੍ਰਿੰਗਾਂ

---

**ਸਵਾਲ: ਕੀ ਮੈਂ ਕਈ ਖੇਤਰਾਂ ਵਿੱਚ ਡਿਪਲੌਇ ਕਰ ਸਕਦਾ ਹਾਂ?**

ਜਵਾਬ: ਹਾਂ, ਹਰ ਖੇਤਰ ਲਈ ਵਾਤਾਵਰਣ ਬਣਾਓ:

```bash
# East US environment
azd env new prod-eastus
azd env set AZURE_LOCATION eastus
azd up

# West Europe environment
azd env new prod-westeurope
azd env set AZURE_LOCATION westeurope
azd up

# Each environment is independent
azd env list
```

ਅਸਲ ਮਲਟੀ-ਰੀਜਨ ਐਪਾਂ ਲਈ, ਇੱਕੋ ਸਮੇਂ ਕਈ ਖੇਤਰਾਂ ਵਿੱਚ ਡਿਪਲੌਇ ਕਰਨ ਵਾਸਤੇ Bicep ਟੈਂਪਲੇਟਾਂ ਨੂੰ ਸੋਧੋ।

---

**ਸਵਾਲ: ਜੇ ਮੈਂ ਫਸ ਜਾਵਾਂ ਤਾਂ ਮਦਦ ਕਿੱਥੋਂ ਲੈ ਸਕਦਾ ਹਾਂ?**

1. **AZD ਦਸਤਾਵੇਜ਼:** https://learn.microsoft.com/azure/developer/azure-developer-cli/
2. **GitHub Issues:** https://github.com/Azure/azure-dev/issues
3. **Discord:** [Azure Discord](https://discord.gg/microsoft-azure) - #azure-developer-cli ਚੈਨਲ
4. **Stack Overflow:** ਟੈਗ ਕਰੋ `azure-developer-cli`
5. **ਇਹ ਕੋਰਸ:** [ਸਮੱਸਿਆ-ਨਿਵਾਰਣ ਗਾਈਡ](../chapter-07-troubleshooting/common-issues.md)

**ਮਾਹਰ ਸੁਝਾਅ:** ਸਵਾਲ ਪੁੱਛਣ ਤੋਂ ਪਹਿਲਾਂ ਇਹ ਚਲਾਓ:
```bash
azd show       # Shows current state
azd version    # Shows your version
```
ਜਲਦੀ ਮਦਦ ਲਈ ਆਪਣੇ ਸਵਾਲ ਵਿੱਚ ਇਹ ਜਾਣਕਾਰੀ ਸ਼ਾਮਲ ਕਰੋ।

---

## 🎓 ਅੱਗੇ ਕੀ ਹੈ?

ਹੁਣ ਤੁਸੀਂ AZD ਦੀਆਂ ਬੁਨਿਆਦੀ ਗੱਲਾਂ ਸਮਝਦੇ ਹੋ। ਆਪਣਾ ਰਾਹ ਚੁਣੋ:

### 🎯 ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ:
1. **ਅਗਲਾ:** [ਇੰਸਟਾਲੇਸ਼ਨ ਅਤੇ ਸੈੱਟਅੱਪ](installation.md) ਆਪਣੀ ਮਸ਼ੀਨ 'ਤੇ AZD ਇੰਸਟਾਲ ਕਰੋ
2. **ਫਿਰ:** [ਤੁਹਾਡਾ ਪਹਿਲਾ ਪ੍ਰੋਜੈਕਟ](first-project.md) ਆਪਣੀ ਪਹਿਲੀ ਐਪ ਡਿਪਲੌਇ ਕਰੋ
3. **ਅਭਿਆਸ:** ਇਸ ਪਾਠ ਦੇ ਸਾਰੇ 3 ਅਭਿਆਸ ਪੂਰੇ ਕਰੋ

### 🚀 AI ਡਿਵੈਲਪਰਾਂ ਲਈ:
1. **ਸਿੱਧੇ ਜਾਓ:** [ਅਧਿਆਇ 2: AI-ਪਹਿਲਾਂ ਵਿਕਾਸ](../chapter-02-ai-development/microsoft-foundry-integration.md)
2. **ਡਿਪਲੌਇ ਕਰੋ:** ਖਾਲੀ ਪ੍ਰੋਜੈਕਟ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਇਸ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ `azd init --template get-started-with-ai-chat .`
3. **ਸਿੱਖੋ:** ਡਿਪਲੌਇ ਕਰਦੇ ਹੋਏ ਬਣਾਓ

### 🏗️ ਤਜਰਬੇਕਾਰ ਡਿਵੈਲਪਰਾਂ ਲਈ:
1. **ਵੇਖੋ:** [ਕੌਂਫਿਗਰੇਸ਼ਨ ਗਾਈਡ](../chapter-03-configuration/configuration.md) ਉੱਨਤ ਸੈਟਿੰਗਾਂ
2. **ਪੜਚੋਲ ਕਰੋ:** [ਕੋਡ ਵਜੋਂ ਇੰਫ੍ਰਾਸਟ੍ਰਕਚਰ](../chapter-04-infrastructure/provisioning.md) Bicep ਬਾਰੇ ਡੂੰਘਾਈ ਨਾਲ ਜਾਣੋ
3. **ਬਣਾਓ:** ਆਪਣੇ ਸਟੈਕ ਲਈ ਕਸਟਮ ਟੈਂਪਲੇਟ ਬਣਾਓ

---

**ਅਧਿਆਇ ਨੈਵੀਗੇਸ਼ਨ:**
- **📚 ਕੋਰਸ ਦਾ ਮੁੱਖ ਪੰਨਾ**: [ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ AZD](../../README.md)
- **📖 ਮੌਜੂਦਾ ਅਧਿਆਇ**: ਅਧਿਆਇ 1 - ਬੁਨਿਆਦ ਅਤੇ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ  
- **⬅️ ਪਿਛਲਾ**: [ਕੋਰਸ ਦੀ ਝਲਕ](../../README.md#-chapter-1-foundation--quick-start)
- **➡️ ਅਗਲਾ**: [ਇੰਸਟਾਲੇਸ਼ਨ ਅਤੇ ਸੈੱਟਅੱਪ](installation.md)
- **🚀 ਅਗਲਾ ਅਧਿਆਇ**: [ਅਧਿਆਇ 2: AI-ਪਹਿਲਾਂ ਵਿਕਾਸ](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->