# परिनियोजन मार्गदर्शिका - AZD परिनियोजनमा निपुणता

**अध्याय नेभिगेसन:**
- **📚 पाठ्यक्रमको मुख्य पृष्ठ**: [सुरुआतीहरूका लागि AZD](../../README.md)
- **📖 हालको अध्याय**: अध्याय ४ - कोडका रूपमा पूर्वाधार र परिनियोजन
- **⬅️ अघिल्लो अध्याय**: [अध्याय ३: कन्फिगरेसन](../chapter-03-configuration/configuration.md)
- **➡️ अर्को**: [स्रोतहरू प्रावधान गर्ने](provisioning.md)
- **🧩 यस अध्यायमा पनि**: [आफ्नै टेम्प्लेट तयार गर्ने](custom-templates.md)
- **🚀 अर्को अध्याय**: [अध्याय ५: बहु-एजेन्ट AI समाधानहरू](../../examples/retail-scenario.md)

## परिचय

> यस मितिमा समीक्षा गरिएको `azd 1.37.2` (नोभेम्बर २०२६). आदेशहरू Bash प्रयोग गर्छन्; JSON उदाहरणहरूमा `jq`. स्पष्ट रूपमा सुरु गरिएको todo अभ्यासबाहेक, उन्नत उदाहरणहरू **एकीकरणका अंशहरू**: आफ्नो स्रोत, पूर्वाधार, परीक्षण र स्क्रिप्टहरू आफैँ उपलब्ध गराउनुहोस्। यस समीक्षामा कुनै Azure परिनियोजन गरिएको थिएन।

यस विस्तृत मार्गदर्शिकाले Azure Developer CLI प्रयोग गरेर एप्लिकेसनहरू परिनियोजन गर्न जान्नुपर्ने सबै कुरा समेट्छ—एकल आदेशबाट हुने आधारभूत परिनियोजनदेखि आफूले बनाएका हुकहरू, धेरै वातावरणहरू र CI/CD एकीकरणसहितका उन्नत उत्पादन परिदृश्यहरूसम्म। व्यावहारिक उदाहरण र उत्तम अभ्यासहरूका साथ परिनियोजनको सम्पूर्ण जीवनचक्रमा निपुण हुनुहोस्।

## सिकाइका लक्ष्यहरू

यो मार्गदर्शिका पूरा गरेपछि तपाईंले:
- Azure Developer CLI का सबै परिनियोजन आदेश र कार्यप्रवाहमा निपुणता हासिल गर्नुहुनेछ
- प्रावधानदेखि अनुगमनसम्मको सम्पूर्ण परिनियोजन जीवनचक्र बुझ्नुहुनेछ
- परिनियोजनअघि र पछि हुने स्वचालनका लागि आफूले बनाएका परिनियोजन हुकहरू कार्यान्वयन गर्नुहुनेछ
- वातावरणअनुसारका प्यारामिटरहरूसहित धेरै वातावरणहरू कन्फिगर गर्नुहुनेछ
- ब्लु-ग्रीन र क्यानरी परिनियोजनलगायत उन्नत परिनियोजन रणनीतिहरू सेटअप गर्नुहुनेछ
- azd परिनियोजनहरूलाई CI/CD पाइपलाइन र DevOps कार्यप्रवाहहरूसँग एकीकृत गर्नुहुनेछ

## सिकाइका उपलब्धिहरू

पूरा गरेपछि तपाईंले:
- सबै azd परिनियोजन कार्यप्रवाहहरू स्वतन्त्र रूपमा चलाउन र समस्या समाधान गर्न सक्नुहुनेछ
- हुकहरू प्रयोग गरेर आफूले बनाएको परिनियोजन स्वचालन डिजाइन र कार्यान्वयन गर्न सक्नुहुनेछ
- उचित सुरक्षा र अनुगमनसहित उत्पादनका लागि तयार परिनियोजनहरू कन्फिगर गर्न सक्नुहुनेछ
- जटिल बहु-वातावरणीय परिनियोजन परिदृश्यहरू व्यवस्थापन गर्न सक्नुहुनेछ
- परिनियोजनको कार्यसम्पादन सुधार्न र रोलब्याक रणनीतिहरू कार्यान्वयन गर्न सक्नुहुनेछ
- azd परिनियोजनहरूलाई उद्यमस्तरीय DevOps अभ्यासहरूमा एकीकृत गर्न सक्नुहुनेछ

## परिनियोजनको समग्र विवरण

Azure Developer CLI ले परिनियोजनका लागि धेरै आदेशहरू उपलब्ध गराउँछ:
- `azd up` - पूर्ण कार्यप्रवाह (प्रावधान + परिनियोजन)
- `azd provision` - सिर्जना गर्ने/Azure स्रोतहरू मात्र अद्यावधिक गर्ने
- `azd deploy` - एप्लिकेसन कोड मात्र परिनियोजन गर्ने
- `azd package` - एप्लिकेसनहरू निर्माण र प्याकेज गर्ने

## आधारभूत परिनियोजन कार्यप्रवाहहरू

### पूर्ण परिनियोजन (azd up)
नयाँ परियोजनाहरूका लागि सबैभन्दा सामान्य कार्यप्रवाह:
```bash
# Deploy everything from scratch
azd up

# Deploy with specific environment
azd up --environment production

# Configure a location for the selected environment before first provisioning
azd env set AZURE_LOCATION westus2
# SKU changes must be wired into your template's parameter file/Bicep.
azd up
```

