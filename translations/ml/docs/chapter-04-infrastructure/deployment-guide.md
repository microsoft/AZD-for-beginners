# ഡിപ്ലോയ്‌മെന്റ് ഗൈഡ് - AZD ഡിപ്ലോയ്‌മെന്റുകളിൽ പ്രാവീണ്യം നേടുക

**അധ്യായ നാവിഗേഷൻ:**
- **📚 കോഴ്‌സിന്റെ ഹോം**: [തുടക്കക്കാർക്കുള്ള AZD](../../README.md)
- **📖 നിലവിലെ അധ്യായം**: അധ്യായം 4 - ഇൻഫ്രാസ്ട്രക്ചർ ആസ് കോഡ്, ഡിപ്ലോയ്‌മെന്റ്
- **⬅️ മുൻ അധ്യായം**: [അധ്യായം 3: കോൺഫിഗറേഷൻ](../chapter-03-configuration/configuration.md)
- **➡️ അടുത്തത്**: [വിഭവങ്ങൾ പ്രൊവിഷൻ ചെയ്യൽ](provisioning.md)
- **🧩 ഈ അധ്യായത്തിലും**: [നിങ്ങളുടെ സ്വന്തം ടെംപ്ലേറ്റ് തയ്യാറാക്കൽ](custom-templates.md)
- **🚀 അടുത്ത അധ്യായം**: [അധ്യായം 5: മൾട്ടി-ഏജന്റ് AI പരിഹാരങ്ങൾ](../../examples/retail-scenario.md)

## ആമുഖം

> പരിശോധിച്ചത് `azd 1.37.2` (നവംബർ 2026). കമാൻഡുകൾ Bash ഉപയോഗിക്കുന്നു; JSON ഉദാഹരണങ്ങൾക്ക് `jq`. വ്യക്തമായി ആരംഭിച്ച todo അഭ്യാസം ഒഴികെ, നൂതന ഉദാഹരണങ്ങൾ **ഇന്റഗ്രേഷൻ ഭാഗങ്ങൾ**: നിങ്ങൾ തന്നെ സോഴ്‌സ്, ഇൻഫ്രാസ്ട്രക്ചർ, ടെസ്റ്റുകൾ, സ്ക്രിപ്റ്റുകൾ എന്നിവ നൽകണം. ഈ പരിശോധനയിൽ Azure ഡിപ്ലോയ്‌മെന്റുകളൊന്നും നടത്തിയിട്ടില്ല.

Azure Developer CLI ഉപയോഗിച്ച് ആപ്ലിക്കേഷനുകൾ ഡിപ്ലോയ് ചെയ്യുന്നതിനെക്കുറിച്ച് അറിയേണ്ടതെല്ലാം ഈ സമഗ്ര ഗൈഡ് ഉൾക്കൊള്ളുന്നു—ഒറ്റ കമാൻഡിലുള്ള അടിസ്ഥാന ഡിപ്ലോയ്‌മെന്റുകൾ മുതൽ കസ്റ്റം ഹുക്കുകൾ, ഒന്നിലധികം പരിസ്ഥിതികൾ, CI/CD ഇന്റഗ്രേഷൻ എന്നിവയുള്ള നൂതന പ്രൊഡക്ഷൻ സാഹചര്യങ്ങൾ വരെ. പ്രായോഗിക ഉദാഹരണങ്ങളും മികച്ച രീതികളും ഉപയോഗിച്ച് മുഴുവൻ ഡിപ്ലോയ്‌മെന്റ് ജീവിതചക്രത്തിലും പ്രാവീണ്യം നേടുക.

## പഠന ലക്ഷ്യങ്ങൾ

ഈ ഗൈഡ് പൂർത്തിയാക്കുന്നതോടെ നിങ്ങൾക്ക്:
- Azure Developer CLI-യിലെ എല്ലാ ഡിപ്ലോയ്‌മെന്റ് കമാൻഡുകളും വർക്ക്ഫ്ലോകളും കൈകാര്യം ചെയ്യാൻ കഴിയും
- പ്രൊവിഷനിംഗ് മുതൽ നിരീക്ഷണം വരെയുള്ള മുഴുവൻ ഡിപ്ലോയ്‌മെന്റ് ജീവിതചക്രവും മനസ്സിലാക്കാൻ കഴിയും
- ഡിപ്ലോയ്‌മെന്റിന് മുമ്പും ശേഷവുമുള്ള ഓട്ടോമേഷനായി കസ്റ്റം ഡിപ്ലോയ്‌മെന്റ് ഹുക്കുകൾ നടപ്പിലാക്കാൻ കഴിയും
- പരിസ്ഥിതിക്ക് അനുയോജ്യമായ പാരാമീറ്ററുകൾ ഉപയോഗിച്ച് ഒന്നിലധികം പരിസ്ഥിതികൾ കോൺഫിഗർ ചെയ്യാൻ കഴിയും
- ബ്ലൂ-ഗ്രീൻ, കാനറി ഡിപ്ലോയ്‌മെന്റുകൾ ഉൾപ്പെടെയുള്ള നൂതന ഡിപ്ലോയ്‌മെന്റ് തന്ത്രങ്ങൾ സജ്ജമാക്കാൻ കഴിയും
- azd ഡിപ്ലോയ്‌മെന്റുകൾ CI/CD പൈപ്പ്‌ലൈനുകളിലും DevOps വർക്ക്ഫ്ലോകളിലും ഇന്റഗ്രേറ്റ് ചെയ്യാൻ കഴിയും

## പഠനഫലങ്ങൾ

