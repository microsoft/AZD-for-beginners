# ನಿಮ್ಮ ಮೊದಲ ಪ್ರಾಜೆಕ್ಟ್ - ಪ್ರಾಯೋಗಿಕ ಟ್ಯುಟೋರಿಯಲ್

**ಅಧ್ಯಾಯ ನ್ಯಾವಿಗೇಶನ್:**
- **📚 ಕೋರ್ಸ್ ಮುಖಪುಟ**: [AZD For Beginners](../../README.md)
- **📖 ಪ್ರಸ್ತುತ ಅಧ್ಯಾಯ**: ಅಧ್ಯಾಯ 1 - ಅಡಿಪಾಯ ಮತ್ತು ತ್ವರಿತ ಆರಂಭ
- **⬅️ ಹಿಂದಿನದು**: [ಸ್ಥಾಪನೆ ಮತ್ತು ಸೆಟಪ್](installation.md)
- **➡️ ಮುಂದಿನದು**: [ನಿಮ್ಮದೇ ಆ್ಯಪ್ ಬಳಸಿ](bring-your-own-app.md)
- **🚀 ಮುಂದಿನ ಅಧ್ಯಾಯ**: [ಅಧ್ಯಾಯ 2: AI-ಮೊದಲ ಅಭಿವೃದ್ಧಿ](../chapter-02-ai-development/microsoft-foundry-integration.md)

## ಪರಿಚಯ

ನಿಮ್ಮ ಮೊದಲ Azure Developer CLI ಪ್ರಾಜೆಕ್ಟ್‌ಗೆ ಸುಸ್ವಾಗತ! React ಫ್ರಂಟ್‌ಎಂಡ್, Node.js API ಮತ್ತು Azure Cosmos DB ಹೊಂದಿರುವ ಟುಡೂ ಆ್ಯಪ್ ಅನ್ನು ನೀವು ನಿಯೋಜಿಸಲಿದ್ದೀರಿ. ಈ ಟೆಂಪ್ಲೇಟ್ ತನ್ನ ಐತಿಹಾಸಿಕ ಹೆಸರನ್ನು ಉಳಿಸಿಕೊಂಡಿದೆ `todo-nodejs-mongo`; ಇದರ ಪ್ರಸ್ತುತ ಮೂಲಸೌಕರ್ಯವು NoSQL ಗಾಗಿ Cosmos DB ಬಳಸುತ್ತದೆ. ಆದ್ದರಿಂದ ಡೌನ್‌ಲೋಡ್ ಮಾಡಿದ README ಪರಿಶೀಲಿಸಿ ಮತ್ತು `infra/` ಹೆಸರನ್ನು ಆಧರಿಸಿ ಡೇಟಾಬೇಸ್ API ಅನ್ನು ಊಹಿಸಬೇಡಿ.

> ಇದರೊಂದಿಗೆ ಪರಿಶೀಲಿಸಲಾಗಿದೆ `azd 1.37.2` ಮತ್ತು ಸಾರ್ವಜನಿಕ ಟೆಂಪ್ಲೇಟ್ ಅನ್ನು ನವೆಂಬರ್ 2026ರಲ್ಲಿ. ಕೆಳಗಿನ ಉದಾಹರಣೆಗಳು Bash ಬಳಸುತ್ತವೆ; JSON ಅನ್ನು ಹೊರತೆಗೆಯಲು ಸಹ `jq`ಅಗತ್ಯವಿದೆ. Azure ನಿಯೋಜನೆಗಳಿಗೆ ಶುಲ್ಕ ವಿಧಿಸಲಾಗುತ್ತದೆ ಮತ್ತು ಈ ಪರಿಶೀಲನೆಯ ಸಂದರ್ಭದಲ್ಲಿ ಅವುಗಳನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸಿಲ್ಲ.

> **ಆರ್ಕೈವ್ ಮಾಡಲಾದ ಟೆಂಪ್ಲೇಟ್ ಸೂಚನೆ (2026-12-10):** ಬಾಹ್ಯ `todo-*` ರೆಪೊಸಿಟರಿಗಳು
> ಈ ಐತಿಹಾಸಿಕ ಮಾರ್ಗದರ್ಶಿಯಲ್ಲಿ ಬಳಸಿದವು ಈಗ ಆರ್ಕೈವ್ ಆಗಿವೆ. ಅವುಗಳ ಅವಲಂಬನೆಗಳ/ರನ್‌ಟೈಮ್
> ಹೊಂದಾಣಿಕೆಯನ್ನು ಈ ಕೋರ್ಸ್‌ನ ಪ್ರಸ್ತುತ ಮಾದರಿ ಪರೀಕ್ಷೆಗಳು ಪರಿಶೀಲಿಸಿಲ್ಲ. ನಿರ್ವಹಣೆಯಲ್ಲಿರುವ
> ಮೊದಲ ನಿಯೋಜನೆಗಾಗಿ, ಇದನ್ನು ಅನುಸರಿಸಿ
> [ಸ್ಥಳೀಯ Flask API ಮಾರ್ಗದರ್ಶಿ](../../examples/container-app/simple-flask-api/README.md).
> ಕೆಳಗಿನ ಹಳೆಯ ಟೆಂಪ್ಲೇಟ್ ಆಜ್ಞೆಗಳನ್ನು ಪ್ರಸ್ತುತ ಶಿಫಾರಸು ಮಾಡಿದ ಮಾರ್ಗವೆಂದು ಪರಿಗಣಿಸಬೇಡಿ.