### पूर्वाधार-मात्र परिनियोजन
Azure स्रोतहरू मात्र अद्यावधिक गर्नुपर्ने अवस्थामा:
```bash
# Provision/update infrastructure
azd provision

# Provision with dry-run to preview changes
azd provision --preview

# Provisioning applies infrastructure, not an azure.yaml service selection.
# In a configured layered project, use: azd provision <layer-name>
```

### कोड-मात्र परिनियोजन
एप्लिकेसनलाई छिटो अद्यावधिक गर्न:
```bash
# Deploy all services
azd deploy

# Expected output:
# Deploying services (azd deploy)
# - web: Deploying... Done
# - api: Deploying... Done
# SUCCESS: Your deployment completed in 2 minutes 15 seconds

# Deploy specific service
azd deploy web
azd deploy api

# Docker build arguments belong in azure.yaml: services.api.docker.buildArgs
# They are not an azd deploy --build-arg flag.

# Verify deployment
azd show --output json | jq '.services'
```

### ✅ परिनियोजन प्रमाणीकरण

कुनै पनि परिनियोजनपछि सफलता पुष्टि गर्नुहोस्:

```bash
# Inspect configured service targets and ingress URLs (not a health check)
azd show

# Test health endpoints
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')

curl -f "$WEB_URL" || { echo "❌ Web request failed"; exit 1; }
# For the todo-nodejs-mongo template, /lists exists; /health does not.
curl -f "$API_URL/lists" || { echo "❌ API request failed"; exit 1; }

# Monitor for errors (opens in browser by default)
azd monitor --logs
```

**सफलताका मापदण्डहरू:**
- ✅ `azd show` अपेक्षित सेवा लक्ष्यहरूका/URL
- ✅ वास्तविक एप्लिकेसन रुटमा गरिएका अनुरोधहरूले अपेक्षित स्थिति र जवाफ दिन्छन्
- ✅ पछिल्ला ५ मिनेटमा कुनै त्रुटि लग छैन
- ✅ एप्लिकेसनले परीक्षण अनुरोधहरूको जवाफ दिन्छ

## 🏗️ परिनियोजन प्रक्रिया बुझ्दै

### हुकहरूबारे नयाँ हुनुहुन्छ? यहाँबाट सुरु गर्नुहोस्

एउटा **हुक** भनेको azd ले परिनियोजन प्रक्रियाको कुनै निश्चित समयमा स्वचालित रूपमा चलाउने आदेश हो—प्रावधान गर्नुअघि वा पछि, र तपाईंको कोड परिनियोजन गर्नुअघि वा पछि। यसले परिनियोजनसँग सधैँ जोडिने साना कामहरू स्वचालित गर्न मद्दत गर्छ: डेटाबेसमा प्रारम्भिक डेटा भर्ने, माइग्रेसन चलाउने, एसेट निर्माण गर्ने वा चलिरहेको एपको स्मोक परीक्षण गर्ने।

| हुक | चल्ने समय… | सामान्य प्रयोग |
|------|-------|------------|
| `preprovision` | स्रोतहरू सिर्जना गर्नुअघि | पूर्वसर्तहरू जाँच्ने, रजिस्ट्रीमा साइन इन गर्ने |
| `postprovision` | स्रोतहरू उपलब्ध भएपछि | स्रोतहरू कन्फिगर गर्ने, डेटाबेस सेटअप गर्ने |
| `predeploy` | कोड परिनियोजन गर्नुअघि | फ्रन्ट-एन्ड एसेट निर्माण गर्ने, युनिट परीक्षण चलाउने |
| `postdeploy` | कोड सञ्चालनमा आएपछि | DB माइग्रेसन चलाउने, एन्डपोइन्टको स्मोक परीक्षण गर्ने |

हुकहरू तपाईंको `azure.yaml`मा राखिन्छन्। यहाँ सबैभन्दा सानो सम्भव उदाहरण छ—यसले परिनियोजनपछि सन्देश मात्र प्रिन्ट गर्छ:

```yaml
# azure.yaml
hooks:
  postdeploy:
    shell: sh
    run: echo "Deployment finished! 🎉"
```

यति नै हो—अबदेखि तपाईंले `azd up`चलाउँदा सन्देश स्वतः प्रिन्ट हुनेछ। पूर्ण परिनियोजन नगरी पनि हुक चलाउन सक्नुहुन्छ, जुन परीक्षणका लागि निकै उपयोगी हुन्छ:

```bash
azd hooks run postdeploy
```

तलका चरणहरूले वास्तविक संसारका हुकहरू देखाउँछन् (माइग्रेसन, परीक्षण, प्रमाणीकरण) प्रत्येक चरणका लागि।

### चरण १: प्रि-प्रोभिजन हुकहरू
```yaml
# azure.yaml
hooks:
  preprovision:
    shell: sh
    run: |
      echo "Validating configuration..."
      ./scripts/validate-prereqs.sh
      
      echo "Setting up secrets..."
      ./scripts/setup-secrets.sh
```

### चरण २: पूर्वाधार प्रावधान
- पूर्वाधारका टेम्प्लेटहरू पढ्छ (Bicep/Terraform)
- Azure स्रोतहरू सिर्जना वा अद्यावधिक गर्छ
- नेटवर्किङ र सुरक्षा कन्फिगर गर्छ
- अनुगमन र लगिङ सेटअप गर्छ

