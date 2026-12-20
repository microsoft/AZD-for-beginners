# Το πρώτο σας έργο - Πρακτικό σεμινάριο

**Πλοήγηση κεφαλαίων:**
- **📚 Αρχική σελίδα μαθήματος**: [AZD για αρχάριους](../../README.md)
- **📖 Τρέχον κεφάλαιο**: Κεφάλαιο 1 - Θεμέλια και γρήγορη εκκίνηση
- **⬅️ Προηγούμενο**: [Εγκατάσταση και ρύθμιση](installation.md)
- **➡️ Επόμενο**: [Χρησιμοποιήστε τη δική σας εφαρμογή](bring-your-own-app.md)
- **🚀 Επόμενο κεφάλαιο**: [Κεφάλαιο 2: Ανάπτυξη με προτεραιότητα στην ΤΝ](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Εισαγωγή

Καλώς ήρθατε στο πρώτο σας έργο με το Azure Developer CLI! Θα αναπτύξετε μια εφαρμογή διαχείρισης εργασιών με frontend React, API Node.js και Azure Cosmos DB. Το πρότυπο διατηρεί την ιστορική ονομασία `todo-nodejs-mongo`· η τρέχουσα υποδομή του χρησιμοποιεί Cosmos DB for NoSQL, επομένως εξετάστε το README που κατεβάσατε και το `infra/` αντί να συμπεράνετε το API της βάσης δεδομένων από την ονομασία.

> Ελέγχθηκε σε αντιπαραβολή με `azd 1.37.2` και το δημόσιο πρότυπο τον Νοέμβριο του 2026. Τα παραδείγματα παρακάτω χρησιμοποιούν Bash· η εξαγωγή JSON απαιτεί επίσης `jq`. Οι αναπτύξεις Azure επιφέρουν χρεώσεις και δεν εκτελέστηκαν κατά τον έλεγχο.

> **Ειδοποίηση αρχειοθετημένου προτύπου (2026-12-10):** Τα εξωτερικά `todo-*` αποθετήρια
> που χρησιμοποιούνται σε αυτήν την ιστορική περιήγηση έχουν πλέον αρχειοθετηθεί. Η συμβατότητα των εξαρτήσεών τους με/το περιβάλλον εκτέλεσης
> δεν επαληθεύεται από τις τρέχουσες δοκιμές παραδειγμάτων αυτού του μαθήματος. Για μια
> συντηρούμενη πρώτη ανάπτυξη, ακολουθήστε την
> [περιήγηση στο τοπικό API Flask](../../examples/container-app/simple-flask-api/README.md).
> Μην θεωρείτε ότι οι παλαιότερες εντολές του προτύπου παρακάτω αποτελούν την τρέχουσα προτεινόμενη διαδικασία.

## Στόχοι μάθησης

Ολοκληρώνοντας αυτό το σεμινάριο, θα μπορείτε να:
- Κατακτήσετε τη ροή εργασιών αρχικοποίησης έργων azd με χρήση προτύπων
- Κατανοήσετε τη δομή έργων Azure Developer CLI και τα αρχεία ρυθμίσεων
- Εκτελέσετε πλήρη ανάπτυξη εφαρμογής στο Azure με παροχή υποδομής
- Εφαρμόσετε στρατηγικές ενημέρωσης και επαναανάπτυξης εφαρμογών
- Διαχειρίζεστε πολλαπλά περιβάλλοντα ανάπτυξης και σταδιοποίησης
- Εφαρμόζετε πρακτικές εκκαθάρισης πόρων και διαχείρισης κόστους

## Μαθησιακά αποτελέσματα

Με την ολοκλήρωση, θα μπορείτε να:
- Αρχικοποιείτε και να ρυθμίζετε αυτόνομα έργα azd από πρότυπα
- Περιηγείστε και να τροποποιείτε αποτελεσματικά δομές έργων azd
- Αναπτύσσετε εφαρμογές πλήρους στοίβας στο Azure με μεμονωμένες εντολές
- Αντιμετωπίζετε συνηθισμένα προβλήματα ανάπτυξης και ελέγχου ταυτότητας
- Διαχειρίζεστε πολλαπλά περιβάλλοντα Azure για διαφορετικά στάδια ανάπτυξης
- Εφαρμόζετε ροές συνεχούς ανάπτυξης για ενημερώσεις εφαρμογών

## Ξεκινώντας

### Λίστα ελέγχου προαπαιτούμενων
- ✅ Εγκατεστημένο Azure Developer CLI ([Οδηγός εγκατάστασης](installation.md))
- ✅ Ολοκληρωμένος έλεγχος ταυτότητας AZD με `azd auth login`
- ✅ Εγκατεστημένο Git στο σύστημά σας
- ✅ Node.js 22 LTS (ή έκδοση που υποστηρίζεται από το πρότυπο που κατεβάσατε)
- ✅ Visual Studio Code (συνιστάται)

Πριν συνεχίσετε, εκτελέστε τον επικυρωτή ρύθμισης από τον ριζικό κατάλογο του αποθετηρίου:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Επαληθεύστε τη ρύθμισή σας
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Επαλήθευση προαιρετικού ελέγχου ταυτότητας Azure CLI

```bash
az account show
```

### Έλεγχος έκδοσης Node.js
```bash
node --version
```

## Βήμα 1: Επιλέξτε και αρχικοποιήστε ένα πρότυπο

Ας ξεκινήσουμε με ένα δημοφιλές πρότυπο εφαρμογής διαχείρισης εργασιών που περιλαμβάνει frontend React και backend API Node.js.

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

### Τι συνέβη μόλις τώρα;
- Έγινε λήψη του κώδικα του προτύπου στον τοπικό σας κατάλογο
- Δημιουργήθηκε ένα αρχείο `azure.yaml` με ορισμούς υπηρεσιών
- Ρυθμίστηκε κώδικας υποδομής στον κατάλογο `infra/` του
- Δημιουργήθηκε μια ρύθμιση περιβάλλοντος

## Βήμα 2: Εξερευνήστε τη δομή του έργου

Ας εξετάσουμε τι δημιούργησε το azd:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Θα πρέπει να δείτε:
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

### Βασικά αρχεία που πρέπει να γνωρίζετε

**azure.yaml** - Η καρδιά του έργου azd σας:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - Ορισμός υποδομής:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## Βήμα 3: Προσαρμόστε το έργο σας (Προαιρετικό)

Πριν από την ανάπτυξη, μπορείτε να προσαρμόσετε την εφαρμογή:

### Τροποποιήστε το frontend
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Κάντε μια απλή αλλαγή:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Ρυθμίστε μεταβλητές περιβάλλοντος
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Αυτές οι δύο προσαρμοσμένες τιμές αποδεικνύουν μόνο την τοπική αποθήκευση. Το τυπικό πρότυπο δεν χρησιμοποιεί `WEBSITE_TITLE` ούτε `API_VERSION`, επομένως δεν αλλάζουν την εφαρμογή. Η ρητή επεξεργασία πηγαίου κώδικα παραπάνω αλλάζει τον εμφανιζόμενο τίτλο.

## Βήμα 4: Αναπτύξτε στο Azure

Και τώρα το συναρπαστικό μέρος - αναπτύξτε τα πάντα στο Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Τι συμβαίνει κατά την ανάπτυξη;

Η ροή εργασιών παρέχει την υποδομή και συσκευάζει/και αναπτύσσει τον κώδικα. Η ακριβής σειρά μπορεί να προσαρμοστεί μέσω του `workflows.up` στο `azure.yaml`· αυτό το πρότυπο καθορίζει πρώτα την παροχή και έπειτα την ανάπτυξη. Μην βασίζεστε σε μία καθολική σειρά φάσεων για κάθε πρότυπο.

### Αναμενόμενο αποτέλεσμα
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## Βήμα 5: Δοκιμάστε την εφαρμογή σας

### Αποκτήστε πρόσβαση στην εφαρμογή σας
Κάντε κλικ στη διεύθυνση URL που εμφανίζεται στο αποτέλεσμα της ανάπτυξης ή ανακτήστε την οποιαδήποτε στιγμή:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Δοκιμάστε την εφαρμογή Todo
1. **Προσθέστε ένα στοιχείο Todo** - Κάντε κλικ στο «Add Todo» και εισαγάγετε μια εργασία
2. **Σημειώστε την ως ολοκληρωμένη** - Επιλέξτε τα ολοκληρωμένα στοιχεία
3. **Διαγράψτε στοιχεία** - Αφαιρέστε τα Todo που δεν χρειάζεστε πλέον

### Παρακολουθήστε την εφαρμογή σας
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Επαληθεύστε την ανάπτυξή σας

Πριν συνεχίσετε, εκτελέστε αυτήν τη σύντομη λίστα ελέγχου για να επιβεβαιώσετε ότι όλα λειτουργούν πραγματικά—μην υποθέτετε ότι το «η ανάπτυξη πέτυχε» σημαίνει «η εφαρμογή λειτουργεί»:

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

**Η ανάπτυξη επαληθεύεται όταν:**
- ✅ `azd show` εμφανίζει μια προσβάσιμη διεύθυνση URL τελικού σημείου
- ✅ Η διεύθυνση URL ανοίγει στο πρόγραμμα περιήγησής σας χωρίς σφάλματα
- ✅ Οι βασικές λειτουργίες λειτουργούν (προσθήκη/ολοκλήρωση/διαγραφή ενός Todo)
- ✅ `azd monitor --logs` εμφανίζει αιτήματα που φτάνουν χωρίς απρόσμενα σφάλματα

Αν κάποιος έλεγχος αποτύχει, μεταβείτε στο [Κεφάλαιο 7: Αντιμετώπιση προβλημάτων](../chapter-07-troubleshooting/README.md).

## Βήμα 6: Κάντε αλλαγές και αναπτύξτε ξανά

Ας κάνουμε μια αλλαγή και ας δούμε πόσο εύκολα ενημερώνεται:

### Τροποποιήστε το API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Προσθέστε μια προσαρμοσμένη κεφαλίδα απόκρισης:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Αναπτύξτε μόνο τις αλλαγές κώδικα
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## Βήμα 7: Διαχειριστείτε πολλαπλά περιβάλλοντα

Δημιουργήστε ένα περιβάλλον σταδιοποίησης για να δοκιμάζετε τις αλλαγές πριν από την παραγωγή:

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

### Σύγκριση περιβαλλόντων
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## Βήμα 8: Εκκαθαρίστε τους πόρους

Όταν ολοκληρώσετε τους πειραματισμούς, κάντε εκκαθάριση για να αποφύγετε συνεχιζόμενες χρεώσεις:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Κλασική εφαρμογή και εφαρμογή με ΤΝ: ίδια ροή εργασιών

Μόλις αναπτύξατε μια παραδοσιακή διαδικτυακή εφαρμογή. Τι θα γινόταν όμως αν θέλατε να αναπτύξετε μια εφαρμογή με ΤΝ—ας πούμε, μια εφαρμογή συνομιλίας που βασίζεται σε μοντέλα Microsoft Foundry;

Τα καλά νέα: **η ροή εργασιών είναι πανομοιότυπη.**

| Βήμα | Κλασική εφαρμογή Todo | Εφαρμογή συνομιλίας με ΤΝ |
|------|-----------------|-------------|
| Αρχικοποίηση (κενός κατάλογος) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Έλεγχος ταυτότητας | `azd auth login` | `azd auth login` |
| Ανάπτυξη | `azd up` | `azd up` |
| Παρακολούθηση | `azd monitor` | `azd monitor` |
| Εκκαθάριση | `azd down --force --purge` | `azd down --force --purge` |

Οι εντολές κύκλου ζωής είναι ίδιες, αλλά τα προαπαιτούμενα διαφέρουν. Ένα πρότυπο ΤΝ μπορεί να απαιτεί πρόσβαση σε μοντέλα, περιφερειακό όριο χρήσης, εισαγωγή δεδομένων και πρόσθετη ρύθμιση. Διαβάστε το README του πριν από την ανάπτυξη· `azd up` δεν μπορεί να παρέχει δικαιώματα ή όριο χρήσης που λείπουν.

Αυτή είναι η βασική αρχή του azd: **μία ροή εργασιών, κάθε φόρτος εργασίας.** Οι δεξιότητες που εξασκήσατε σε αυτό το σεμινάριο—αρχικοποίηση, ανάπτυξη, παρακολούθηση, επαναανάπτυξη και εκκαθάριση—ισχύουν εξίσου για εφαρμογές και παράγοντες ΤΝ.

---

## Τι μάθατε

Συγχαρητήρια! Ολοκληρώσατε με επιτυχία:
- ✅ Αρχικοποίηση έργου azd από πρότυπο
- ✅ Εξερεύνηση της δομής του έργου και των βασικών αρχείων
- ✅ Ανάπτυξη εφαρμογής πλήρους στοίβας στο Azure
- ✅ Αλλαγή κώδικα και επαναανάπτυξη
- ✅ Διαχείριση πολλαπλών περιβαλλόντων
- ✅ Εκκαθάριση πόρων

## 🎯 Ασκήσεις επικύρωσης δεξιοτήτων

### Άσκηση 1: Αναπτύξτε ένα διαφορετικό πρότυπο (15 λεπτά)
**Στόχος**: Επίδειξη άριστης γνώσης της ροής εργασιών azd init και ανάπτυξης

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

**Κριτήρια επιτυχίας:**
- [ ] Η εφαρμογή αναπτύσσεται χωρίς σφάλματα
- [ ] Μπορείτε να αποκτήσετε πρόσβαση στη διεύθυνση URL της εφαρμογής από το πρόγραμμα περιήγησης
- [ ] Η εφαρμογή λειτουργεί σωστά (προσθήκη/αφαίρεση Todo)
- [ ] Όλοι οι πόροι εκκαθαρίστηκαν με επιτυχία

### Άσκηση 2: Προσαρμόστε τη ρύθμιση (20 λεπτά)
**Στόχος**: Εξάσκηση στην τοπική αποθήκευση τιμών περιβάλλοντος χωρίς να συγχέεται με τη ρύθμιση χρόνου εκτέλεσης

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

**Κριτήρια επιτυχίας:**
- [ ] Το προσαρμοσμένο περιβάλλον δημιουργήθηκε με επιτυχία
- [ ] Οι μεταβλητές περιβάλλοντος ορίστηκαν και είναι ανακτήσιμες
- [ ] `azd env get-value APP_TITLE` εμφανίζει `My Custom Todo App`
- [ ] Μπορείτε να εξηγήσετε γιατί αυτές οι τιμές δεν αλλάζουν την τυπική εφαρμογή, εκτός αν ο κώδικας/ή η υποδομή τις χρησιμοποιεί

### Άσκηση 3: Ροή εργασιών πολλαπλών περιβαλλόντων (25 λεπτά)
**Στόχος**: Κατακτήστε τη διαχείριση περιβαλλόντων και τις στρατηγικές ανάπτυξης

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

**Κριτήρια επιτυχίας:**
- [ ] Δημιουργήθηκαν δύο περιβάλλοντα με διαφορετικές ρυθμίσεις
- [ ] Και τα δύο περιβάλλοντα αναπτύχθηκαν με επιτυχία
- [ ] Μπορείτε να κάνετε εναλλαγή μεταξύ περιβαλλόντων χρησιμοποιώντας `azd env select`
- [ ] Οι μεταβλητές περιβάλλοντος διαφέρουν μεταξύ των περιβαλλόντων
- [ ] Και τα δύο περιβάλλοντα εκκαθαρίστηκαν με επιτυχία

## 📊 Η πρόοδός σας

**Χρόνος που αφιερώθηκε**: ~60-90 λεπτά  
**Δεξιότητες που αποκτήθηκαν**:
- ✅ Αρχικοποίηση έργου με βάση πρότυπο
- ✅ Παροχή πόρων Azure
- ✅ Ροές εργασιών ανάπτυξης εφαρμογών
- ✅ Διαχείριση περιβαλλόντων
- ✅ Διαχείριση ρυθμίσεων
- ✅ Εκκαθάριση πόρων και διαχείριση κόστους

**Επόμενο επίπεδο**: Είστε έτοιμοι για τον [Οδηγό ρυθμίσεων](../chapter-03-configuration/configuration.md) για να μάθετε προηγμένα μοτίβα ρύθμισης!

## Αντιμετώπιση συνηθισμένων προβλημάτων

### Σφάλματα ελέγχου ταυτότητας
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Αποτυχίες ανάπτυξης
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Διενέξεις ονομάτων πόρων
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Θύρα/Προβλήματα δικτύου
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Επόμενα βήματα

Τώρα που ολοκληρώσατε το πρώτο σας έργο, εξερευνήστε αυτά τα προηγμένα θέματα:

### 1. Προσαρμόστε την υποδομή
- [Υποδομή ως κώδικας](../chapter-04-infrastructure/provisioning.md)
- [Προσθέστε υποδομή βάσης δεδομένων](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. Ρυθμίστε CI/CD
- [Οδηγός ανάπτυξης](../chapter-04-infrastructure/deployment-guide.md) - Πλήρεις ροές εργασιών CI/CD
- [Τεκμηρίωση Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - Ρύθμιση διοχέτευσης

### 3. Βέλτιστες πρακτικές παραγωγής
- [Οδηγός ανάπτυξης](../chapter-04-infrastructure/deployment-guide.md) - Ασφάλεια, απόδοση και παρακολούθηση

### 4. Εξερευνήστε περισσότερα πρότυπα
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

## Πρόσθετοι πόροι

### Εκπαιδευτικό υλικό
- [Τεκμηρίωση Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Κέντρο αρχιτεκτονικής Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Πλαίσιο Azure Well-Architected](https://learn.microsoft.com/en-us/azure/well-architected/)

### Κοινότητα και υποστήριξη
- [GitHub του Azure Developer CLI](https://github.com/Azure/azure-dev)
- [Κοινότητα Azure Developer](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Πρότυπα και παραδείγματα
- [Επίσημη συλλογή προτύπων](https://azure.github.io/awesome-azd/)
- [Συνεισφορές προτύπων από την κοινότητα](https://github.com/Azure/awesome-azd)
- [Πηγαίος κώδικας προτύπου Todo](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Συγχαρητήρια που ολοκληρώσατε το πρώτο σας έργο azd!** Τώρα είστε έτοιμοι να δημιουργείτε και να αναπτύσσετε εκπληκτικές εφαρμογές στο Azure με σιγουριά.

---

**Πλοήγηση κεφαλαίων:**
- **📚 Αρχική σελίδα μαθήματος**: [AZD για αρχάριους](../../README.md)
- **📖 Τρέχον κεφάλαιο**: Κεφάλαιο 1 - Θεμέλια και γρήγορη εκκίνηση
- **⬅️ Προηγούμενο**: [Εγκατάσταση και ρύθμιση](installation.md)
- **➡️ Επόμενο**: [Χρησιμοποιήστε τη δική σας εφαρμογή](bring-your-own-app.md)
- **🚀 Επόμενο κεφάλαιο**: [Κεφάλαιο 2: Ανάπτυξη με προτεραιότητα στην ΤΝ](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->