## ಕಲಿಕೆಯ ಗುರಿಗಳು

ಈ ಟ್ಯುಟೋರಿಯಲ್ ಪೂರ್ಣಗೊಳಿಸುವ ಮೂಲಕ, ನೀವು:
- ಟೆಂಪ್ಲೇಟ್‌ಗಳನ್ನು ಬಳಸಿಕೊಂಡು azd ಪ್ರಾಜೆಕ್ಟ್ ಪ್ರಾರಂಭಿಸುವ ಕಾರ್ಯವಿಧಾನವನ್ನು ಕರಗತ ಮಾಡಿಕೊಳ್ಳುವಿರಿ
- Azure Developer CLI ಪ್ರಾಜೆಕ್ಟ್ ರಚನೆ ಮತ್ತು ಸಂರಚನಾ ಫೈಲ್‌ಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವಿರಿ
- ಮೂಲಸೌಕರ್ಯ ಒದಗಿಸುವಿಕೆಯೊಂದಿಗೆ ಪೂರ್ಣ ಆ್ಯಪ್ ನಿಯೋಜನೆಯನ್ನು ನಿರ್ವಹಿಸುವಿರಿ
- ಆ್ಯಪ್ ನವೀಕರಣ ಮತ್ತು ಮರುನಿಯೋಜನೆ ತಂತ್ರಗಳನ್ನು ಅನುಷ್ಠಾನಗೊಳಿಸುವಿರಿ
- ಅಭಿವೃದ್ಧಿ ಮತ್ತು ಸ್ಟೇಜಿಂಗ್‌ಗಾಗಿ ಹಲವು ಪರಿಸರಗಳನ್ನು ನಿರ್ವಹಿಸುವಿರಿ
- ಸಂಪನ್ಮೂಲ ಸ್ವಚ್ಛಗೊಳಿಸುವಿಕೆ ಮತ್ತು ವೆಚ್ಚ ನಿರ್ವಹಣೆಯ ಅಭ್ಯಾಸಗಳನ್ನು ಅನ್ವಯಿಸುವಿರಿ

## ಕಲಿಕೆಯ ಫಲಿತಾಂಶಗಳು

ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನಿಮಗೆ ಇವುಗಳನ್ನು ಮಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ:
- ಟೆಂಪ್ಲೇಟ್‌ಗಳಿಂದ ಸ್ವತಂತ್ರವಾಗಿ azd ಪ್ರಾಜೆಕ್ಟ್‌ಗಳನ್ನು ಪ್ರಾರಂಭಿಸಿ ಸಂರಚಿಸುವುದು
- azd ಪ್ರಾಜೆಕ್ಟ್ ರಚನೆಗಳನ್ನು ಪರಿಣಾಮಕಾರಿಯಾಗಿ ಪರಿಶೀಲಿಸಿ ಮಾರ್ಪಡಿಸುವುದು
- ಒಂದೇ ಆಜ್ಞೆಗಳನ್ನು ಬಳಸಿ ಪೂರ್ಣ-ಸ್ಟ್ಯಾಕ್ ಆ್ಯಪ್‌ಗಳನ್ನು Azureಗೆ ನಿಯೋಜಿಸುವುದು
- ಸಾಮಾನ್ಯ ನಿಯೋಜನೆ ಸಮಸ್ಯೆಗಳು ಮತ್ತು ದೃಢೀಕರಣ ಸಮಸ್ಯೆಗಳನ್ನು ಪರಿಹರಿಸುವುದು
- ವಿವಿಧ ನಿಯೋಜನೆ ಹಂತಗಳಿಗಾಗಿ ಹಲವು Azure ಪರಿಸರಗಳನ್ನು ನಿರ್ವಹಿಸುವುದು
- ಆ್ಯಪ್ ನವೀಕರಣಗಳಿಗಾಗಿ ನಿರಂತರ ನಿಯೋಜನೆ ಕಾರ್ಯವಿಧಾನಗಳನ್ನು ಅನುಷ್ಠಾನಗೊಳಿಸುವುದು

## ಪ್ರಾರಂಭಿಸುವುದು

### ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳ ಪರಿಶೀಲನಾಪಟ್ಟಿ
- ✅ Azure Developer CLI ಸ್ಥಾಪಿಸಲಾಗಿದೆ ([ಸ್ಥಾಪನೆ ಮಾರ್ಗದರ್ಶಿ](installation.md))
- ✅ ಇದರೊಂದಿಗೆ AZD ದೃಢೀಕರಣ ಪೂರ್ಣಗೊಂಡಿದೆ `azd auth login`
- ✅ ನಿಮ್ಮ ಸಿಸ್ಟಂನಲ್ಲಿ Git ಸ್ಥಾಪಿಸಲಾಗಿದೆ
- ✅ Node.js 22 LTS (ಅಥವಾ ಡೌನ್‌ಲೋಡ್ ಮಾಡಿದ ಟೆಂಪ್ಲೇಟ್‌ಗೆ ಅಗತ್ಯವಿರುವ ಬೆಂಬಲಿತ ಆವೃತ್ತಿ)
- ✅ Visual Studio Code (ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ)

ಮುಂದುವರಿಯುವ ಮೊದಲು, ರೆಪೊಸಿಟರಿಯ ಮೂಲ ಡೈರೆಕ್ಟರಿಯಿಂದ ಸೆಟಪ್ ಪರಿಶೀಲಕವನ್ನು ಚಲಾಯಿಸಿ:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### ನಿಮ್ಮ ಸೆಟಪ್ ಪರಿಶೀಲಿಸಿ
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### ಐಚ್ಛಿಕ Azure CLI ದೃಢೀಕರಣವನ್ನು ಪರಿಶೀಲಿಸಿ

```bash
az account show
```

### Node.js ಆವೃತ್ತಿಯನ್ನು ಪರಿಶೀಲಿಸಿ
```bash
node --version
```

## ಹಂತ 1: ಟೆಂಪ್ಲೇಟ್ ಆಯ್ಕೆಮಾಡಿ ಮತ್ತು ಪ್ರಾರಂಭಿಸಿ

React ಫ್ರಂಟ್‌ಎಂಡ್ ಮತ್ತು Node.js API ಬ್ಯಾಕೆಂಡ್ ಒಳಗೊಂಡ ಜನಪ್ರಿಯ ಟುಡೂ ಆ್ಯಪ್ ಟೆಂಪ್ಲೇಟ್‌ನಿಂದ ಪ್ರಾರಂಭಿಸೋಣ.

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

### ಈಗ ಏನಾಯಿತು?
- ಟೆಂಪ್ಲೇಟ್ ಕೋಡ್ ಅನ್ನು ನಿಮ್ಮ ಸ್ಥಳೀಯ ಡೈರೆಕ್ಟರಿಗೆ ಡೌನ್‌ಲೋಡ್ ಮಾಡಲಾಗಿದೆ
- ಸೇವೆಗಳ ವ್ಯಾಖ್ಯಾನಗಳಿರುವ `azure.yaml` ಫೈಲ್ ರಚಿಸಲಾಗಿದೆ
- ಇದರಲ್ಲಿನ ಮೂಲಸೌಕರ್ಯ ಕೋಡ್ ಹೊಂದಿಸಲಾಗಿದೆ `infra/` ಡೈರೆಕ್ಟರಿ
- ಪರಿಸರ ಸಂರಚನೆಯನ್ನು ರಚಿಸಲಾಗಿದೆ

## ಹಂತ 2: ಪ್ರಾಜೆಕ್ಟ್ ರಚನೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

azd ನಮಗಾಗಿ ಏನನ್ನು ರಚಿಸಿದೆ ಎಂದು ಪರಿಶೀಲಿಸೋಣ:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

ನಿಮಗೆ ಇವು ಕಾಣಬೇಕು:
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

### ತಿಳಿದುಕೊಳ್ಳಬೇಕಾದ ಮುಖ್ಯ ಫೈಲ್‌ಗಳು

**azure.yaml** - ನಿಮ್ಮ azd ಪ್ರಾಜೆಕ್ಟ್‌ನ ಹೃದಯಭಾಗ:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - ಮೂಲಸೌಕರ್ಯದ ವ್ಯಾಖ್ಯಾನ:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## ಹಂತ 3: ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್ ಅನ್ನು ಕಸ್ಟಮೈಸ್ ಮಾಡಿ (ಐಚ್ಛಿಕ)

ನಿಯೋಜಿಸುವ ಮೊದಲು, ನೀವು ಆ್ಯಪ್ ಅನ್ನು ಕಸ್ಟಮೈಸ್ ಮಾಡಬಹುದು:

### ಫ್ರಂಟ್‌ಎಂಡ್ ಮಾರ್ಪಡಿಸಿ
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

ಸರಳ ಬದಲಾವಣೆ ಮಾಡಿ:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ಸಂರಚಿಸಿ
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