പൂർത്തിയാക്കിയ ശേഷം, നിങ്ങൾക്ക്:
- എല്ലാ azd ഡിപ്ലോയ്‌മെന്റ് വർക്ക്ഫ്ലോകളും സ്വതന്ത്രമായി പ്രവർത്തിപ്പിക്കാനും പ്രശ്നപരിഹാരം നടത്താനും കഴിയും
- ഹുക്കുകൾ ഉപയോഗിച്ച് കസ്റ്റം ഡിപ്ലോയ്‌മെന്റ് ഓട്ടോമേഷൻ രൂപകൽപ്പന ചെയ്യാനും നടപ്പിലാക്കാനും കഴിയും
- ഉചിതമായ സുരക്ഷയും നിരീക്ഷണവും സഹിതം പ്രൊഡക്ഷന് തയ്യാറായ ഡിപ്ലോയ്‌മെന്റുകൾ കോൺഫിഗർ ചെയ്യാൻ കഴിയും
- സങ്കീർണ്ണമായ മൾട്ടി-എൻവയോൺമെന്റ് ഡിപ്ലോയ്‌മെന്റ് സാഹചര്യങ്ങൾ കൈകാര്യം ചെയ്യാൻ കഴിയും
- ഡിപ്ലോയ്‌മെന്റ് പ്രകടനം മെച്ചപ്പെടുത്താനും റോൾബാക്ക് തന്ത്രങ്ങൾ നടപ്പിലാക്കാനും കഴിയും
- azd ഡിപ്ലോയ്‌മെന്റുകൾ എന്റർപ്രൈസ് DevOps രീതികളിൽ ഇന്റഗ്രേറ്റ് ചെയ്യാൻ കഴിയും

## ഡിപ്ലോയ്‌മെന്റ് അവലോകനം

Azure Developer CLI നിരവധി ഡിപ്ലോയ്‌മെന്റ് കമാൻഡുകൾ നൽകുന്നു:
- `azd up` - പൂർണ്ണ വർക്ക്ഫ്ലോ (പ്രൊവിഷൻ + ഡിപ്ലോയ്)
- `azd provision` - സൃഷ്ടിക്കൽ/Azure വിഭവങ്ങൾ മാത്രം അപ്‌ഡേറ്റ് ചെയ്യുക
- `azd deploy` - ആപ്ലിക്കേഷൻ കോഡ് മാത്രം ഡിപ്ലോയ് ചെയ്യുക
- `azd package` - ആപ്ലിക്കേഷനുകൾ ബിൽഡ് ചെയ്ത് പാക്കേജ് ചെയ്യുക

## അടിസ്ഥാന ഡിപ്ലോയ്‌മെന്റ് വർക്ക്ഫ്ലോകൾ

### പൂർണ്ണ ഡിപ്ലോയ്‌മെന്റ് (azd up)
പുതിയ പ്രോജക്റ്റുകൾക്കുള്ള ഏറ്റവും സാധാരണമായ വർക്ക്ഫ്ലോ:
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

### ഇൻഫ്രാസ്ട്രക്ചർ മാത്രം ഡിപ്ലോയ് ചെയ്യൽ
Azure വിഭവങ്ങൾ മാത്രം അപ്‌ഡേറ്റ് ചെയ്യേണ്ടപ്പോൾ:
```bash
# Provision/update infrastructure
azd provision

# Provision with dry-run to preview changes
azd provision --preview

# Provisioning applies infrastructure, not an azure.yaml service selection.
# In a configured layered project, use: azd provision <layer-name>
```

### കോഡ് മാത്രം ഡിപ്ലോയ് ചെയ്യൽ
ആപ്ലിക്കേഷൻ വേഗത്തിൽ അപ്‌ഡേറ്റ് ചെയ്യാൻ:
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

### ✅ ഡിപ്ലോയ്‌മെന്റ് സ്ഥിരീകരണം

ഏതെങ്കിലും ഡിപ്ലോയ്‌മെന്റിന് ശേഷം വിജയം സ്ഥിരീകരിക്കുക:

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

**വിജയ മാനദണ്ഡങ്ങൾ:**
- ✅ `azd show` പ്രതീക്ഷിച്ച സേവന ലക്ഷ്യങ്ങളുമായി പൊരുത്തപ്പെടുന്ന/URL-കൾ
- ✅ യഥാർത്ഥ ആപ്ലിക്കേഷൻ റൂട്ടുകളിലേക്കുള്ള അഭ്യർത്ഥനകൾ പ്രതീക്ഷിച്ച സ്റ്റാറ്റസും ബോഡിയും നൽകുന്നു
- ✅ കഴിഞ്ഞ 5 മിനിറ്റിൽ പിശക് ലോഗുകളൊന്നുമില്ല
- ✅ ടെസ്റ്റ് അഭ്യർത്ഥനകൾക്ക് ആപ്ലിക്കേഷൻ പ്രതികരിക്കുന്നു

## 🏗️ ഡിപ്ലോയ്‌മെന്റ് പ്രക്രിയ മനസ്സിലാക്കൽ

### ഹുക്കുകളിൽ പുതുമുഖമാണോ? ഇവിടെ തുടങ്ങുക

ഒരു **ഹുക്ക്** എന്നത് ഡിപ്ലോയ് പ്രക്രിയയിലെ ഒരു പ്രത്യേക സമയത്ത് azd സ്വയം പ്രവർത്തിപ്പിക്കുന്ന കമാൻഡാണ്—പ്രൊവിഷനിംഗിന് മുമ്പോ ശേഷമോ, നിങ്ങളുടെ കോഡ് ഡിപ്ലോയ് ചെയ്യുന്നതിന് മുമ്പോ ശേഷമോ. ഡാറ്റാബേസ് സീഡ് ചെയ്യൽ, മൈഗ്രേഷനുകൾ പ്രവർത്തിപ്പിക്കൽ, അസറ്റുകൾ ബിൽഡ് ചെയ്യൽ, അല്ലെങ്കിൽ ലൈവ് ആപ്പിന്റെ സ്മോക്ക് ടെസ്റ്റ് നടത്തൽ തുടങ്ങിയ ഡിപ്ലോയ്‌മെന്റിനൊപ്പം പതിവായി ചെയ്യേണ്ട ചെറിയ ജോലികൾ ഓട്ടോമേറ്റ് ചെയ്യാൻ ഇവ സഹായിക്കുന്നു.