### चरण ३: पोस्ट-प्रोभिजन हुकहरू
```yaml
hooks:
  postprovision:
    shell: pwsh
    run: |
      Write-Host "Infrastructure ready, setting up databases..."
      ./scripts/setup-database.ps1
      
      Write-Host "Configuring application settings..."
      ./scripts/configure-app-settings.ps1
```

### चरण ४: एप्लिकेसन प्याकेजिङ
- एप्लिकेसन कोड निर्माण गर्छ
- परिनियोजनका आर्टिफ्याक्टहरू सिर्जना गर्छ
- लक्षित प्लेटफर्मका लागि प्याकेज गर्छ (कन्टेनर, ZIP फाइल आदि।)

### चरण ५: प्रि-डिप्लोय हुकहरू
```yaml
hooks:
  predeploy:
    shell: sh
    run: |
      echo "Running pre-deployment tests..."
      npm run test:unit
      
      echo "Database migrations..."
      npm run db:migrate
```

### चरण ६: एप्लिकेसन परिनियोजन
- प्याकेज गरिएका एप्लिकेसनहरू Azure सेवाहरूमा परिनियोजन गर्छ
- कन्फिगरेसन सेटिङहरू अद्यावधिक गर्छ
- सेवाहरू सुरु गर्छ/पुनः सुरु गर्छ

### चरण ७: पोस्ट-डिप्लोय हुकहरू
```yaml
hooks:
  postdeploy:
    shell: sh
    run: |
      echo "Running integration tests..."
      npm run test:integration
      
      echo "Warming up applications..."
      curl --fail "$WEB_URL/health"
```

### हुकका त्रुटिहरू सम्हाल्ने

पूर्वनिर्धारित रूपमा, **हुक आदेश शून्यबाहेकको कोडसहित बन्द भएमा azd ले सम्पूर्ण कार्य रोक्छ.** सामान्यतया तपाईंले चाहने व्यवहार यही हो—माइग्रेसन असफल भएमा बिग्रिएको एप पठाउनुको सट्टा परिनियोजन रोकिनुपर्छ। तर यसको अर्थ हुकहरू सावधानीपूर्वक लेख्नुपर्छ।

**१. असफलता स्पष्ट र जानाजानी हुने बनाउनुहोस्.** हुकको अन्तिम आदेशले शून्यबाहेकको एक्जिट कोड फर्काएमा हुक असफल हुन्छ। शेल स्क्रिप्टहरूमा `set -e` थप्नुहोस्, ताकि हुक पहिलो असफल आदेशमै रोकिन्छ र चुपचाप अगाडि बढ्दैन:

```yaml
hooks:
  predeploy:
    shell: sh
    run: |
      set -e                      # stop on the first error
      npm run test:unit           # if tests fail, the deploy halts here
      npm run db:migrate
```

**२. azd नरोकी हुक असफल हुन दिनुहोस्.** गैर-महत्त्वपूर्ण चरणहरूका लागि (वैकल्पिक क्यास वार्म-अप वा सक्दो प्रयास गरिने सूचना)का लागि `continueOnError: true`सेट गर्नुहोस्। azd ले असफलता लग गर्छ तर काम जारी राख्छ:

```yaml
hooks:
  postdeploy:
    shell: sh
    continueOnError: true         # a failure here won't fail 'azd up'
    run: curl -f "$WEB_URL/warmup"
```

**३. पूर्ण रन गर्नुअघि हुकहरू अलग्गै परीक्षण गर्नुहोस्.** हुकको समस्या समाधान गर्न `azd up` चलाउनै पर्दैन—हुकलाई एक्लै चलाएर छिटो-छिटो सुधार गर्न सक्नुहुन्छ:

```bash
azd hooks run predeploy          # runs the matching project/service hooks
azd hooks run postdeploy --service api
```

**४. OS-विशिष्ट शेलहरूमा ध्यान दिनुहोस्.** प्रयोग गर्ने हुकका लागि `shell: pwsh` त्यो चलाउने मेसिनमा PowerShell स्थापना भएको हुनुपर्छ (CI एजेन्टहरूमा समेत). सबैभन्दा धेरै प्लेटफर्ममा चल्ने विकल्पका लागि `shell: sh` प्रयोग गर्नुहोस्, वा दुवै `windows` र `posix` प्रकार उपलब्ध गराउनुहोस्:

```yaml
hooks:
  postprovision:
    posix:
      shell: sh
      run: ./scripts/setup.sh
    windows:
      shell: pwsh
      run: ./scripts/setup.ps1
```

> **डिबग गर्ने सुझाव:** कुनै पनि azd आदेश `--debug` सँग चलाएर हुकको ठ्याक्कै आदेश लाइन र यसको सम्पूर्ण आउटपुट हेर्नुहोस्—स्थानीय रूपमा चल्ने तर CI मा असफल हुने हुकका लागि यो अत्यन्त उपयोगी हुन्छ।

## 🎛️ परिनियोजन कन्फिगरेसन

### सेवाविशेष परिनियोजन सेटिङहरू
```yaml
# azure.yaml
services:
  web:
    project: ./src/web
    host: staticwebapp
    language: js
    dist: dist
    
  api:
    project: ./src/api
    host: containerapp
    language: js
    docker:
      context: .
      path: Dockerfile
    env:
      NODE_ENV: production
      API_VERSION: "1.0.0"
        
  worker:
    project: ./src/worker
    host: function
    language: js
```