ಈ ಎರಡು ಕಸ್ಟಮ್ ಮೌಲ್ಯಗಳು ಸ್ಥಳೀಯ ಸಂಗ್ರಹಣೆಯನ್ನು ಮಾತ್ರ ತೋರಿಸುತ್ತವೆ. ಮೂಲ ಟೆಂಪ್ಲೇಟ್ ಇವುಗಳನ್ನು ಬಳಸುವುದಿಲ್ಲ `WEBSITE_TITLE` ಅಥವಾ `API_VERSION`, ಆದ್ದರಿಂದ ಅವು ಆ್ಯಪ್ ಅನ್ನು ಬದಲಾಯಿಸುವುದಿಲ್ಲ. ಮೇಲಿನ ಸ್ಪಷ್ಟವಾದ ಮೂಲ ಕೋಡ್ ಬದಲಾವಣೆಯು ಪ್ರದರ್ಶಿತ ಶೀರ್ಷಿಕೆಯನ್ನು ಬದಲಾಯಿಸುತ್ತದೆ.

## ಹಂತ 4: Azureಗೆ ನಿಯೋಜಿಸಿ

ಈಗ ರೋಚಕ ಭಾಗ - ಎಲ್ಲವನ್ನೂ Azureಗೆ ನಿಯೋಜಿಸುವುದು!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### ನಿಯೋಜನೆಯ ಸಮಯದಲ್ಲಿ ಏನಾಗುತ್ತದೆ?

ಕಾರ್ಯವಿಧಾನವು ಮೂಲಸೌಕರ್ಯವನ್ನು ಒದಗಿಸಿ, ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು/ಮಾಡಿ ಕೋಡ್ ಅನ್ನು ನಿಯೋಜಿಸುತ್ತದೆ. ನಿಖರ ಕ್ರಮವನ್ನು ಇದರಿಂದ ಕಸ್ಟಮೈಸ್ ಮಾಡಬಹುದು `workflows.up` ನಲ್ಲಿ `azure.yaml`; ಈ ಟೆಂಪ್ಲೇಟ್ ಮೊದಲು ಒದಗಿಸಿ ನಂತರ ನಿಯೋಜಿಸುತ್ತದೆ. ಪ್ರತಿಯೊಂದು ಟೆಂಪ್ಲೇಟ್‌ನಲ್ಲೂ ಒಂದೇ ಹಂತಗಳ ಕ್ರಮ ಇರುತ್ತದೆ ಎಂದು ಭಾವಿಸಬೇಡಿ.

### ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## ಹಂತ 5: ನಿಮ್ಮ ಆ್ಯಪ್ ಪರೀಕ್ಷಿಸಿ

### ನಿಮ್ಮ ಆ್ಯಪ್ ಪ್ರವೇಶಿಸಿ
ನಿಯೋಜನೆ ಔಟ್‌ಪುಟ್‌ನಲ್ಲಿ ನೀಡಿರುವ URL ಅನ್ನು ಕ್ಲಿಕ್ ಮಾಡಿ ಅಥವಾ ಯಾವಾಗ ಬೇಕಾದರೂ ಇದನ್ನು ಪಡೆಯಿರಿ:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### ಟುಡೂ ಆ್ಯಪ್ ಪರೀಕ್ಷಿಸಿ
1. **ಟುಡೂ ಐಟಂ ಸೇರಿಸಿ** - "Add Todo" ಕ್ಲಿಕ್ ಮಾಡಿ ಮತ್ತು ಕಾರ್ಯವನ್ನು ನಮೂದಿಸಿ
2. **ಪೂರ್ಣಗೊಂಡಿದೆ ಎಂದು ಗುರುತಿಸಿ** - ಪೂರ್ಣಗೊಂಡ ಐಟಂಗಳಿಗೆ ಗುರುತು ಹಾಕಿ
3. **ಐಟಂಗಳನ್ನು ಅಳಿಸಿ** - ಇನ್ನು ಅಗತ್ಯವಿಲ್ಲದ ಟುಡೂಗಳನ್ನು ತೆಗೆದುಹಾಕಿ

### ನಿಮ್ಮ ಆ್ಯಪ್ ಮೇಲ್ವಿಚಾರಣೆ ಮಾಡಿ
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ ನಿಮ್ಮ ನಿಯೋಜನೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

ಮುಂದುವರಿಯುವ ಮೊದಲು, ಎಲ್ಲವೂ ನಿಜವಾಗಿಯೂ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಿದೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಲು ಈ ತ್ವರಿತ ಪರಿಶೀಲನಾಪಟ್ಟಿಯನ್ನು ಬಳಸಿ—"ನಿಯೋಜನೆ ಯಶಸ್ವಿಯಾಯಿತು" ಎಂದರೆ "ಆ್ಯಪ್ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ" ಎಂದು ಊಹಿಸಬೇಡಿ:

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