| ഹുക്ക് | പ്രവർത്തിക്കുന്നത്… | സാധാരണ ഉപയോഗം |
|------|-------|------------|
| `preprovision` | വിഭവങ്ങൾ സൃഷ്ടിക്കുന്നതിന് മുമ്പ് | മുൻവ്യവസ്ഥകൾ പരിശോധിക്കുക, രജിസ്ട്രിയിൽ സൈൻ ഇൻ ചെയ്യുക |
| `postprovision` | വിഭവങ്ങൾ നിലവിൽ വന്ന ശേഷം | വിഭവങ്ങൾ കോൺഫിഗർ ചെയ്യുക, ഡാറ്റാബേസ് സജ്ജമാക്കുക |
| `predeploy` | കോഡ് ഡിപ്ലോയ് ചെയ്യുന്നതിന് മുമ്പ് | ഫ്രണ്ട്-എൻഡ് അസറ്റുകൾ ബിൽഡ് ചെയ്യുക, യൂണിറ്റ് ടെസ്റ്റുകൾ പ്രവർത്തിപ്പിക്കുക |
| `postdeploy` | കോഡ് ലൈവായ ശേഷം | DB മൈഗ്രേഷനുകൾ പ്രവർത്തിപ്പിക്കുക, എൻഡ്‌പോയിന്റിൽ സ്മോക്ക് ടെസ്റ്റ് നടത്തുക |

ഹുക്കുകൾ നിങ്ങളുടെ `azure.yaml`ലാണ്. ഏറ്റവും ലളിതമായ ഉദാഹരണം ഇതാ—ഡിപ്ലോയ്‌മെന്റിന് ശേഷം ഒരു സന്ദേശം പ്രിന്റ് ചെയ്യുക മാത്രമാണ് ഇത് ചെയ്യുന്നത്:

```yaml
# azure.yaml
hooks:
  postdeploy:
    shell: sh
    run: echo "Deployment finished! 🎉"
```

അത്രയേ ഉള്ളൂ—അടുത്ത തവണ നിങ്ങൾ `azd up`പ്രവർത്തിപ്പിക്കുമ്പോൾ സന്ദേശം സ്വയം പ്രിന്റ് ചെയ്യും. പൂർണ്ണ ഡിപ്ലോയ്‌മെന്റ് നടത്താതെ ഒറ്റ ഹുക്ക് മാത്രവും പ്രവർത്തിപ്പിക്കാം; പരിശോധനയ്ക്ക് ഇത് ഏറെ പ്രയോജനകരമാണ്:

```bash
azd hooks run postdeploy
```

താഴെയുള്ള ഘട്ടങ്ങൾ യഥാർത്ഥ സാഹചര്യങ്ങളിലെ ഹുക്കുകൾ കാണിക്കുന്നു (മൈഗ്രേഷനുകൾ, ടെസ്റ്റുകൾ, പരിശോധന) ഓരോ ഘട്ടത്തിനും.

### ഘട്ടം 1: പ്രീ-പ്രൊവിഷൻ ഹുക്കുകൾ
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

### ഘട്ടം 2: ഇൻഫ്രാസ്ട്രക്ചർ പ്രൊവിഷനിംഗ്
- ഇൻഫ്രാസ്ട്രക്ചർ ടെംപ്ലേറ്റുകൾ വായിക്കുന്നു (Bicep/Terraform)
- Azure വിഭവങ്ങൾ സൃഷ്ടിക്കുകയോ അപ്‌ഡേറ്റ് ചെയ്യുകയോ ചെയ്യുന്നു
- നെറ്റ്‌വർക്കിംഗും സുരക്ഷയും കോൺഫിഗർ ചെയ്യുന്നു
- നിരീക്ഷണവും ലോഗിംഗും സജ്ജമാക്കുന്നു

### ഘട്ടം 3: പോസ്റ്റ്-പ്രൊവിഷൻ ഹുക്കുകൾ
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

### ഘട്ടം 4: ആപ്ലിക്കേഷൻ പാക്കേജിംഗ്
- ആപ്ലിക്കേഷൻ കോഡ് ബിൽഡ് ചെയ്യുന്നു
- ഡിപ്ലോയ്‌മെന്റ് ആർട്ടിഫാക്റ്റുകൾ സൃഷ്ടിക്കുന്നു
- ലക്ഷ്യ പ്ലാറ്റ്‌ഫോമിനായി പാക്കേജ് ചെയ്യുന്നു (കണ്ടെയ്‌നറുകൾ, ZIP ഫയലുകൾ തുടങ്ങിയവ.)

### ഘട്ടം 5: പ്രീ-ഡിപ്ലോയ് ഹുക്കുകൾ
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

### ഘട്ടം 6: ആപ്ലിക്കേഷൻ ഡിപ്ലോയ്‌മെന്റ്
- പാക്കേജ് ചെയ്ത ആപ്ലിക്കേഷനുകൾ Azure സേവനങ്ങളിലേക്ക് ഡിപ്ലോയ് ചെയ്യുന്നു
- കോൺഫിഗറേഷൻ ക്രമീകരണങ്ങൾ അപ്‌ഡേറ്റ് ചെയ്യുന്നു
- സേവനങ്ങൾ ആരംഭിക്കുന്നു/പുനരാരംഭിക്കുന്നു

### ഘട്ടം 7: പോസ്റ്റ്-ഡിപ്ലോയ് ഹുക്കുകൾ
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

### ഹുക്ക് പിശകുകൾ കൈകാര്യം ചെയ്യൽ

