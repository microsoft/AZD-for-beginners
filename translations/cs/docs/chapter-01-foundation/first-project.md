# Váš první projekt – praktický kurz

**Navigace v kapitole:**
- **📚 Domovská stránka kurzu**: [AZD pro začátečníky](../../README.md)
- **📖 Aktuální kapitola**: Kapitola 1 – Základy a rychlý start
- **⬅️ Předchozí**: [Instalace a nastavení](installation.md)
- **➡️ Další**: [Použijte vlastní aplikaci](bring-your-own-app.md)
- **🚀 Další kapitola**: [Kapitola 2: Vývoj s AI na prvním místě](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Úvod

Vítejte u svého prvního projektu Azure Developer CLI! Nasadíte aplikaci pro správu úkolů s frontendem v Reactu, rozhraním API v Node.js a Azure Cosmos DB. Šablona si zachovává historický název `todo-nodejs-mongo`; její současná infrastruktura používá Cosmos DB for NoSQL, proto si prohlédněte stažený soubor README a `infra/` název nepoužívejte k odvozování rozhraní API databáze.

> Ověřeno podle `azd 1.37.2` a veřejné šablony v listopadu 2026. Níže uvedené příklady používají Bash; extrakce JSON navíc vyžaduje `jq`. Nasazení do Azure je zpoplatněné a během této kontroly nebylo provedeno.

> **Upozornění k archivované šabloně (2026-12-10):** Externí `todo-*` úložiště
> použitá v tomto historickém průvodci jsou nyní archivovaná. Kompatibilita jejich/běhového prostředí
> není ověřena aktuálními ukázkovými testy tohoto kurzu. Chcete-li provést
> první nasazení pomocí udržované ukázky, postupujte podle průvodce
> [místním rozhraním API Flask](../../examples/container-app/simple-flask-api/README.md).
> Níže uvedené starší příkazy šablony nepovažujte za aktuálně doporučený postup.

## Cíle výuky

Po dokončení tohoto kurzu budete umět:
- Zvládnout inicializaci projektu azd pomocí šablon
- Porozumět struktuře projektů Azure Developer CLI a konfiguračním souborům
- Provést úplné nasazení aplikace do Azure včetně zřízení infrastruktury
- Implementovat aktualizace aplikací a strategie opětovného nasazení
- Spravovat více prostředí pro vývoj a přípravu
- Používat postupy čištění prostředků a správy nákladů

## Výsledky výuky

Po dokončení budete umět:
- Samostatně inicializovat a konfigurovat projekty azd ze šablon
- Efektivně procházet a upravovat struktury projektů azd
- Nasazovat do Azure plnohodnotné aplikace pomocí jednotlivých příkazů
- Řešit běžné problémy s nasazením a ověřováním
- Spravovat více prostředí Azure pro různé fáze nasazení
- Implementovat pracovní postupy průběžného nasazování aktualizací aplikací

## Začínáme

### Kontrolní seznam předpokladů
- ✅ Je nainstalováno Azure Developer CLI ([Průvodce instalací](installation.md))
- ✅ Ověření AZD je dokončeno pomocí `azd auth login`
- ✅ Ve vašem systému je nainstalován Git
- ✅ Node.js 22 LTS (nebo podporovaná verze vyžadovaná staženou šablonou)
- ✅ Visual Studio Code (doporučeno)

Než budete pokračovat, spusťte z kořenového adresáře úložiště ověřovací nástroj nastavení:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Ověření nastavení
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Ověření volitelného ověření Azure CLI

```bash
az account show
```

### Kontrola verze Node.js
```bash
node --version
```

## Krok 1: Výběr a inicializace šablony

Začněme oblíbenou šablonou aplikace pro správu úkolů, která obsahuje frontend v Reactu a backendové rozhraní API v Node.js.

```bash
# Browse available templates
azd template list

# Initialize the todo app template
mkdir my-first-azd-app
cd my-first-azd-app
azd init --template todo-nodejs-mongo .

# Follow the prompts:
# - Enter an environment name: "dev"
# - Choose a subscription (if you have multiple)
# - Choose a region: "East US 2" (or your preferred region)
```

### Co se právě stalo?
- Kód šablony byl stažen do místního adresáře
- Byl vytvořen soubor `azure.yaml` s definicemi služeb
- Byl nastaven kód infrastruktury v adresáři `infra/` adresáři
- Byla vytvořena konfigurace prostředí

## Krok 2: Prozkoumání struktury projektu

Podívejme se, co pro nás azd vytvořilo:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Měli byste vidět:
```
my-first-azd-app/
├── .azure/
│   ├── config.json              # Selected local environment
│   └── dev/                     # Environment-specific files
├── .devcontainer/               # Development container config
├── .github/workflows/           # GitHub Actions CI/CD
├── .vscode/                     # VS Code settings
├── infra/                       # Infrastructure as code (Bicep)
│   ├── main.bicep              # Main infrastructure template
│   ├── main.parameters.json     # Parameters for deployment
│   └── app/                    # Application infrastructure modules
├── src/
│   ├── api/                    # Node.js backend API
│   │   ├── src/               # API source code
│   │   └── package.json       # Node.js dependencies
│   └── web/                   # React frontend
│       ├── src/               # React source code
│       └── package.json       # React dependencies
├── azure.yaml                  # azd project configuration
└── README.md                   # Project documentation
```

### Klíčové soubory, kterým je třeba porozumět

**azure.yaml** – Srdce vašeho projektu azd:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** – Definice infrastruktury:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## Krok 3: Přizpůsobení projektu (Volitelné)

Před nasazením můžete aplikaci přizpůsobit:

### Úprava frontendu
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Proveďte jednoduchou změnu:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Konfigurace proměnných prostředí
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Tyto dvě vlastní hodnoty ukazují pouze místní ukládání. Standardní šablona nepoužívá `WEBSITE_TITLE` ani `API_VERSION`, takže aplikaci nemění. Výslovná úprava zdrojového kódu výše mění zobrazený název.

## Krok 4: Nasazení do Azure

A teď to nejzajímavější – nasaďte vše do Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Co se děje během nasazování?

Pracovní postup zřizuje infrastrukturu a připravuje balíčky/nasazuje kód. Přesné pořadí lze upravit pomocí `workflows.up` v `azure.yaml`; tato šablona určuje nejprve zřízení a poté nasazení. Nepředpokládejte, že všechny šablony mají stejné univerzální pořadí fází.

### Očekávaný výstup
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## Krok 5: Testování aplikace

### Přístup k aplikaci
Klikněte na adresu URL uvedenou ve výstupu nasazení nebo ji kdykoli získejte příkazem:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Testování aplikace Todo
1. **Přidání úkolu** – Klikněte na „Add Todo“ a zadejte úkol
2. **Označení jako dokončené** – Zaškrtněte dokončené úkoly
3. **Odstranění položek** – Odeberte úkoly, které už nepotřebujete

### Monitorování aplikace
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Ověřte nasazení

Než budete pokračovat, projděte tento krátký kontrolní seznam a ověřte, že vše skutečně funguje – nepředpokládejte, že „nasazení proběhlo úspěšně“ znamená „aplikace funguje“:

```bash
# 1. Confirm the endpoint exists and is reachable
azd show

# 2. Smoke-test the endpoint (expects HTTP 200)
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
curl --fail --show-error --location "$WEB_URL"

# 3. Test the API's actual list route (the template has no /health route)
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail --show-error "$API_URL/lists"
```

**Nasazení je ověřeno, když:**
- ✅ `azd show` zobrazí dosažitelnou adresu URL koncového bodu
- ✅ Adresa URL se v prohlížeči otevře bez chyb
- ✅ Klíčové funkce fungují (přidání/dokončení/odstranění úkolu)
- ✅ `azd monitor --logs` zobrazuje příchozí požadavky bez neočekávaných chyb

Pokud některá kontrola selže, přejděte na [Kapitola 7: Řešení problémů](../chapter-07-troubleshooting/README.md).

## Krok 6: Provedení změn a opětovné nasazení

Proveďme změnu a podívejme se, jak snadno lze aplikaci aktualizovat:

### Úprava rozhraní API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Přidejte vlastní hlavičku odpovědi:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Nasazení pouze změn kódu
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## Krok 7: Správa více prostředí

Vytvořte přípravné prostředí a otestujte změny před produkčním nasazením:

```bash
# Create a new staging environment
azd env new staging

# Deploy to staging
azd up

# Switch back to dev environment
azd env select dev

# List all environments
azd env list
```

### Porovnání prostředí
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## Krok 8: Vyčištění prostředků

Až skončíte s experimentováním, proveďte vyčištění, abyste předešli průběžným poplatkům:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Klasická aplikace vs. aplikace s AI: stejný pracovní postup

Právě jste nasadili tradiční webovou aplikaci. Co kdybyste ale chtěli nasadit aplikaci využívající AI – například chatovací aplikaci založenou na modelech Microsoft Foundry?

Dobrá zpráva: **pracovní postup je totožný.**

| Krok | Klasická aplikace Todo | Chatovací aplikace s AI |
|------|-----------------|-------------|
| Inicializace (prázdný adresář) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Ověření | `azd auth login` | `azd auth login` |
| Nasazení | `azd up` | `azd up` |
| Monitorování | `azd monitor` | `azd monitor` |
| Vyčištění | `azd down --force --purge` | `azd down --force --purge` |

Příkazy životního cyklu jsou stejné, ale předpoklady se liší. Šablona AI může vyžadovat přístup k modelu, kvótu pro danou oblast, příjem dat a další konfiguraci. Před nasazením si přečtěte její README; `azd up` nemůže zajistit chybějící oprávnění ani kvótu.

To je základní princip azd: **jeden pracovní postup pro libovolnou úlohu.** Dovednosti, které jste si v tomto kurzu procvičili – inicializace, nasazování, monitorování, opětovné nasazování a čištění – platí stejně i pro aplikace a agenty AI.

---

## Co jste se naučili

Gratulujeme! Úspěšně jste:
- ✅ Inicializovali projekt azd ze šablony
- ✅ Prozkoumali strukturu projektu a klíčové soubory
- ✅ Nasadili do Azure plnohodnotnou aplikaci
- ✅ Provedli změny kódu a aplikaci znovu nasadili
- ✅ Spravovali více prostředí
- ✅ Vyčistili prostředky

## 🎯 Cvičení k ověření dovedností

### Cvičení 1: Nasazení jiné šablony (15 minut)
**Cíl**: Prokázat zvládnutí příkazů azd init a pracovního postupu nasazení

```bash
# Try Python + MongoDB stack
mkdir todo-python && cd todo-python
azd init --template todo-python-mongo .
azd up

# Verify deployment
azd show
curl --fail "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Clean up
azd down --force --purge
```

**Kritéria úspěchu:**
- [ ] Aplikace se nasadí bez chyb
- [ ] K adrese URL aplikace lze přistoupit v prohlížeči
- [ ] Aplikace funguje správně (přidání/odebrání úkolů)
- [ ] Všechny prostředky byly úspěšně vyčištěny

### Cvičení 2: Přizpůsobení konfigurace (20 minut)
**Cíl**: Procvičit ukládání místních hodnot prostředí a nezaměňovat je za konfiguraci běhového prostředí

```bash
# Return to your original my-first-azd-app directory first

# Create custom environment
azd env new custom-config

# Set custom variables
azd env set APP_TITLE "My Custom Todo App"
azd env set API_VERSION "2.0.0"
azd env set ENABLE_DEBUG "true"

# Verify variables
azd env get-values | grep APP_TITLE

# Check one value exactly; expected: My Custom Todo App
azd env get-value APP_TITLE
```

**Kritéria úspěchu:**
- [ ] Vlastní prostředí bylo úspěšně vytvořeno
- [ ] Proměnné prostředí jsou nastavené a lze je načíst
- [ ] `azd env get-value APP_TITLE` vypíše `My Custom Todo App`
- [ ] Dokážete vysvětlit, proč tyto hodnoty nezmění standardní aplikaci, pokud je nepoužívá kód/nebo infrastruktura

### Cvičení 3: Pracovní postup s více prostředími (25 minut)
**Cíl**: Zvládnout správu prostředí a strategie nasazení

```bash
# Create dev environment
azd env new dev-$(whoami)
azd env set ENVIRONMENT_TYPE dev
azd env set LOG_LEVEL debug
azd up

# Note dev URL
DEV_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Dev: $DEV_URL"

# Create staging environment
azd env new staging-$(whoami)
azd env set ENVIRONMENT_TYPE staging
azd env set LOG_LEVEL info
azd up

# Note staging URL
STAGING_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Staging: $STAGING_URL"

# Compare environments
azd env list

# Test both environments
curl --fail "$DEV_URL"
curl --fail "$STAGING_URL"

# Clean up both
azd env select dev-$(whoami) && azd down --force --purge
azd env select staging-$(whoami) && azd down --force --purge
```

**Kritéria úspěchu:**
- [ ] Byla vytvořena dvě prostředí s různými konfiguracemi
- [ ] Obě prostředí byla úspěšně nasazena
- [ ] Lze přepínat mezi prostředími pomocí `azd env select`
- [ ] Proměnné prostředí se v jednotlivých prostředích liší
- [ ] Obě prostředí byla úspěšně vyčištěna

## 📊 Váš pokrok

**Věnovaný čas**: ~60–90 minut  
**Získané dovednosti**:
- ✅ Inicializace projektů ze šablon
- ✅ Zřizování prostředků Azure
- ✅ Pracovní postupy nasazování aplikací
- ✅ Správa prostředí
- ✅ Správa konfigurace
- ✅ Čištění prostředků a správa nákladů

**Další úroveň**: Jste připraveni na [Průvodce konfigurací](../chapter-03-configuration/configuration.md) a seznámení s pokročilými vzory konfigurace!

## Řešení běžných problémů

### Chyby ověřování
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Selhání nasazení
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Konflikty názvů prostředků
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Porty/Problémy se sítí
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Další kroky

Po dokončení prvního projektu si prohlédněte tato pokročilá témata:

### 1. Přizpůsobení infrastruktury
- [Infrastruktura jako kód](../chapter-04-infrastructure/provisioning.md)
- [Přidání infrastruktury databáze](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. Nastavení CI/CD
- [Průvodce nasazením](../chapter-04-infrastructure/deployment-guide.md) – Kompletní pracovní postupy CI/CD
- [Dokumentace Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) – Konfigurace kanálu

### 3. Osvědčené postupy pro produkční prostředí
- [Průvodce nasazením](../chapter-04-infrastructure/deployment-guide.md) – Zabezpečení, výkon a monitorování

### 4. Prozkoumání dalších šablon
```bash
# Browse templates by category
azd template list --filter web
azd template list --filter api
azd template list --filter database

# Try different technology stacks
# Choose ONE in a new empty directory, not all three in the same project
azd init --template todo-python-mongo .
# azd init --template todo-csharp-sql .
# azd init --template todo-java-mongo .
```

## Další zdroje

### Výukové materiály
- [Dokumentace Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Centrum architektury Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Rámec Azure Well-Architected](https://learn.microsoft.com/en-us/azure/well-architected/)

### Komunita a podpora
- [Azure Developer CLI na GitHubu](https://github.com/Azure/azure-dev)
- [Komunita vývojářů Azure](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow – azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Šablony a příklady
- [Oficiální galerie šablon](https://azure.github.io/awesome-azd/)
- [Příspěvky komunity se šablonami](https://github.com/Azure/awesome-azd)
- [Zdrojový kód šablony Todo](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Gratulujeme k dokončení prvního projektu azd!** Nyní jste připraveni s jistotou vytvářet a nasazovat úžasné aplikace v Azure.

---

**Navigace v kapitole:**
- **📚 Domovská stránka kurzu**: [AZD pro začátečníky](../../README.md)
- **📖 Aktuální kapitola**: Kapitola 1 – Základy a rychlý start
- **⬅️ Předchozí**: [Instalace a nastavení](installation.md)
- **➡️ Další**: [Použijte vlastní aplikaci](bring-your-own-app.md)
- **🚀 Další kapitola**: [Kapitola 2: Vývoj s AI na prvním místě](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->