**ಇವುಗಳಾದಾಗ ನಿಯೋಜನೆ ಪರಿಶೀಲಿತವಾಗುತ್ತದೆ:**
- ✅ `azd show` ತಲುಪಬಹುದಾದ ಎಂಡ್‌ಪಾಯಿಂಟ್ URL ಅನ್ನು ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ
- ✅ URL ದೋಷಗಳಿಲ್ಲದೆ ನಿಮ್ಮ ಬ್ರೌಸರ್‌ನಲ್ಲಿ ತೆರೆಯುತ್ತದೆ
- ✅ ಮುಖ್ಯ ವೈಶಿಷ್ಟ್ಯಗಳು ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ (ಸೇರಿಸುವುದು/ಪೂರ್ಣಗೊಳಿಸುವುದು/ಟುಡೂ ಅಳಿಸುವುದು)
- ✅ `azd monitor --logs` ಯಾವುದೇ ಅನಿರೀಕ್ಷಿತ ದೋಷಗಳಿಲ್ಲದೆ ವಿನಂತಿಗಳು ಬರುತ್ತಿರುವುದನ್ನು ತೋರಿಸುತ್ತದೆ

ಯಾವುದೇ ಪರಿಶೀಲನೆ ವಿಫಲವಾದರೆ, ಇಲ್ಲಿಗೆ ಹೋಗಿ [ಅಧ್ಯಾಯ 7: ಸಮಸ್ಯೆ ಪರಿಹಾರ](../chapter-07-troubleshooting/README.md).

## ಹಂತ 6: ಬದಲಾವಣೆ ಮಾಡಿ ಮರುನಿಯೋಜಿಸಿ

ಬದಲಾವಣೆ ಮಾಡಿ ನವೀಕರಿಸುವುದು ಎಷ್ಟು ಸುಲಭವೆಂದು ನೋಡೋಣ:

### API ಮಾರ್ಪಡಿಸಿ
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

ಕಸ್ಟಮ್ ಪ್ರತಿಕ್ರಿಯೆ ಹೆಡರ್ ಸೇರಿಸಿ:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### ಕೋಡ್ ಬದಲಾವಣೆಗಳನ್ನು ಮಾತ್ರ ನಿಯೋಜಿಸಿ
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## ಹಂತ 7: ಹಲವು ಪರಿಸರಗಳನ್ನು ನಿರ್ವಹಿಸಿ

ಉತ್ಪಾದನೆಗೆ ಮುನ್ನ ಬದಲಾವಣೆಗಳನ್ನು ಪರೀಕ್ಷಿಸಲು ಸ್ಟೇಜಿಂಗ್ ಪರಿಸರ ರಚಿಸಿ:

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

### ಪರಿಸರಗಳ ಹೋಲಿಕೆ
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## ಹಂತ 8: ಸಂಪನ್ಮೂಲಗಳನ್ನು ಸ್ವಚ್ಛಗೊಳಿಸಿ

ಪ್ರಯೋಗ ಮುಗಿದಾಗ, ನಿರಂತರ ಶುಲ್ಕಗಳನ್ನು ತಪ್ಪಿಸಲು ಸ್ವಚ್ಛಗೊಳಿಸಿ:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## ಸಾಂಪ್ರದಾಯಿಕ ಆ್ಯಪ್ ಮತ್ತು AI-ಚಾಲಿತ ಆ್ಯಪ್: ಒಂದೇ ಕಾರ್ಯವಿಧಾನ

ನೀವು ಈಗಷ್ಟೇ ಸಾಂಪ್ರದಾಯಿಕ ವೆಬ್ ಆ್ಯಪ್ ಅನ್ನು ನಿಯೋಜಿಸಿದ್ದೀರಿ. ಆದರೆ ಅದರ ಬದಲು Microsoft Foundry Models ಆಧಾರಿತ ಚಾಟ್ ಆ್ಯಪ್‌ನಂತಹ AI-ಚಾಲಿತ ಆ್ಯಪ್ ಅನ್ನು ನಿಯೋಜಿಸಲು ಬಯಸಿದರೆ ಏನು?

ಒಳ್ಳೆಯ ಸುದ್ದಿ: **ಕಾರ್ಯವಿಧಾನ ಒಂದೇ ಆಗಿರುತ್ತದೆ.**

| ಹಂತ | ಸಾಂಪ್ರದಾಯಿಕ ಟುಡೂ ಆ್ಯಪ್ | AI ಚಾಟ್ ಆ್ಯಪ್ |
|------|-----------------|-------------|
| ಪ್ರಾರಂಭಿಸಿ (ಖಾಲಿ ಡೈರೆಕ್ಟರಿ) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| ದೃಢೀಕರಿಸಿ | `azd auth login` | `azd auth login` |
| ನಿಯೋಜಿಸಿ | `azd up` | `azd up` |
| ಮೇಲ್ವಿಚಾರಣೆ ಮಾಡಿ | `azd monitor` | `azd monitor` |
| ಸ್ವಚ್ಛಗೊಳಿಸಿ | `azd down --force --purge` | `azd down --force --purge` |