സ്ഥിരസ്ഥിതിയായി, **ഒരു ഹുക്ക് കമാൻഡ് പൂജ്യമല്ലാത്ത കോഡ് നൽകി അവസാനിച്ചാൽ, azd മുഴുവൻ പ്രവർത്തനവും നിർത്തും.** സാധാരണയായി നിങ്ങൾക്ക് വേണ്ടതും ഇതുതന്നെയാണ്—മൈഗ്രേഷൻ പരാജയപ്പെട്ടാൽ തകരാറുള്ള ആപ്പ് ഡിപ്ലോയ് ചെയ്യുന്നതിന് പകരം ഡിപ്ലോയ്‌മെന്റ് നിർത്തണം. എന്നാൽ ഹുക്കുകൾ ശ്രദ്ധാപൂർവം എഴുതേണ്ടതുണ്ടെന്നാണ് ഇതിനർത്ഥം.

**1. പരാജയങ്ങൾ വ്യക്തവും ഉദ്ദേശ്യപൂർവവുമാക്കുക.** അവസാന കമാൻഡ് പൂജ്യമല്ലാത്ത എക്സിറ്റ് കോഡ് നൽകുമ്പോൾ ഹുക്ക് പരാജയപ്പെടും. ഷെൽ സ്ക്രിപ്റ്റുകളിൽ, `set -e` ചേർക്കുക; അങ്ങനെ ആദ്യ കമാൻഡ് പരാജയപ്പെട്ട ഉടൻ ഹുക്ക് നിർത്തും, നിശ്ശബ്ദമായി തുടർന്നുപോകില്ല:

```yaml
hooks:
  predeploy:
    shell: sh
    run: |
      set -e                      # stop on the first error
      npm run test:unit           # if tests fail, the deploy halts here
      npm run db:migrate
```

**2. azd നിർത്താതെ ഹുക്ക് പരാജയപ്പെടാൻ അനുവദിക്കുക.** നിർണായകമല്ലാത്ത ഘട്ടങ്ങൾക്ക് (ഐച്ഛിക കാഷ് വോം-അപ്പ് അല്ലെങ്കിൽ ശ്രമിക്കാവുന്ന അറിയിപ്പ് പോലുള്ളവയ്ക്ക്), സജ്ജമാക്കുക `continueOnError: true`. azd പരാജയം ലോഗ് ചെയ്യും, പക്ഷേ പ്രവർത്തനം തുടരും:

```yaml
hooks:
  postdeploy:
    shell: sh
    continueOnError: true         # a failure here won't fail 'azd up'
    run: curl -f "$WEB_URL/warmup"
```

**3. പൂർണ്ണ റൺ നടത്തുന്നതിന് മുമ്പ് ഹുക്കുകൾ ഒറ്റയ്ക്ക് പരീക്ഷിക്കുക.** ഒരു ഹുക്ക് ഡീബഗ് ചെയ്യാൻ `azd up` പ്രവർത്തിപ്പിക്കേണ്ടതില്ല—അത് തനിയെ പ്രവർത്തിപ്പിച്ച് വേഗത്തിൽ മാറ്റങ്ങൾ പരീക്ഷിക്കുക:

```bash
azd hooks run predeploy          # runs the matching project/service hooks
azd hooks run postdeploy --service api
```

**4. OS-നിർദ്ദിഷ്ട ഷെല്ലുകൾ ശ്രദ്ധിക്കുക.** ഉപയോഗിക്കുന്ന ഹുക്കിന് `shell: pwsh` അത് പ്രവർത്തിപ്പിക്കുന്ന മെഷീനിൽ PowerShell ഇൻസ്റ്റാൾ ചെയ്തിരിക്കണം (CI ഏജന്റുകൾ ഉൾപ്പെടെ). ഏറ്റവും വിപുലമായ പോർട്ടബിലിറ്റിക്കായി `shell: sh` ഉപയോഗിക്കുക, അല്ലെങ്കിൽ രണ്ടും `windows` യും `posix` രൂപഭേദങ്ങളും നൽകുക:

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

> **ഡീബഗ്ഗിംഗ് സൂചന:** ഏതെങ്കിലും azd കമാൻഡ് `--debug` ഉപയോഗിച്ച് പ്രവർത്തിപ്പിച്ചാൽ, കൃത്യമായ ഹുക്ക് കമാൻഡ് ലൈനും അതിന്റെ മുഴുവൻ ഔട്ട്‌പുട്ടും കാണാം—പ്രാദേശികമായി പ്രവർത്തിക്കുന്ന ഹുക്ക് CI-യിൽ പരാജയപ്പെടുമ്പോൾ ഇത് വളരെ പ്രയോജനപ്പെടും.

## 🎛️ ഡിപ്ലോയ്‌മെന്റ് കോൺഫിഗറേഷൻ

### സേവന-നിർദ്ദിഷ്ട ഡിപ്ലോയ്‌മെന്റ് ക്രമീകരണങ്ങൾ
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

### പരിസ്ഥിതി-നിർദ്ദിഷ്ട കോൺഫിഗറേഷനുകൾ

ഇവ പ്രാദേശിക azd മൂല്യങ്ങൾ മാത്രമാണ്. ഇൻഫ്രാസ്ട്രക്ചറിലേക്ക് അവ വ്യക്തമായി മാപ്പ് ചെയ്യുക/റൺടൈം കോൺഫിഗറേഷനിലേക്ക്. `NODE_ENV` സാധാരണയായി `production` സ്റ്റേജിംഗ് ഡിപ്ലോയ്‌മെന്റ് ഉൾപ്പെടെയുള്ള ഡിപ്ലോയ് ചെയ്ത Node ആപ്പിനായി ഉപയോഗിക്കുന്നു; ഡിപ്ലോയ്‌മെന്റ് ഘട്ടങ്ങൾ വേർതിരിക്കാൻ പ്രത്യേക ആപ്പ്-നിർദ്ദിഷ്ട വേരിയബിൾ ഉപയോഗിക്കുക.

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