### वातावरणअनुसारका कन्फिगरेसनहरू

यी azd का स्थानीय मानहरू मात्र हुन्। तिनलाई स्पष्ट रूपमा पूर्वाधारको/रनटाइम कन्फिगरेसनमा म्याप गर्नुहोस्। `NODE_ENV` सामान्यतया `production` स्टेजिङ परिनियोजनसहित परिनियोजित Node एपका लागि प्रयोग गरिन्छ; परिनियोजनका चरण छुट्याउन एपविशेषको छुट्टै भेरिएबल प्रयोग गर्नुहोस्।

```bash
# Development environment
azd env set NODE_ENV development
azd env set DEBUG true
azd env set LOG_LEVEL debug

# Staging environment
azd env new staging
azd env set NODE_ENV production
azd env set DEBUG false
azd env set LOG_LEVEL info

# Production environment
azd env new production
azd env set NODE_ENV production
azd env set DEBUG false
azd env set LOG_LEVEL error
```

## 🔧 उन्नत परिनियोजन परिदृश्यहरू

### बहु-सेवा एप्लिकेसनहरू
```yaml
# Complex application with multiple services
services:
  # Frontend applications
  web-app:
    project: ./src/web
    host: staticwebapp
  
  admin-portal:
    project: ./src/admin
    host: appservice
    
  # Backend services
  user-api:
    project: ./src/services/users
    host: containerapp
    
  order-api:
    project: ./src/services/orders
    host: containerapp
    
  payment-api:
    project: ./src/services/payments
    host: function
    
  # Background processing
  notification-worker:
    project: ./src/workers/notifications
    host: containerapp
    
  report-worker:
    project: ./src/workers/reports
    host: function
```

### ब्लु-ग्रीन परिनियोजनहरू

**सञ्चालनको उदाहरणात्मक रूपरेखा:** तपाईंले दुवै वातावरण, साझा ट्राफिक-रुटिङ तह र तलका दुई स्क्रिप्ट आफैँ उपलब्ध गराउनुपर्छ। azd ले ट्राफिक स्विच गर्दैन वा रोलब्याकका लागि तयारी स्वतः प्रमाणित गर्दैन। नीलो वातावरणले परीक्षण पार नगरेसम्म र रोलब्याक आवश्यक नपर्ने अवस्था नआएसम्म हरियो वातावरण कायम राख्नुहोस्।

```bash
# Create blue environment
azd env new production-blue
azd up --environment production-blue

# Test blue environment
./scripts/test-environment.sh production-blue

# Switch traffic to blue (manual DNS/load balancer update)
./scripts/switch-traffic.sh production-blue

# Clean up green environment
azd env select production-green
azd down --force
```

### क्यानरी परिनियोजनहरू
```bash
# Requires an existing Container App in multiple-revision mode and two
# ready revisions. Replace placeholders with actual revision names.
az containerapp ingress traffic set \
  --name "<app-name>" --resource-group "<rg-name>" \
  --revision-weight "<stable-revision>=90" "<canary-revision>=10"
```

ट्राफिक विभाजन Container Apps कन्फिगरेसनको काम हो (Bicep वा Azure CLI)को, `azure.yaml` `trafficSplit` प्रिभ्यु गर्ने/गुणको होइन। प्रिभ्यु प्रावधान र त्यसपछिका परिनियोजनहरूले तपाईंले रोजेको रिभिजन मोड र रुटिङ नियमहरू कायम राख्नुपर्छ।

### चरणबद्ध परिनियोजनहरू
```bash
#!/bin/bash
# deploy-staged.sh
set -e

echo "Deploying to development..."
azd env select dev
azd up --no-prompt

echo "Running dev tests..."
./scripts/test-environment.sh dev

echo "Deploying to staging..."
azd env select staging
azd up --no-prompt

echo "Running staging tests..."
./scripts/test-environment.sh staging

echo "Manual approval required for production..."
read -p "Deploy to production? (y/N): " confirm
if [[ $confirm == [yY] ]]; then
    echo "Deploying to production..."
    azd env select production
    azd up --no-prompt
    
    echo "Running production smoke tests..."
    ./scripts/test-environment.sh production
fi
```

## 🐳 कन्टेनर परिनियोजनहरू

### Container App परिनियोजनहरू
```yaml
services:
  api:
    project: ./src/api
    host: containerapp
    language: js
    docker:
      context: .
      path: Dockerfile
      buildArgs:
        - BUILD_VERSION=${BUILD_VERSION}
        - NODE_ENV=production
    env:
      NODE_ENV: production
```

रनटाइम गोप्य मानहरू कन्फिगर गर्न `configuration.secrets`/`secretRef` (वा Key Vault सन्दर्भहरू) र स्केलिङका लागि `template.scale` Container App पूर्वाधारमा प्रयोग गर्नुहोस्। सेवा-स्तरका `secrets` वा `scale` गुणहरू आफैँ नबनाउनुहोस्। `azure.yaml`.

### बहु-चरणीय Dockerfile अनुकूलन
```dockerfile
# Dockerfile
FROM node:22-alpine AS base
WORKDIR /app
COPY package*.json ./

FROM base AS development
RUN npm ci
COPY . .
CMD ["npm", "run", "dev"]

FROM base AS build
RUN npm ci
COPY . .
RUN npm run build
RUN npm prune --omit=dev

FROM node:22-alpine AS production
WORKDIR /app
COPY --from=build /app/dist ./dist
COPY --from=build /app/node_modules ./node_modules
COPY package*.json ./
EXPOSE 3000
CMD ["npm", "start"]
```