ಜೀವನಚಕ್ರದ ಆಜ್ಞೆಗಳು ಒಂದೇ ಆಗಿದ್ದರೂ, ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು ಭಿನ್ನವಾಗಿರುತ್ತವೆ. AI ಟೆಂಪ್ಲೇಟ್‌ಗೆ ಮಾದರಿ ಪ್ರವೇಶ, ಪ್ರಾದೇಶಿಕ ಕೋಟಾ, ಡೇಟಾ ಒಳಸೇರಿಸುವಿಕೆ ಮತ್ತು ಹೆಚ್ಚುವರಿ ಸಂರಚನೆ ಬೇಕಾಗಬಹುದು. ನಿಯೋಜಿಸುವ ಮೊದಲು ಅದರ README ಓದಿ; `azd up` ಕಾಣೆಯಾದ ಅನುಮತಿಗಳನ್ನು ಅಥವಾ ಕೋಟಾವನ್ನು ಒದಗಿಸಲು ಸಾಧ್ಯವಿಲ್ಲ.

ಇದೇ azd ನ ಮೂಲ ತತ್ವ: **ಒಂದೇ ಕಾರ್ಯವಿಧಾನ, ಯಾವುದೇ ಕೆಲಸದಭಾರ.** ಈ ಟ್ಯುಟೋರಿಯಲ್‌ನಲ್ಲಿ ನೀವು ಅಭ್ಯಾಸ ಮಾಡಿದ ಕೌಶಲ್ಯಗಳಾದ ಪ್ರಾರಂಭಿಸುವುದು, ನಿಯೋಜಿಸುವುದು, ಮೇಲ್ವಿಚಾರಣೆ ಮಾಡುವುದು, ಮರುನಿಯೋಜಿಸುವುದು ಮತ್ತು ಸ್ವಚ್ಛಗೊಳಿಸುವುದು—AI ಆ್ಯಪ್‌ಗಳು ಮತ್ತು ಏಜೆಂಟ್‌ಗಳಿಗೂ ಸಮಾನವಾಗಿ ಅನ್ವಯಿಸುತ್ತವೆ.

---

## ನೀವು ಕಲಿತದ್ದು

ಅಭಿನಂದನೆಗಳು! ನೀವು ಯಶಸ್ವಿಯಾಗಿ:
- ✅ ಟೆಂಪ್ಲೇಟ್‌ನಿಂದ azd ಪ್ರಾಜೆಕ್ಟ್ ಪ್ರಾರಂಭಿಸಿದ್ದೀರಿ
- ✅ ಪ್ರಾಜೆಕ್ಟ್ ರಚನೆ ಮತ್ತು ಮುಖ್ಯ ಫೈಲ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿದ್ದೀರಿ
- ✅ Azureಗೆ ಪೂರ್ಣ-ಸ್ಟ್ಯಾಕ್ ಆ್ಯಪ್ ನಿಯೋಜಿಸಿದ್ದೀರಿ
- ✅ ಕೋಡ್ ಬದಲಾವಣೆ ಮಾಡಿ ಮರುನಿಯೋಜಿಸಿದ್ದೀರಿ
- ✅ ಹಲವು ಪರಿಸರಗಳನ್ನು ನಿರ್ವಹಿಸಿದ್ದೀರಿ
- ✅ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಸ್ವಚ್ಛಗೊಳಿಸಿದ್ದೀರಿ

## 🎯 ಕೌಶಲ್ಯ ಪರಿಶೀಲನಾ ಅಭ್ಯಾಸಗಳು

### ಅಭ್ಯಾಸ 1: ಬೇರೆ ಟೆಂಪ್ಲೇಟ್ ನಿಯೋಜಿಸಿ (15 ನಿಮಿಷಗಳು)
**ಗುರಿ**: azd init ಮತ್ತು ನಿಯೋಜನೆ ಕಾರ್ಯವಿಧಾನದ ಪಾಂಡಿತ್ಯವನ್ನು ಪ್ರದರ್ಶಿಸಿ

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

**ಯಶಸ್ಸಿನ ಮಾನದಂಡಗಳು:**
- [ ] ಆ್ಯಪ್ ದೋಷಗಳಿಲ್ಲದೆ ನಿಯೋಜನೆಯಾಗುತ್ತದೆ
- [ ] ಬ್ರೌಸರ್‌ನಲ್ಲಿ ಆ್ಯಪ್ URL ಅನ್ನು ಪ್ರವೇಶಿಸಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ
- [ ] ಆ್ಯಪ್ ಸರಿಯಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ (ಸೇರಿಸುವುದು/ಟುಡೂಗಳನ್ನು ತೆಗೆದುಹಾಕುವುದು)
- [ ] ಎಲ್ಲಾ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಯಶಸ್ವಿಯಾಗಿ ಸ್ವಚ್ಛಗೊಳಿಸಲಾಗಿದೆ