## 🔧 നൂതന ഡിപ്ലോയ്‌മെന്റ് സാഹചര്യങ്ങൾ

### മൾട്ടി-സർവീസ് ആപ്ലിക്കേഷനുകൾ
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

### ബ്ലൂ-ഗ്രീൻ ഡിപ്ലോയ്‌മെന്റുകൾ

**പ്രവർത്തനരീതിയുടെ ഉദാഹരണ രേഖാചിത്രം:** രണ്ട് പരിസ്ഥിതികളും, പങ്കിട്ട ട്രാഫിക്-റൂട്ടിംഗ് ലെയറും, താഴെയുള്ള രണ്ട് സ്ക്രിപ്റ്റുകളും നിങ്ങൾ തന്നെ നൽകണം. azd ട്രാഫിക് മാറ്റുകയോ റോൾബാക്കിന് തയ്യാറാണെന്ന് സ്വയം പരിശോധിക്കുകയോ ചെയ്യുന്നില്ല. ബ്ലൂ ടെസ്റ്റുകൾ വിജയിക്കുകയും റോൾബാക്ക് ആവശ്യമില്ലാതാകുകയും ചെയ്യുന്നതുവരെ ഗ്രീൻ നിലനിർത്തുക.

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

### കാനറി ഡിപ്ലോയ്‌മെന്റുകൾ
```bash
# Requires an existing Container App in multiple-revision mode and two
# ready revisions. Replace placeholders with actual revision names.
az containerapp ingress traffic set \
  --name "<app-name>" --resource-group "<rg-name>" \
  --revision-weight "<stable-revision>=90" "<canary-revision>=10"
```

ട്രാഫിക് വിഭജനം Container Apps കോൺഫിഗറേഷന്റെ ഭാഗമാണ് (Bicep അല്ലെങ്കിൽ Azure CLI), ഒരു `azure.yaml` `trafficSplit` പ്രോപ്പർട്ടിയല്ല. പ്രിവ്യൂ/പ്രൊവിഷനിംഗും തുടർന്നുള്ള ഡിപ്ലോയ്‌മെന്റുകളും നിങ്ങൾ തിരഞ്ഞെടുത്ത റിവിഷൻ മോഡും റൂട്ടിംഗ് നിയമങ്ങളും നിലനിർത്തണം.

### ഘട്ടംഘട്ടമായുള്ള ഡിപ്ലോയ്‌മെന്റുകൾ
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

## 🐳 കണ്ടെയ്‌നർ ഡിപ്ലോയ്‌മെന്റുകൾ

### Container App ഡിപ്ലോയ്‌മെന്റുകൾ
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

റൺടൈം രഹസ്യങ്ങൾ കോൺഫിഗർ ചെയ്യാൻ `configuration.secrets`/`secretRef` (അല്ലെങ്കിൽ Key Vault റഫറൻസുകൾ ഉപയോഗിക്കുക) സ്കെയിലിംഗ് കോൺഫിഗർ ചെയ്യാൻ `template.scale` Container App ഇൻഫ്രാസ്ട്രക്ചറിൽ. സേവന-തലത്തിലുള്ള `secrets` അല്ലെങ്കിൽ `scale` പ്രോപ്പർട്ടികൾ സൃഷ്ടിക്കരുത് `azure.yaml`.

### മൾട്ടി-സ്റ്റേജ് Dockerfile ഒപ്റ്റിമൈസേഷൻ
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

## ⚡ പ്രകടന ഒപ്റ്റിമൈസേഷൻ

### സേവന-നിർദ്ദിഷ്ട ഡിപ്ലോയ്‌മെന്റുകൾ
```bash
# Deploy a specific service for faster iteration
azd deploy web
azd deploy api

# Deploy all services
azd deploy
```

### ബിൽഡ് കാഷിംഗ്
```yaml
# azure.yaml fragment - assumes package.json has a build script
services:
  web:
    project: ./src/web
    language: js
    host: appservice
    dist: dist
```

സാധാരണ Node വർക്ക്ഫ്ലോ പാക്കേജ് സ്ക്രിപ്റ്റുകളാണ് ഉപയോഗിക്കുന്നത്; സേവന `prepackage` ഹുക്കുകൾക്ക് ആവശ്യമായ ഘട്ടങ്ങൾ ചേർക്കാം. Docker ലെയർ കാഷിംഗ് എന്നത് സേവന ബിൽഡ് കമാൻഡ് നിർവചിക്കുന്നതിൽനിന്ന് വേറിട്ടതാണ്.

### കാര്യക്ഷമമായ കോഡ് ഡിപ്ലോയ്‌മെന്റുകൾ
```bash
# Use azd deploy (not azd up) for code-only changes
# This skips infrastructure provisioning and is much faster
azd deploy

# Deploy specific service for fastest iteration
azd deploy api
```

## 🔍 ഡിപ്ലോയ്‌മെന്റ് നിരീക്ഷണം

### തത്സമയ ഡിപ്ലോയ്‌മെന്റ് നിരീക്ഷണം
```bash
# Monitor application in real-time
azd monitor --live

# View application logs
azd monitor --logs

# Check deployment status
azd show
```

### ഹെൽത്ത് ചെക്കുകൾ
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

നിങ്ങളുടെ ആപ്പ് ഇത് നടപ്പിലാക്കിയിരിക്കണം `/health`; azd ഇത് സ്വയം നൽകുന്നില്ല. പൊതുവായ `azure.yaml` `healthCheck` സേവന പ്രോപ്പർട്ടി ഇല്ല.

### ഡിപ്ലോയ്‌മെന്റിന് ശേഷമുള്ള പരിശോധന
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

## 🔐 സുരക്ഷാ പരിഗണനകൾ