## ⚡ कार्यसम्पादन अनुकूलन

### सेवाविशेष परिनियोजनहरू
```bash
# Deploy a specific service for faster iteration
azd deploy web
azd deploy api

# Deploy all services
azd deploy
```

### बिल्ड क्यासिङ
```yaml
# azure.yaml fragment - assumes package.json has a build script
services:
  web:
    project: ./src/web
    language: js
    host: appservice
    dist: dist
```

मानक Node कार्यप्रवाहले प्याकेज स्क्रिप्टहरू प्रयोग गर्छ; सेवा `prepackage` हुकहरूले आवश्यक चरण थप्न सक्छन्। Docker तहको क्यासिङ सेवा बिल्ड आदेश परिभाषित गर्नुभन्दा अलग हो।

### कुशल कोड परिनियोजनहरू
```bash
# Use azd deploy (not azd up) for code-only changes
# This skips infrastructure provisioning and is much faster
azd deploy

# Deploy specific service for fastest iteration
azd deploy api
```

## 🔍 परिनियोजन अनुगमन

### वास्तविक-समय परिनियोजन अनुगमन
```bash
# Monitor application in real-time
azd monitor --live

# View application logs
azd monitor --logs

# Check deployment status
azd show
```

### स्वास्थ्य जाँचहरू
```bicep
// Partial Container App container definition:
// merge into properties.template.containers[] in your Bicep resource.
probes: [
  {
    type: 'Readiness'
    httpGet: {
      path: '/health'
      port: 3000
      scheme: 'HTTP'
    }
    initialDelaySeconds: 10
    periodSeconds: 30
    timeoutSeconds: 10
    failureThreshold: 3
  }
]
```

तपाईंको एपले `/health`कार्यान्वयन गर्नुपर्छ; azd ले यो स्वतः उपलब्ध गराउँदैन। कुनै सामान्य `azure.yaml` `healthCheck` सेवा गुण छैन।

### परिनियोजनपछिको प्रमाणीकरण
```bash
#!/bin/bash
# scripts/validate-deployment.sh
set -e

echo "Validating deployment..."

# Check application health
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')

echo "Testing web application..."
if curl -f "$WEB_URL"; then
    echo "✅ Web application is healthy"
else
    echo "❌ Web application health check failed"
    exit 1
fi

echo "Testing API..."
if curl -f "$API_URL/lists"; then
    echo "✅ API is healthy"
else
    echo "❌ API health check failed"
    exit 1
fi

echo "Running integration tests..."
npm run test:integration

echo "✅ Deployment validation completed successfully"
```

## 🔐 सुरक्षा सम्बन्धी विचारहरू

### गोप्य मानहरूको व्यवस्थापन
```bash
# Interactive Key Vault reference setup; requires appropriate vault permissions
azd env set-secret DATABASE_PASSWORD
azd env set-secret JWT_SECRET
azd env set-secret API_KEY
```

`azd env set ... --secret` अमान्य छ। साधारण वातावरण मानहरू स्थानीय रूपमा सादा पाठमा हुन्छन्; read आदेशहरूले तिनलाई लुकाउँछन् भनेर नमान्नुहोस्। माथिका आदेशहरूले Key Vault सन्दर्भहरू बचत गर्छन्, तर तपाईंको पूर्वाधार/एप्लिकेसनले अझै पनि गोप्य मानहरू प्रयोग गर्नुपर्छ र रनटाइम पहिचानलाई पहुँच दिनुपर्छ।

### नेटवर्क सुरक्षा
Bicep मा नेटवर्क प्यारामिटरहरू घोषणा र प्रयोग गर्नुहोस्, र तिनलाई `infra/main.parameters.json`मा म्याप गर्नुहोस्। कुनै सामान्य `infra.parameters` ओभरले `azure.yaml`मा हुँदैन। उदाहरणका लागि दिइएका दस्तावेजी दायराहरू `203.0.113.0/24` र `198.51.100.0/24` वास्तविक कार्यालयका/VPN नेटवर्क होइनन्; तिनको सट्टा अधिकृत नेटवर्क दायराहरू राख्नुहोस्।

### पहिचान र पहुँच व्यवस्थापन
Container App को `identity` Bicep मा सक्षम गर्नुहोस् र भल्टको दायरामा आवश्यक Key Vault डेटा-प्लेन भूमिका तोक्नुहोस्। त्यस स्रोतमा नाम दिइएका Key Vault-समर्थित गोप्य मानहरू र रनटाइम सन्दर्भहरू कन्फिगर गर्नुहोस्; `identity` र `keyVault` सामान्य azd सेवा गुणहरू होइनन्। हेर्नुहोस् [प्रमाणीकरण र Managed Identity](../chapter-03-configuration/authsecurity.md).

## 🚨 रोलब्याक रणनीतिहरू

### छिटो रोलब्याक
```bash
# AZD doesn't have built-in rollback. Recommended approaches:

# Option 1: Redeploy from Git (recommended)
git revert HEAD  # Revert the problematic commit
git push
azd deploy

# Option 2: Redeploy specific commit
git checkout "<previous-commit-hash>"
azd deploy
git checkout main
```