### ಅಭ್ಯಾಸ 2: ಸಂರಚನೆಯನ್ನು ಕಸ್ಟಮೈಸ್ ಮಾಡಿ (20 ನಿಮಿಷಗಳು)
**ಗುರಿ**: ಸ್ಥಳೀಯ ಪರಿಸರ ಮೌಲ್ಯಗಳನ್ನು ಸಂಗ್ರಹಿಸುವುದನ್ನು ರನ್‌ಟೈಮ್ ಸಂರಚನೆ ಎಂದು ತಪ್ಪಾಗಿ ಭಾವಿಸದೆ ಅಭ್ಯಾಸ ಮಾಡಿ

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

**ಯಶಸ್ಸಿನ ಮಾನದಂಡಗಳು:**
- [ ] ಕಸ್ಟಮ್ ಪರಿಸರ ಯಶಸ್ವಿಯಾಗಿ ರಚಿಸಲಾಗಿದೆ
- [ ] ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ಹೊಂದಿಸಿ ಹಿಂಪಡೆಯಬಹುದು
- [ ] `azd env get-value APP_TITLE` ಮುದ್ರಿಸುತ್ತದೆ `My Custom Todo App`
- [ ] ಕೋಡ್/ಅಥವಾ ಮೂಲಸೌಕರ್ಯವು ಅವುಗಳನ್ನು ಬಳಸದೆ ಇದ್ದರೆ, ಈ ಮೌಲ್ಯಗಳು ಮೂಲ ಆ್ಯಪ್ ಅನ್ನು ಏಕೆ ಬದಲಾಯಿಸುವುದಿಲ್ಲ ಎಂಬುದನ್ನು ವಿವರಿಸಬಹುದು

### ಅಭ್ಯಾಸ 3: ಬಹು-ಪರಿಸರ ಕಾರ್ಯವಿಧಾನ (25 ನಿಮಿಷಗಳು)
**ಗುರಿ**: ಪರಿಸರ ನಿರ್ವಹಣೆ ಮತ್ತು ನಿಯೋಜನೆ ತಂತ್ರಗಳನ್ನು ಕರಗತ ಮಾಡಿಕೊಳ್ಳಿ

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

**ಯಶಸ್ಸಿನ ಮಾನದಂಡಗಳು:**
- [ ] ವಿಭಿನ್ನ ಸಂರಚನೆಗಳೊಂದಿಗೆ ಎರಡು ಪರಿಸರಗಳನ್ನು ರಚಿಸಲಾಗಿದೆ
- [ ] ಎರಡೂ ಪರಿಸರಗಳನ್ನು ಯಶಸ್ವಿಯಾಗಿ ನಿಯೋಜಿಸಲಾಗಿದೆ
- [ ] ಇವುಗಳನ್ನು ಬಳಸಿಕೊಂಡು ಪರಿಸರಗಳ ನಡುವೆ ಬದಲಾಯಿಸಬಹುದು `azd env select`
- [ ] ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳು ಪರಿಸರಗಳ ನಡುವೆ ಭಿನ್ನವಾಗಿವೆ
- [ ] ಎರಡೂ ಪರಿಸರಗಳನ್ನು ಯಶಸ್ವಿಯಾಗಿ ಸ್ವಚ್ಛಗೊಳಿಸಲಾಗಿದೆ

## 📊 ನಿಮ್ಮ ಪ್ರಗತಿ

**ಹೂಡಿದ ಸಮಯ**: ~60-90 ನಿಮಿಷಗಳು  
**ಪಡೆದ ಕೌಶಲ್ಯಗಳು**:
- ✅ ಟೆಂಪ್ಲೇಟ್ ಆಧಾರಿತ ಪ್ರಾಜೆಕ್ಟ್ ಪ್ರಾರಂಭಿಸುವಿಕೆ
- ✅ Azure ಸಂಪನ್ಮೂಲ ಒದಗಿಸುವಿಕೆ
- ✅ ಆ್ಯಪ್ ನಿಯೋಜನೆ ಕಾರ್ಯವಿಧಾನಗಳು
- ✅ ಪರಿಸರ ನಿರ್ವಹಣೆ
- ✅ ಸಂರಚನಾ ನಿರ್ವಹಣೆ
- ✅ ಸಂಪನ್ಮೂಲ ಸ್ವಚ್ಛಗೊಳಿಸುವಿಕೆ ಮತ್ತು ವೆಚ್ಚ ನಿರ್ವಹಣೆ

**ಮುಂದಿನ ಹಂತ**: ನೀವು ಸಿದ್ಧರಾಗಿದ್ದೀರಿ [ಸಂರಚನಾ ಮಾರ್ಗದರ್ಶಿ](../chapter-03-configuration/configuration.md) ಸುಧಾರಿತ ಸಂರಚನಾ ಮಾದರಿಗಳನ್ನು ಕಲಿಯಲು!

## ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳ ಪರಿಹಾರ