### രഹസ്യങ്ങളുടെ മാനേജ്മെന്റ്
```bash
# Interactive Key Vault reference setup; requires appropriate vault permissions
azd env set-secret DATABASE_PASSWORD
azd env set-secret JWT_SECRET
azd env set-secret API_KEY
```

`azd env set ... --secret` അസാധുവാണ്. സാധാരണ പരിസ്ഥിതി മൂല്യങ്ങൾ പ്രാദേശികമായി പ്ലെയിൻ ടെക്സ്റ്റിലാണ്; വായനാ കമാൻഡുകൾ അവ മറയ്ക്കുമെന്ന് കരുതരുത്. മുകളിലെ കമാൻഡുകൾ Key Vault റഫറൻസുകൾ സംരക്ഷിക്കുന്നു, എന്നാൽ നിങ്ങളുടെ ഇൻഫ്രാസ്ട്രക്ചർ/ആപ്ലിക്കേഷൻ ഇപ്പോഴും രഹസ്യങ്ങൾ ഉപയോഗിക്കുകയും റൺടൈം ഐഡന്റിറ്റിക്ക് ആക്‌സസ് നൽകുകയും വേണം.

### നെറ്റ്‌വർക്ക് സുരക്ഷ
Bicep-ൽ നെറ്റ്‌വർക്ക് പാരാമീറ്ററുകൾ നിർവചിക്കുകയും ഉപയോഗിക്കുകയും ചെയ്യുക, അവ `infra/main.parameters.json`ൽ മാപ്പ് ചെയ്യുക. പൊതുവായ `infra.parameters` ഓവർലേ ഇല്ല `azure.yaml`ൽ. ഉദാഹരണ ഡോക്യുമെന്റേഷനിലെ ശ്രേണികളായ `203.0.113.0/24` യും `198.51.100.0/24` യഥാർത്ഥ ഓഫീസ്/VPN നെറ്റ്‌വർക്കുകളല്ല; അവയ്ക്ക് പകരം അംഗീകൃത നെറ്റ്‌വർക്ക് ശ്രേണികൾ ഉപയോഗിക്കുക.

### ഐഡന്റിറ്റിയും ആക്‌സസ് മാനേജ്മെന്റും
Container App-ന്റെ `identity` Bicep-ൽ പ്രവർത്തനക്ഷമമാക്കി, വോൾട്ട് സ്കോപ്പിൽ ആവശ്യമായ Key Vault ഡാറ്റാ-പ്ലെയിൻ റോൾ നിയോഗിക്കുക. ആ വിഭവത്തിൽ പേരിട്ട Key Vault-അധിഷ്ഠിത രഹസ്യങ്ങളും റൺടൈം റഫറൻസുകളും കോൺഫിഗർ ചെയ്യുക; `identity` യും `keyVault` യും പൊതുവായ azd സേവന പ്രോപ്പർട്ടികളല്ല. കാണുക: [പ്രാമാണീകരണവും മാനേജ്ഡ് ഐഡന്റിറ്റിയും](../chapter-03-configuration/authsecurity.md).

## 🚨 റോൾബാക്ക് തന്ത്രങ്ങൾ

### ദ്രുത റോൾബാക്ക്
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

### ഇൻഫ്രാസ്ട്രക്ചർ റോൾബാക്ക്
```bash
# Preview infrastructure changes before applying
azd provision --preview

# For infrastructure rollback, use version control:
git revert HEAD  # Revert infrastructure changes
azd provision    # Apply previous infrastructure state
```

### ഡാറ്റാബേസ് മൈഗ്രേഷൻ റോൾബാക്ക്
```bash
#!/bin/bash
# scripts/rollback-database.sh

echo "Rolling back database migrations..."
npm run db:rollback

echo "Validating database state..."
npm run db:validate

echo "Database rollback completed"
```

## 📊 ഡിപ്ലോയ്‌മെന്റ് മെട്രിക്കുകൾ

### ഡിപ്ലോയ്‌മെന്റ് പ്രകടനം ട്രാക്ക് ചെയ്യുക
```bash
# View current deployment status
azd show

# Monitor application with Application Insights
azd monitor --overview

# View live metrics
azd monitor --live
```

### കസ്റ്റം മെട്രിക് ശേഖരണം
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

## 🎯 മികച്ച രീതികൾ

### 1. പരിസ്ഥിതികളുടെ ഏകീകൃതത
```bash
# Use consistent naming
azd env new dev-$(whoami)
azd env new staging-$(git rev-parse --short HEAD)
azd env new production-v1

# Maintain environment parity
./scripts/sync-environments.sh
```

### 2. ഇൻഫ്രാസ്ട്രക്ചർ പരിശോധന
```bash
# Preview infrastructure changes before deployment
azd provision --preview

# Use ARM/Bicep linting
az bicep lint --file infra/main.bicep

# Validate Bicep syntax
az bicep build --file infra/main.bicep
```

### 3. ടെസ്റ്റിംഗ് ഇന്റഗ്രേഷൻ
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

### 4. ഡോക്യുമെന്റേഷനും ലോഗിംഗും
```bash
# Document deployment procedures
echo "# Deployment Log - $(date)" >> DEPLOYMENT.md
echo "Environment: $(azd env get-value AZURE_ENV_NAME)" >> DEPLOYMENT.md
echo "Services deployed: $(azd show --output json | jq -r '.services | keys | join(", ")')" >> DEPLOYMENT.md
```

## അടുത്ത ഘട്ടങ്ങൾ