### पूर्वाधार रोलब्याक
```bash
# Preview infrastructure changes before applying
azd provision --preview

# For infrastructure rollback, use version control:
git revert HEAD  # Revert infrastructure changes
azd provision    # Apply previous infrastructure state
```

### डेटाबेस माइग्रेसन रोलब्याक
```bash
#!/bin/bash
# scripts/rollback-database.sh

echo "Rolling back database migrations..."
npm run db:rollback

echo "Validating database state..."
npm run db:validate

echo "Database rollback completed"
```

## 📊 परिनियोजन मेट्रिक्स

### परिनियोजन कार्यसम्पादन ट्र्याक गर्ने
```bash
# View current deployment status
azd show

# Monitor application with Application Insights
azd monitor --overview

# View live metrics
azd monitor --live
```

### आफूले बनाएका मेट्रिक्स सङ्कलन
```yaml
# azure.yaml - Configure custom metrics
hooks:
  postdeploy:
    shell: sh
    run: |
      # Record deployment metrics
      DEPLOY_TIME=$(date +%s)
      SERVICE_COUNT=$(azd show --output json | jq '.services | length')
      
      # Send to monitoring system
      curl -X POST "https://metrics.company.com/deployments" \
        -H "Content-Type: application/json" \
        -d "{\"timestamp\": $DEPLOY_TIME, \"service_count\": $SERVICE_COUNT}"
```

## 🎯 उत्तम अभ्यासहरू

### १. वातावरणको एकरूपता
```bash
# Use consistent naming
azd env new dev-$(whoami)
azd env new staging-$(git rev-parse --short HEAD)
azd env new production-v1

# Maintain environment parity
./scripts/sync-environments.sh
```

### २. पूर्वाधार प्रमाणीकरण
```bash
# Preview infrastructure changes before deployment
azd provision --preview

# Use ARM/Bicep linting
az bicep lint --file infra/main.bicep

# Validate Bicep syntax
az bicep build --file infra/main.bicep
```

### ३. परीक्षण एकीकरण
```yaml
hooks:
  predeploy:
    shell: sh
    run: |
      # Unit tests
      npm run test:unit
      
      # Security scanning
      npm audit
      
      # Code quality checks
      npm run lint
      npm run type-check
      
  postdeploy:
    shell: sh
    run: |
      # Integration tests
      npm run test:integration
      
      # Performance tests
      npm run test:performance
      
      # Smoke tests
      npm run test:smoke
```

### ४. दस्तावेजीकरण र लगिङ
```bash
# Document deployment procedures
echo "# Deployment Log - $(date)" >> DEPLOYMENT.md
echo "Environment: $(azd env get-value AZURE_ENV_NAME)" >> DEPLOYMENT.md
echo "Services deployed: $(azd show --output json | jq -r '.services | keys | join(", ")')" >> DEPLOYMENT.md
```

## अर्का चरणहरू

- [स्रोतहरू प्रावधान गर्ने](provisioning.md) - पूर्वाधार व्यवस्थापनबारे गहिराइमा जान्नुहोस्
- [परिनियोजनअघिको योजना](../chapter-06-pre-deployment/capacity-planning.md) - आफ्नो परिनियोजन रणनीति योजना गर्नुहोस्
- [सामान्य समस्याहरू](../chapter-07-troubleshooting/common-issues.md) - परिनियोजनका समस्या समाधान गर्नुहोस्
- [उत्तम अभ्यासहरू](../chapter-07-troubleshooting/debugging.md) - उत्पादनका लागि तयार परिनियोजन रणनीतिहरू

## 🎯 व्यावहारिक परिनियोजन अभ्यासहरू

### अभ्यास १: क्रमिक परिनियोजन कार्यप्रवाह (२० मिनेट)
**लक्ष्य**: पूर्ण र क्रमिक परिनियोजनबीचको भिन्नतामा निपुण हुनुहोस्

**सुरुआती अवस्था:** Bash, Node.js 22, Git, azd मा साइन-इन, र परिनियोजन अनुमति भएको Azure सदस्यता। नयाँ डाइरेक्टरीमा चलाउनुहोस्; शुल्क लाग्ने App Service/र Cosmos DB स्रोतहरू बन्ने अपेक्षा गर्नुहोस्। लाग्ने समय क्षेत्र र टेम्प्लेटअनुसार फरक हुन्छ।

```bash
# Initial deployment
mkdir deployment-practice && cd deployment-practice
azd init --template todo-nodejs-mongo .
time azd up

# Record initial deployment time
echo "Full deployment: $(date)" > deployment-log.txt

# Make a code change
echo "// Updated $(date)" >> src/api/src/index.ts

# Deploy only code (fast)
time azd deploy
echo "Code-only deployment: $(date)" >> deployment-log.txt

# Compare times
cat deployment-log.txt

# Clean up
azd down --force --purge
```

**सफलताका मापदण्डहरू:**
- [ ] दुवै आदेश चलाउन लागेको समय टिप्नुहोस् (कुनै निश्चित अवधि सुनिश्चित हुँदैन)
- [ ] दुवै आदेश सफलतापूर्वक पूरा हुन्छन्
- [ ] API काम गरिरहन्छ; टिप्पणी मात्र परिवर्तन गर्दा UI मा देखिने परिवर्तन हुँदैन
- [ ] पछि पूर्वाधारमा कुनै परिवर्तन हुँदैन `azd deploy`