### ದೃಢೀಕರಣ ದೋಷಗಳು
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### ನಿಯೋಜನೆ ವಿಫಲತೆಗಳು
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### ಸಂಪನ್ಮೂಲ ಹೆಸರಿನ ಸಂಘರ್ಷಗಳು
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### ಪೋರ್ಟ್/ನೆಟ್‌ವರ್ಕ್ ಸಮಸ್ಯೆಗಳು
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## ಮುಂದಿನ ಹಂತಗಳು

ನಿಮ್ಮ ಮೊದಲ ಪ್ರಾಜೆಕ್ಟ್ ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ಈ ಸುಧಾರಿತ ವಿಷಯಗಳನ್ನು ಅನ್ವೇಷಿಸಿ:

### ಮೂಲಸೌಕರ್ಯವನ್ನು ಕಸ್ಟಮೈಸ್ ಮಾಡಿ
- [ಕೋಡ್ ರೂಪದ ಮೂಲಸೌಕರ್ಯ](../chapter-04-infrastructure/provisioning.md)
- [ಡೇಟಾಬೇಸ್ ಮೂಲಸೌಕರ್ಯ ಸೇರಿಸಿ](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### CI ಹೊಂದಿಸಿ/CD
- [ನಿಯೋಜನೆ ಮಾರ್ಗದರ್ಶಿ](../chapter-04-infrastructure/deployment-guide.md) - ಸಂಪೂರ್ಣ CI/CD ಕಾರ್ಯವಿಧಾನಗಳು
- [Azure Developer CLI ದಸ್ತಾವೇಜು](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - ಪೈಪ್‌ಲೈನ್ ಸಂರಚನೆ

### 3. ಉತ್ಪಾದನಾ ಪರಿಸರದ ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು
- [ನಿಯೋಜನೆ ಮಾರ್ಗದರ್ಶಿ](../chapter-04-infrastructure/deployment-guide.md) - ಭದ್ರತೆ, ಕಾರ್ಯಕ್ಷಮತೆ ಮತ್ತು ಮೇಲ್ವಿಚಾರಣೆ

### 4. ಇನ್ನಷ್ಟು ಟೆಂಪ್ಲೇಟ್‌ಗಳನ್ನು ಅನ್ವೇಷಿಸಿ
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

## ಹೆಚ್ಚುವರಿ ಸಂಪನ್ಮೂಲಗಳು

### ಕಲಿಕಾ ಸಾಮಗ್ರಿಗಳು
- [Azure Developer CLI ದಸ್ತಾವೇಜು](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure ಆರ್ಕಿಟೆಕ್ಚರ್ ಸೆಂಟರ್](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### ಸಮುದಾಯ ಮತ್ತು ಬೆಂಬಲ
- [Azure Developer CLI GitHub](https://github.com/Azure/azure-dev)
- [Azure ಡೆವಲಪರ್ ಸಮುದಾಯ](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### ಟೆಂಪ್ಲೇಟ್‌ಗಳು ಮತ್ತು ಉದಾಹರಣೆಗಳು
- [ಅಧಿಕೃತ ಟೆಂಪ್ಲೇಟ್ ಗ್ಯಾಲರಿ](https://azure.github.io/awesome-azd/)
- [ಸಮುದಾಯದ ಟೆಂಪ್ಲೇಟ್ ಕೊಡುಗೆಗಳು](https://github.com/Azure/awesome-azd)
- [ಟುಡೂ ಟೆಂಪ್ಲೇಟ್ ಮೂಲ](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**ನಿಮ್ಮ ಮೊದಲ azd ಪ್ರಾಜೆಕ್ಟ್ ಪೂರ್ಣಗೊಳಿಸಿದ್ದಕ್ಕಾಗಿ ಅಭಿನಂದನೆಗಳು!** ಈಗ ನೀವು ಆತ್ಮವಿಶ್ವಾಸದಿಂದ Azureನಲ್ಲಿ ಅದ್ಭುತ ಆ್ಯಪ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಿ ನಿಯೋಜಿಸಲು ಸಿದ್ಧರಾಗಿದ್ದೀರಿ.

---

**ಅಧ್ಯಾಯ ನ್ಯಾವಿಗೇಶನ್:**
- **📚 ಕೋರ್ಸ್ ಮುಖಪುಟ**: [AZD For Beginners](../../README.md)
- **📖 ಪ್ರಸ್ತುತ ಅಧ್ಯಾಯ**: ಅಧ್ಯಾಯ 1 - ಅಡಿಪಾಯ ಮತ್ತು ತ್ವರಿತ ಆರಂಭ
- **⬅️ ಹಿಂದಿನದು**: [ಸ್ಥಾಪನೆ ಮತ್ತು ಸೆಟಪ್](installation.md)
- **➡️ ಮುಂದಿನದು**: [ನಿಮ್ಮದೇ ಆ್ಯಪ್ ಬಳಸಿ](bring-your-own-app.md)
- **🚀 ಮುಂದಿನ ಅಧ್ಯಾಯ**: [ಅಧ್ಯಾಯ 2: AI-ಮೊದಲ ಅಭಿವೃದ್ಧಿ](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->