- [വിഭവങ്ങൾ പ്രൊവിഷൻ ചെയ്യൽ](provisioning.md) - ഇൻഫ്രാസ്ട്രക്ചർ മാനേജ്മെന്റ് വിശദമായി പഠിക്കുക
- [ഡിപ്ലോയ്‌മെന്റിന് മുമ്പുള്ള ആസൂത്രണം](../chapter-06-pre-deployment/capacity-planning.md) - നിങ്ങളുടെ ഡിപ്ലോയ്‌മെന്റ് തന്ത്രം ആസൂത്രണം ചെയ്യുക
- [സാധാരണ പ്രശ്നങ്ങൾ](../chapter-07-troubleshooting/common-issues.md) - ഡിപ്ലോയ്‌മെന്റ് പ്രശ്നങ്ങൾ പരിഹരിക്കുക
- [മികച്ച രീതികൾ](../chapter-07-troubleshooting/debugging.md) - പ്രൊഡക്ഷന് തയ്യാറായ ഡിപ്ലോയ്‌മെന്റ് തന്ത്രങ്ങൾ

## 🎯 പ്രായോഗിക ഡിപ്ലോയ്‌മെന്റ് അഭ്യാസങ്ങൾ

### അഭ്യാസം 1: ഇൻക്രിമെന്റൽ ഡിപ്ലോയ്‌മെന്റ് വർക്ക്ഫ്ലോ (20 മിനിറ്റ്)
**ലക്ഷ്യം**: പൂർണ്ണവും ഇൻക്രിമെന്റലുമായ ഡിപ്ലോയ്‌മെന്റുകൾ തമ്മിലുള്ള വ്യത്യാസം മനസ്സിലാക്കുക

**ആരംഭിക്കേണ്ടത്:** Bash, Node.js 22, Git, azd സൈൻ-ഇൻ, ഡിപ്ലോയ്‌മെന്റ് അനുമതികളുള്ള Azure സബ്‌സ്‌ക്രിപ്ഷൻ. പുതിയ ഡയറക്ടറിയിൽ പ്രവർത്തിപ്പിക്കുക; പണം ഈടാക്കുന്ന App Service/Cosmos DB വിഭവങ്ങൾ പ്രതീക്ഷിക്കുക. സമയദൈർഘ്യം പ്രദേശത്തെയും ടെംപ്ലേറ്റിനെയും ആശ്രയിച്ചിരിക്കുന്നു.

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

**വിജയ മാനദണ്ഡങ്ങൾ:**
- [ ] രണ്ട് കമാൻഡുകൾക്കും എടുത്ത സമയം രേഖപ്പെടുത്തുക (നിശ്ചിത ദൈർഘ്യം ഉറപ്പുനൽകാനാവില്ല)
- [ ] രണ്ട് കമാൻഡുകളും വിജയകരമായി പൂർത്തിയാകുന്നു
- [ ] API പ്രവർത്തനക്ഷമമായി തുടരുന്നു; കമന്റ് മാത്രം മാറ്റിയത് UI-യിൽ ദൃശ്യമാകുന്ന മാറ്റമല്ല
- [ ] ഇതിന് ശേഷം ഇൻഫ്രാസ്ട്രക്ചർ മാറ്റമില്ല `azd deploy`

**പഠനഫലം**: `azd deploy` ഇൻഫ്രാസ്ട്രക്ചർ പ്രൊവിഷനിംഗ് ഒഴിവാക്കുന്നു. നിശ്ചിത ശതമാനം വേഗവർധനയുണ്ടെന്ന് കരുതുന്നതിനുപകരം അളന്ന സമയങ്ങൾ താരതമ്യം ചെയ്യുക.

### അഭ്യാസം 2: കസ്റ്റം ഡിപ്ലോയ്‌മെന്റ് ഹുക്കുകൾ (30 മിനിറ്റ്)
**ലക്ഷ്യം**: ഡിപ്ലോയ്‌മെന്റിന് മുമ്പും ശേഷവുമുള്ള ഓട്ടോമേഷൻ നടപ്പിലാക്കുക

**ആരംഭിക്കേണ്ടത്:** മുകളിൽ ആരംഭിച്ച `deployment-practice` പ്രോജക്റ്റ്. അത് വൃത്തിയാക്കിയെങ്കിൽ, കോഡ് മാത്രം ഡിപ്ലോയ് ചെയ്യുന്നത് പരീക്ഷിക്കുന്നതിന് മുമ്പ് വീണ്ടും `azd up` പ്രവർത്തിപ്പിക്കുക. താഴെയുള്ള പരിശോധന നിലവിലുള്ള API ബിൽഡ് സ്ക്രിപ്റ്റാണ് ഉപയോഗിക്കുന്നത്; ഇല്ലാത്ത റൂട്ട് `test:unit` സ്ക്രിപ്റ്റല്ല. ടെംപ്ലേറ്റിലെ API ടെസ്റ്റുകൾക്ക് കോൺഫിഗർ ചെയ്ത ഡാറ്റാബേസ് ആക്‌സസ് ആവശ്യമാണ്; അവ ഒറ്റപ്പെട്ട യൂണിറ്റ് ടെസ്റ്റുകളല്ല.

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

**വിജയ മാനദണ്ഡങ്ങൾ:**
- [ ] പ്രീ-ഡിപ്ലോയ് സ്ക്രിപ്റ്റ് ഡിപ്ലോയ്‌മെന്റിന് മുമ്പ് പ്രവർത്തിക്കുന്നു
- [ ] ബിൽഡ് പരിശോധന പരാജയപ്പെട്ടാൽ ഡിപ്ലോയ്‌മെന്റ് നിർത്തുന്നു
- [ ] പോസ്റ്റ്-ഡിപ്ലോയ് സ്മോക്ക് ടെസ്റ്റ് ആരോഗ്യനില പരിശോധിക്കുന്നു
- [ ] ഹുക്കുകൾ ശരിയായ ക്രമത്തിൽ പ്രവർത്തിക്കുന്നു