**सिकाइको उपलब्धि**: `azd deploy` ले पूर्वाधार प्रावधान गर्न छोड्छ। निश्चित प्रतिशतले गति बढ्छ भनेर नठानी नापिएको समय तुलना गर्नुहोस्।

### अभ्यास २: आफूले बनाएका परिनियोजन हुकहरू (३० मिनेट)
**लक्ष्य**: परिनियोजनअघिको र पछिको स्वचालन कार्यान्वयन गर्नुहोस्

**सुरुआती अवस्था:** माथि सुरु गरिएको `deployment-practice` परियोजना। त्यसलाई सफा गर्नुभएको छ भने, कोड-मात्र परिनियोजन परीक्षण गर्नुअघि फेरि `azd up` चलाउनुहोस्। तलको प्रमाणीकरणले नभएको रुट `test:unit` स्क्रिप्ट होइन, API को वास्तविक बिल्ड स्क्रिप्ट प्रयोग गर्छ। टेम्प्लेटका API परीक्षणलाई कन्फिगर गरिएको डेटाबेस पहुँच चाहिन्छ; ती अलग्गै युनिट परीक्षण होइनन्।

```bash
# Create pre-deploy validation script
mkdir -p scripts
cat > scripts/pre-deploy-check.sh << 'EOF'
#!/bin/bash
set -e
echo "⚠️ Running pre-deployment checks..."

# Install API dependencies and check its actual lint/TypeScript build
npm --prefix src/api ci
if ! npm --prefix src/api run build; then
    echo "❌ Build validation failed! Aborting deployment."
    exit 1
fi

# Check for uncommitted changes
if [[ -n $(git status -s) ]]; then
    echo "⚠️ Warning: Uncommitted changes detected"
fi

echo "✅ Pre-deployment checks passed!"
EOF

chmod +x scripts/pre-deploy-check.sh

# Create post-deploy smoke test
cat > scripts/post-deploy-test.sh << 'EOF'
#!/bin/bash
set -e
echo "💨 Running smoke tests..."

WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')

if curl -f "$WEB_URL"; then
    echo "✅ Health check passed!"
else
    echo "❌ Health check failed!"
    exit 1
fi

echo "✅ Smoke tests completed!"
EOF

chmod +x scripts/post-deploy-test.sh

# Merge the following into the EXISTING azure.yaml using your editor.
# If hooks already exists, merge its children; never append a duplicate YAML key.
```

```yaml

hooks:
  predeploy:
    shell: sh
    run: ./scripts/pre-deploy-check.sh
    
  postdeploy:
    shell: sh
    run: ./scripts/post-deploy-test.sh
```

```bash
# Test deployment with hooks
azd deploy
```

**सफलताका मापदण्डहरू:**
- [ ] प्रि-डिप्लोय स्क्रिप्ट परिनियोजनअघि चल्छ
- [ ] बिल्ड प्रमाणीकरण असफल भएमा परिनियोजन रोकिन्छ
- [ ] पोस्ट-डिप्लोय स्मोक परीक्षणले स्वास्थ्य जाँच गर्छ
- [ ] हुकहरू सही क्रममा चल्छन्

### अभ्यास ३: बहु-वातावरणीय परिनियोजन रणनीति (४५ मिनेट)
**लक्ष्य**: चरणबद्ध परिनियोजन कार्यप्रवाह कार्यान्वयन गर्नुहोस् (डेभ → स्टेजिङ → उत्पादन)

**सुरुवाती अवस्था:** उही सुरु गरिएको todo परियोजना, जसमा `jq`छ। तलका वातावरणहरू वास्तविक सदस्यता/स्थान मानहरू प्रयोग गरेर सिर्जना गर्नुहोस् (वा सेट गर्नुहोस् `AZURE_SUBSCRIPTION_ID`/`AZURE_LOCATION` प्रत्येकमा) **अघि** प्रम्प्टविहीन कार्यप्रवाह चलाउनुभन्दा। यसले छुटेका मानहरू आफैं बनाउनुको सट्टा जानाजानी असफल हुन्छ। वास्तविक उत्पादन सदस्यता नभई प्रयोगपछि हटाउन मिल्ने प्रशिक्षण वातावरणहरू मात्र प्रयोग गर्नुहोस्।

```bash
# Create deployment script
cat > deploy-staged.sh << 'EOF'
#!/bin/bash
set -e

echo "🚀 Staged Deployment Workflow"
echo "=============================="

# Step 1: Deploy to dev
echo "
🛠️ Step 1: Deploying to development..."
azd env select dev
azd up --no-prompt

echo "Running dev tests..."
curl -f "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Step 2: Deploy to staging
echo "
🔍 Step 2: Deploying to staging..."
azd env select staging
azd up --no-prompt

echo "Running staging tests..."
curl -f "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Step 3: Manual approval for production
echo "
✅ Dev and staging deployments successful!"
read -p "Deploy to production? (yes/no): " confirm

if [[ $confirm == "yes" ]]; then
    echo "
🎉 Step 3: Deploying to production..."
    azd env select production
    azd up --no-prompt
    
    echo "Running production smoke tests..."
    curl -f "$(azd show --output json | jq -er '.services.web.ingressUrl')"
    
    echo "
✅ Production deployment completed!"
else
    echo "❌ Production deployment cancelled"
fi
EOF

chmod +x deploy-staged.sh

# Create environments
# Reuse existing dev if you completed Exercise 1; create unused environments
azd env select dev
azd env new staging --subscription "<subscription-id>" --location eastus2
azd env new production --subscription "<subscription-id>" --location eastus2

# Run staged deployment
./deploy-staged.sh

# After verification, delete each disposable deployment (review prompts)
azd down --environment dev
azd down --environment staging
azd down --environment production
```

**सफलताका मापदण्डहरू:**
- [ ] Dev वातावरण सफलतापूर्वक डिप्लोय हुन्छ
- [ ] Staging वातावरण सफलतापूर्वक डिप्लोय हुन्छ
- [ ] उत्पादनका लागि म्यानुअल स्वीकृति आवश्यक हुन्छ
- [ ] सबै वातावरणमा काम गर्ने स्वास्थ्य जाँचहरू छन्
- [ ] आवश्यक परेमा रोलब्याक गर्न सकिन्छ

### अभ्यास ४: रोलब्याक रणनीति (२५ मिनेट)
**लक्ष्य**: Git प्रयोग गरेर डिप्लोयमेन्ट रोलब्याक कार्यान्वयन र परीक्षण गर्नुहोस्

**सुरुवाती अवस्था:** सबै आधारभूत स्रोत कमिट गरिएको, Git कार्यकारी ट्री सफा रहेको र प्रयोगपछि हटाउन मिल्ने कन्फिगर गरिएको वातावरण भएको todo टेम्प्लेटको छुट्टै प्रशिक्षण चेकआउट। वास्तविक उत्पादन परियोजनामा कहिल्यै जानाजानी त्रुटि नल्याउनुहोस्। `APP_VERSION` तलको प्रविष्टि तपाईंले स्पष्ट रूपमा एपमा नजोडेसम्म अभिलेख राख्नका लागि मात्र हो।

```bash
# Deploy v1
azd env set APP_VERSION "1.0.0"
azd up

# Save v1 commit hash
V1_COMMIT=$(git rev-parse HEAD)
echo "v1 commit: $V1_COMMIT"

# Deploy v2 with breaking change
echo "throw new Error('Intentional break');" >> src/api/src/index.ts
git add src/api/src/index.ts
git commit -m "v2 with intentional break"
azd env set APP_VERSION "2.0.0"
DEPLOY_FAILED=false
azd deploy api || DEPLOY_FAILED=true

# Detect failure and rollback
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
if [ "$DEPLOY_FAILED" = true ] || ! curl -f "$API_URL/lists"; then
    echo "❌ v2 deployment failed! Rolling back..."
    
    # Rollback using git
    git revert HEAD --no-edit
    
    # Rollback environment
    azd env set APP_VERSION "1.0.0"
    
    # Redeploy v1
    azd deploy api
    curl --fail "$API_URL/lists"
    
    echo "✅ Rolled back to v1.0.0"
fi

# Clean up the disposable deployment when finished
azd down
```

**सफलताका मापदण्डहरू:**
- [ ] डिप्लोयमेन्टका विफलताहरू पत्ता लगाउन सकिन्छ
- [ ] रोलब्याक स्क्रिप्ट स्वतः चल्छ
- [ ] एप्लिकेसन काम गर्ने अवस्थामा फर्किन्छ
- [ ] रोलब्याकपछि स्वास्थ्य जाँचहरू सफल हुन्छन्

## 📊 डिप्लोयमेन्ट मेट्रिक्सको अनुगमन

### आफ्नो डिप्लोयमेन्टको कार्यसम्पादन अनुगमन गर्नुहोस्

```bash
# Create deployment metrics script
cat > track-deployment.sh << 'EOF'
#!/bin/bash
START_TIME=$(date +%s)

azd deploy "$@"
DEPLOY_STATUS=$?

END_TIME=$(date +%s)
DURATION=$((END_TIME - START_TIME))

echo "
📊 Deployment Metrics:"
echo "Duration: ${DURATION}s"
echo "Timestamp: $(date)"
echo "Environment: $(azd env get-value AZURE_ENV_NAME)"
echo "Services: $(azd show --output json | jq -r '.services | keys | join(", ")')"

# Log to file
echo "$(date +%Y-%m-%dT%H:%M:%S),$DURATION,$(azd env get-value AZURE_ENV_NAME)" >> deployment-metrics.csv
exit "$DEPLOY_STATUS"
EOF

chmod +x track-deployment.sh

# Use it
./track-deployment.sh
```

**आफ्ना मेट्रिक्स विश्लेषण गर्नुहोस्:**
```bash
# View deployment history
cat deployment-metrics.csv

# Calculate average deployment time
awk -F',' '{sum+=$2; count++} END {print "Average: " sum/count "s"}' deployment-metrics.csv
```

## थप स्रोतहरू

- [Azure Developer CLI डिप्लोयमेन्ट सन्दर्भ](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [Azure App Service डिप्लोयमेन्ट](https://learn.microsoft.com/en-us/azure/app-service/deploy-local-git)
- [Azure Container Apps डिप्लोयमेन्ट](https://learn.microsoft.com/en-us/azure/container-apps/deploy-artifact)
- [Azure Functions डिप्लोयमेन्ट](https://learn.microsoft.com/en-us/azure/azure-functions/functions-deployment-slots)

---

**नेभिगेसन**
- **अघिल्लो पाठ**: [तपाईंको पहिलो परियोजना](../chapter-01-foundation/first-project.md)
- **अर्को पाठ**: [स्रोतहरूको प्रबन्ध](provisioning.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->