### അഭ്യാസം 3: മൾട്ടി-എൻവയോൺമെന്റ് ഡിപ്ലോയ്‌മെന്റ് തന്ത്രം (45 മിനിറ്റ്)
**ലക്ഷ്യം**: ഘട്ടംഘട്ടമായുള്ള ഡിപ്ലോയ്‌മെന്റ് വർക്ക്ഫ്ലോ നടപ്പിലാക്കുക (dev → staging → production)

**തുടക്കാവസ്ഥ:** താഴെപ്പറയുന്നവയുള്ള അതേ ആരംഭിപ്പിച്ച todo പ്രോജക്റ്റ് `jq`. താഴെപ്പറയുന്ന പരിസ്ഥിതികൾ യഥാർത്ഥ സബ്‌സ്‌ക്രിപ്ഷൻ/ലൊക്കേഷൻ മൂല്യങ്ങൾ ഉപയോഗിച്ച് സൃഷ്ടിക്കുക (അല്ലെങ്കിൽ ഓരോന്നിലും `AZURE_SUBSCRIPTION_ID`/`AZURE_LOCATION` സജ്ജമാക്കുക) **മുമ്പ്** പ്രോംപ്റ്റില്ലാത്ത പ്രവൃത്തി ആരംഭിക്കുക. ഇല്ലാത്ത മൂല്യങ്ങൾ ഊഹിച്ചുപറയുന്നതിനുപകരം ഇത് ഉദ്ദേശ്യപൂർവ്വം പരാജയപ്പെടും. യഥാർത്ഥ പ്രൊഡക്ഷൻ സബ്‌സ്‌ക്രിപ്ഷനിലല്ല, താൽക്കാലിക പരിശീലന പരിസ്ഥിതികളിൽ മാത്രം ഇത് ഉപയോഗിക്കുക.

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

**വിജയ മാനദണ്ഡങ്ങൾ:**
- [ ] Dev പരിസ്ഥിതിയിൽ വിന്യാസം വിജയകരമായി പൂർത്തിയാകുന്നു
- [ ] Staging പരിസ്ഥിതിയിൽ വിന്യാസം വിജയകരമായി പൂർത്തിയാകുന്നു
- [ ] Production-നായി മാനുവൽ അംഗീകാരം ആവശ്യമാണ്
- [ ] എല്ലാ പരിസ്ഥിതികളിലും പ്രവർത്തനക്ഷമമായ ഹെൽത്ത് ചെക്കുകൾ ഉണ്ട്
- [ ] ആവശ്യമെങ്കിൽ പഴയ നിലയിലേക്ക് മടങ്ങാനാകും

### പരിശീലനം 4: റോൾബാക്ക് തന്ത്രം (25 മിനിറ്റ്)
**ലക്ഷ്യം**: Git ഉപയോഗിച്ച് വിന്യാസം റോൾബാക്ക് ചെയ്യുന്നത് നടപ്പാക്കി പരീക്ഷിക്കുക

**തുടക്കാവസ്ഥ:** അടിസ്ഥാന സോഴ്‌സ് മുഴുവനും commit ചെയ്തതും, Git working tree ശുദ്ധമായതും, ക്രമീകരിച്ച താൽക്കാലിക പരിസ്ഥിതിയുള്ളതുമായ todo ടെംപ്ലേറ്റിന്റെ ഒറ്റപ്പെട്ട പരിശീലന checkout. യഥാർത്ഥ പ്രൊഡക്ഷൻ പ്രോജക്റ്റിൽ ഒരിക്കലും മനഃപൂർവ്വം തകരാറുകൾ സൃഷ്ടിക്കരുത്. `APP_VERSION` താഴെയുള്ളത് രേഖാസൂക്ഷിപ്പിനുള്ളത് മാത്രമാണ്; ആപ്പുമായി വ്യക്തമായി ബന്ധിപ്പിച്ചില്ലെങ്കിൽ.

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

**വിജയ മാനദണ്ഡങ്ങൾ:**
- [ ] വിന്യാസത്തിലെ പരാജയങ്ങൾ കണ്ടെത്താനാകും
- [ ] റോൾബാക്ക് സ്ക്രിപ്റ്റ് സ്വയമേവ പ്രവർത്തിക്കുന്നു
- [ ] ആപ്ലിക്കേഷൻ പ്രവർത്തനക്ഷമമായ നിലയിലേക്ക് മടങ്ങുന്നു
- [ ] റോൾബാക്കിന് ശേഷം ഹെൽത്ത് ചെക്കുകൾ വിജയിക്കുന്നു

## 📊 വിന്യാസ മെട്രിക്കുകളുടെ നിരീക്ഷണം

### നിങ്ങളുടെ വിന്യാസ പ്രകടനം നിരീക്ഷിക്കുക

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

**നിങ്ങളുടെ മെട്രിക്കുകൾ വിശകലനം ചെയ്യുക:**
```bash
# View deployment history
cat deployment-metrics.csv

# Calculate average deployment time
awk -F',' '{sum+=$2; count++} END {print "Average: " sum/count "s"}' deployment-metrics.csv
```

## കൂടുതൽ വിഭവങ്ങൾ

- [Azure Developer CLI വിന്യാസ റഫറൻസ്](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [Azure App Service വിന്യാസം](https://learn.microsoft.com/en-us/azure/app-service/deploy-local-git)
- [Azure Container Apps വിന്യാസം](https://learn.microsoft.com/en-us/azure/container-apps/deploy-artifact)
- [Azure Functions വിന്യാസം](https://learn.microsoft.com/en-us/azure/azure-functions/functions-deployment-slots)

---

**നാവിഗേഷൻ**
- **മുൻ പാഠം**: [നിങ്ങളുടെ ആദ്യ പ്രോജക്റ്റ്](../chapter-01-foundation/first-project.md)
- **അടുത്ത പാഠം**: [വിഭവങ്ങൾ പ്രൊവിഷൻ ചെയ്യൽ](provisioning.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->