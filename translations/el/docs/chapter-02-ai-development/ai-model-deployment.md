# Ανάπτυξη μοντέλων AI με το Azure Developer CLI

**Πλοήγηση κεφαλαίων:**
- **📚 Αρχική σελίδα μαθήματος**: [AZD για αρχάριους](../../README.md)
- **📖 Τρέχον κεφάλαιο**: Κεφάλαιο 2 - Ανάπτυξη με προτεραιότητα στο AI
- **⬅️ Προηγούμενο**: [Πράκτορες AI](agents.md)
- **➡️ Επόμενο**: [Εργαστήριο AI](ai-workshop-lab.md)
- **🚀 Επόμενο κεφάλαιο**: [Κεφάλαιο 3: Διαμόρφωση](../chapter-03-configuration/configuration.md)

Αυτός ο οδηγός παρέχει ολοκληρωμένες οδηγίες για την ανάπτυξη μοντέλων AI με χρήση προτύπων AZD, καλύπτοντας τα πάντα, από την επιλογή μοντέλου έως τα μοτίβα ανάπτυξης σε παραγωγή.

> **Ανασκόπηση έκδοσης (2026-11-04):** Οι σχετικές αλλαγές του CLI ελέγχθηκαν σε συνάρτηση με τις `azd` `1.37.2`· η διαθεσιμότητα μοντέλων, οι εκδόσεις και οι ποσοστώσεις εξακολουθούν να εξαρτώνται από την περιοχή και τη συνδρομή. `azd deploy --timeout <seconds>` καθορίζει το χρονικό διάστημα ανάπτυξης της υπηρεσίας, όχι εγγύηση ενεργοποίησης του agent. Δείτε τις [τρέχουσες σημειώσεις έκδοσης και τις οδηγίες μετεγκατάστασης AI](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Ανανέωση μοντέλων (2026-12-10):** Τα παρακάτω παραδείγματα χρησιμοποιούν μοντέλα GA επαληθευμένα στον κατάλογο,
> όχι εκδόσεις GPT-4.1 που πλέον επισημαίνονται ως `Legacy`. Ελέγξτε τον κύκλο ζωής **και την** ποσόστωση SKU/πριν από
> κάθε ανάπτυξη· εξαιρέστε παλαιού τύπου, παρωχημένες και αποσυρμένες εκδόσεις. Για ένα πλήρες
> έργο χωρίς κωδικούς πρόσβασης και τρέχοντα client v1, χρησιμοποιήστε το
> [τοπικό δείγμα συνομιλίας](../../examples/azure-openai-chat/README.md).

## Πίνακας περιεχομένων

- [Στρατηγική επιλογής μοντέλου](#model-selection-strategy)
- [Διαμόρφωση AZD για μοντέλα AI](#azd-configuration-for-ai-models)
- [Μοτίβα ανάπτυξης](#deployment-patterns)
- [Διαχείριση μοντέλων](#model-management)
- [Θέματα παραγωγής](#production-considerations)
- [Παρακολούθηση και παρατηρησιμότητα](#monitoring-and-observability)

## Στρατηγική επιλογής μοντέλου

### Μοντέλα Azure OpenAI στο Microsoft Foundry

Επιλέξτε το κατάλληλο μοντέλο για την περίπτωσή σας:

Δηλώστε τις αναπτύξεις μοντέλων στο Bicep (παρακάτω), όχι σε αυθαίρετες `services.*.config.AZURE_OPENAI_MODELS` ρυθμίσεις. Το AZD δεν ερμηνεύει μια τέτοια ρύθμιση ως λίστα πόρων μοντέλων. Το `project` ενός service παραπέμπει στον πηγαίο κώδικα της εφαρμογής, όχι στον `infra/` κατάλογό του.

Τα παραδείγματα χρησιμοποιούν `gpt-5.4-mini` έκδοση **`2026-03-17`**, `gpt-6.1-sol` έκδοση
**`2026-09-29`**, και έκδοση ενσωμάτωσης **`1`**. Εμφανίζονταν ως
`GenerallyAvailable` στην East US 2 κατά τον χρόνο της ανασκόπησης. Επιβεβαιώστε την ακριβή έκδοση κάθε μοντέλου
και το SKU ανάπτυξης στην περιοχή σας/πριν από την παροχή πόρων στον λογαριασμό σας.

### Σχεδιασμός χωρητικότητας μοντέλων

| Τύπος μοντέλου | Περίπτωση χρήσης | Ενδεικτική ζήτηση σε tokens | Παράγοντες κόστους |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Συνομιλία, ερωταπαντήσεις | 10.000-50.000 TPM | Συγκρίνετε κόστος και ποιότητα για τον φόρτο εργασίας σας |
| gpt-6.1-sol | Σύνθετες εργασίες | 20.000-100.000 TPM | Αξιολογήστε τα οφέλη ποιότητας σε σχέση με το κόστος των tokens |
| text-embedding-3-large | Αναζήτηση, RAG | 30.000-120.000 TPM | Συνυπολογίστε τόσο την εισαγωγή δεδομένων όσο και την κίνηση ερωτημάτων |
| Whisper | Μετατροπή ομιλίας σε κείμενο | Σχεδιάστε με βάση τη διάρκεια ήχου και τα όρια αιτημάτων | Μην εφαρμόζετε τύπο υπολογισμού χωρητικότητας TPM για μοντέλα κειμένου |

Το TPM σημαίνει tokens ανά λεπτό. Το ARM `sku.capacity` χρησιμοποιεί **μονάδες ειδικές για το μοντέλο/και το SKU**,
όχι ακατέργαστο TPM. Μην υποθέτετε ότι μία μονάδα ισοδυναμεί πάντα με 1.000 TPM για ένα σύγχρονο μοντέλο
συλλογισμού. Επαληθεύστε τόσο το TPM ανά μονάδα όσο και το RPM ανά μονάδα στην
[τεκμηρίωση ποσοστώσεων](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Αυτά τα εύρη αποτελούν ενδεικτική ζήτηση και όχι συστάσεις διαστασιολόγησης.

## Διαμόρφωση AZD για μοντέλα AI

### Διαμόρφωση προτύπου Bicep

Δημιουργήστε αναπτύξεις μοντέλων μέσω προτύπων Bicep:

```bicep
// infra/main.bicep
param openAiAccountName string
param location string = resourceGroup().location

@description('OpenAI model deployments')
param openAiModelDeployments array = [
  {
    name: 'gpt-5.4-mini'
    model: {
      format: 'OpenAI'
      name: 'gpt-5.4-mini'
      version: '2026-03-17'
    }
    sku: {
      name: 'GlobalStandard'
      capacity: 10
    }
  }
  {
    name: 'text-embedding-3-large'
    model: {
      format: 'OpenAI'
      name: 'text-embedding-3-large'
      version: '1'
    }
    sku: {
      name: 'Standard'
      capacity: 30
    }
  }
]

resource openAi 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: openAiAccountName
  location: location
  kind: 'OpenAI'
  properties: {
    customSubDomainName: openAiAccountName
    disableLocalAuth: true
    networkAcls: {
      defaultAction: 'Allow'
    }
    publicNetworkAccess: 'Enabled'
  }
  sku: {
    name: 'S0'
  }
}

@batchSize(1)
resource deployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = [for deployment in openAiModelDeployments: {
  parent: openAi
  name: deployment.name
  properties: {
    model: deployment.model
  }
  sku: deployment.sku
}]
```

Αυτό είναι ένα παράδειγμα υποδομής με εμβέλεια ομάδας πόρων για **περιβάλλον ανάπτυξης**, και όχι πλήρες πρότυπο εφαρμογής AZD. Ο λογαριασμός επιτρέπει πρόσβαση από δημόσιο δίκτυο και απαιτεί έλεγχο ταυτότητας Entra ID/με RBAC (`Cognitive Services OpenAI User` για τους καλούντες). Για παραγωγή απαιτούνται το ιδιωτικό τελικό σημείο, το DNS και η συνδεσιμότητα εφαρμογής που περιγράφονται στο Κεφάλαιο 8. Το AZD χρειάζεται επίσης ένα κύριο πρότυπο/με αντιστοίχιση παραμέτρων και πόρους φιλοξενίας εφαρμογής· χρησιμοποιήστε ένα λειτουργικό δείγμα για πλήρη ανάπτυξη.

### Μεταβλητές περιβάλλοντος

Διαμορφώστε το περιβάλλον της εφαρμογής σας:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Αυτά είναι ονόματα που ορίζονται από την εφαρμογή· συνδέστε τα με τη διαμόρφωση του host σας. Το τελικό σημείο v1 του Azure OpenAI που χρησιμοποιείται στον παρακάτω έλεγχο εύρυθμης λειτουργίας δεν απαιτεί την παράμετρο ερωτήματος `api-version` · οι παλαιότεροι `AzureOpenAI` clients τη χρειάζονται, γι' αυτό ακολουθήστε τη γενιά API που χρησιμοποιεί η εφαρμογή σας.

## Μοτίβα ανάπτυξης

### Μοτίβο 1: Ανάπτυξη σε μία περιοχή

```yaml
# azure.yaml - Single region
services:
  ai-app:
    project: ./src
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
      AZURE_OPENAI_CHAT_DEPLOYMENT: gpt-5.4-mini
```

Κατάλληλο για:
- Ανάπτυξη και δοκιμές
- Εφαρμογές για μία αγορά
- Βελτιστοποίηση κόστους

### Μοτίβο 2: Ανάπτυξη σε πολλές περιοχές

```bicep
// Illustrative fragment: extend the complete account declaration above.
// Each region must support the selected model/SKU and have quota.
param regions array = ['eastus2', 'westus2', 'francecentral']

resource openAiMultiRegion 'Microsoft.CognitiveServices/accounts@2023-05-01' = [for region in regions: {
  name: '${openAiAccountName}-${region}'
  location: region
  // ... configuration
}]
```

Οι παραλειπόμενες ιδιότητες λογαριασμού/απαιτούν καθορισμό SKU· όπως είναι γραμμένο, αυτό το απόσπασμα δεν μπορεί να αναπτυχθεί. Αναπτύξτε μοντέλα σε κάθε λογαριασμό και υλοποιήστε ξεχωριστά τη δρομολόγηση/τη μετάβαση σε εφεδρεία και τους ελέγχους διαμονής δεδομένων.

Κατάλληλο για:
- Καθολικές εφαρμογές
- Απαιτήσεις υψηλής διαθεσιμότητας
- Κατανομή φορτίου

### Μοτίβο 3: Υβριδική ανάπτυξη

Συνδυάστε μοντέλα Microsoft Foundry με άλλες υπηρεσίες AI:

Τα παρακάτω αποσπάσματα προϋποθέτουν ότι τα ονόματα και οι `location` παράμετροι παρέχονται από το περιβάλλον πρότυπο.

```bicep
// Hybrid AI services
resource cognitiveServices 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: cognitiveServicesName
  location: location
  kind: 'CognitiveServices'
  properties: {
    customSubDomainName: cognitiveServicesName
  }
  sku: {
    name: 'S0'
  }
}

resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: documentIntelligenceName
  location: location
  kind: 'FormRecognizer'
  properties: {
    customSubDomainName: documentIntelligenceName
  }
  sku: {
    name: 'S0'
  }
}
```

## Διαχείριση μοντέλων

### Έλεγχος εκδόσεων

Παρακολουθείτε τις εκδόσεις μοντέλων στη διαμόρφωση ή στο IaC της εφαρμογής σας. Αυτό το JSON είναι ένα **παράδειγμα που ορίζεται από την εφαρμογή**, και όχι ενσωματωμένο σχήμα μοντέλων AZD· η εναλλακτική επιλογή πρέπει να υλοποιηθεί και να αναπτυχθεί ρητά:

```json
{
  "models": {
    "chat": {
      "name": "gpt-5.4-mini",
      "version": "2026-03-17",
      "fallback": "gpt-6.1-sol"
    },
    "embedding": {
      "name": "text-embedding-3-large",
      "version": "1"
    }
  }
}
```

### Ενημερώσεις μοντέλων

Χρησιμοποιήστε ένα hook του AZD για έλεγχο διαθεσιμότητας μόνο για ανάγνωση και, στη συνέχεια, ενημερώστε το IaC και προβείτε στην παροχή πόρων:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Εκτελέστε `azd up` **εκτός** του hook για να εφαρμοστούν οι αλλαγές στην υποδομή μοντέλων και να αναπτυχθεί ο κώδικας. Μην καλείτε ποτέ το `azd deploy` από ένα `predeploy` hook: ενεργοποιεί αναδρομικά το ίδιο hook. `azd deploy --timeout 1800` παρατείνει το χρονικό όριο ανάπτυξης της εφαρμογής· δεν ενημερώνει πόρους Bicep.

### Μια/δοκιμή A/B

Ο παρακάτω ενδεικτικός πόρος επιλέγει ένα όνομα ανάπτυξης και χωρητικότητα· δημιουργεί **μία** ανάπτυξη, όχι δοκιμή A/B. Για ένα πραγματικό πείραμα, παρέχετε δύο διακριτούς πόρους ανάπτυξης, δρομολογήστε ένα ελεγχόμενο ποσοστό αιτημάτων σε καθέναν και συγκρίνετε ποιότητα, καθυστέρηση και κόστος. Προϋποθέτει/ότι προέρχεται από το παράδειγμα λογαριασμού: `openAi` από το παράδειγμα λογαριασμού:

```bicep
param enableABTesting bool = false

resource chatDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-5.4-mini-${enableABTesting ? 'v1' : 'prod'}'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-5.4-mini'
      version: '2026-03-17'
    }
  }
  sku: {
    name: 'GlobalStandard'
    capacity: enableABTesting ? 5 : 10
  }
}
```

## Θέματα παραγωγής

### Σχεδιασμός χωρητικότητας

Υπολογίστε την απαιτούμενη χωρητικότητα με βάση τα μοτίβα χρήσης:

```python
# Capacity calculation example
import math
def calculate_required_capacity(
    requests_per_minute: int,
    avg_prompt_tokens: int,
    avg_completion_tokens: int,
    safety_margin: float = 0.2
) -> int:
    """Calculate required TPM capacity."""
    total_tokens_per_request = avg_prompt_tokens + avg_completion_tokens
    total_tpm = requests_per_minute * total_tokens_per_request
    return math.ceil(total_tpm * (1 + safety_margin))

# Example usage
required_capacity = calculate_required_capacity(
    requests_per_minute=10,
    avg_prompt_tokens=500,
    avg_completion_tokens=200,
    safety_margin=0.3
)
print(f"Required capacity: {required_capacity} TPM")
```

Αναμενόμενη έξοδος: `Required capacity: 9100 TPM`. Διαιρέστε με την τεκμηριωμένη τιμή/TPM ανά μονάδα για το επιλεγμένο
SKU
του μοντέλου, στρογγυλοποιήστε προς τα πάνω και επαληθεύστε το RPM και την εκτίμηση ορίων ρυθμού υπηρεσίας, συμπεριλαμβανομένου του ζητούμενου προϋπολογισμού εξόδου. Αυτή η εκτίμηση δεν εγγυάται ότι δεν θα υπάρξει περιορισμός ρυθμού.

### Διαμόρφωση αυτόματης κλιμάκωσης

Διαμορφώστε την αυτόματη κλιμάκωση για το Container Apps:

**Μερικός πόρος:** συγχωνεύστε τις `template.scale` ρυθμίσεις σε μια πλήρη Container App με τοποθεσία, διαχειριζόμενο περιβάλλον, εικόνα κοντέινερ, πόρους και εισερχόμενη κίνηση. Η κλιμάκωση των ρεπλικών δεν αυξάνει την ποσόστωση μοντέλου.

```bicep
resource containerApp 'Microsoft.App/containerApps@2024-03-01' = {
  name: containerAppName
  properties: {
    template: {
      scale: {
        minReplicas: 1
        maxReplicas: 10
        rules: [
          {
            name: 'http-rule'
            http: {
              metadata: {
                concurrentRequests: '10'
              }
            }
          }
          {
            name: 'cpu-rule'
            custom: {
              type: 'cpu'
              metadata: {
                type: 'Utilization'
                value: '70'
              }
            }
          }
        ]
      }
    }
  }
}
```

### Βελτιστοποίηση κόστους

Εφαρμόστε ελέγχους κόστους:

**Ενδεικτικός πόρος προϋπολογισμού:** ορίστε `budgetStartDate` ως την πρώτη ημέρα του τρέχοντος μήνα σε UTC (για παράδειγμα `2026-11-01T00:00:00Z` για αυτήν την ανασκόπηση), και αντικαταστήστε τη διεύθυνση επικοινωνίας. Η ημερομηνία έναρξης πρέπει να συμμορφώνεται με τους τρέχοντες περιορισμούς ημερομηνίας της υπηρεσίας. Οι προϋπολογισμοί ειδοποιούν με βάση καθυστερημένα δεδομένα χρέωσης· δεν σταματούν τις δαπάνες.

```bicep
param budgetStartDate string

@description('Enable cost management alerts')
param enableCostAlerts bool = true

resource budgetAlert 'Microsoft.Consumption/budgets@2024-08-01' = if (enableCostAlerts) {
  name: 'ai-budget-alert'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 1000
    category: 'Cost'
    notifications: {
      Actual_GreaterThan_80_Percent: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'admin@yourcompany.com'
        ]
      }
    }
  }
}
```

## Παρακολούθηση και παρατηρησιμότητα

### Ενσωμάτωση του Application Insights

Διαμορφώστε την παρακολούθηση για φόρτους εργασίας AI:

```bicep
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
  }
}

```

Το απόσπασμα πόρου προϋποθέτει το `applicationInsightsName`, `location`, καθώς και ένα υπάρχον `logAnalyticsWorkspace`. Παρέχει πόρους παρακολούθησης, αλλά δεν προσθέτει όργανα στην εφαρμογή ούτε δημιουργεί προσαρμοσμένες μετρικές.

### Προσαρμοσμένες μετρικές

Παρακολουθήστε μετρικές ειδικές για AI:

Χρησιμοποιήστε την υποστηριζόμενη [διανομή OpenTelemetry του Azure Monitor](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), όχι το παλαιού τύπου `applicationinsights` Python SDK. Εγκαταστήστε το `azure-monitor-opentelemetry`, διαμορφώστε το `APPLICATIONINSIGHTS_CONNECTION_STRING`, και αρχικοποιήστε το μία φορά κατά την εκκίνηση:

```python
from azure.monitor.opentelemetry import configure_azure_monitor
from opentelemetry import trace

configure_azure_monitor()
tracer = trace.get_tracer(__name__)

def record_request(model: str, tokens: int, latency_ms: int, success: bool):
    with tracer.start_as_current_span("AI_Model_Request") as span:
        span.set_attribute("ai.model", model)
        span.set_attribute("ai.tokens", tokens)
        span.set_attribute("ai.latency_ms", latency_ms)
        span.set_attribute("ai.success", success)
```

Αυτό δείχνει την εκπομπή χαρακτηριστικών, όχι πραγματική καταγραφή οργάνων κλήσεων μοντέλου. Τυλίξτε το πραγματικό αίτημα σε ένα span για να μετρήσετε τη διάρκειά του· εξετάστε το `dependencies`/`traces` στο Application Insights. Μην αποστέλλετε προτροπές, απαντήσεις, κλειδιά ή ακατέργαστα μηνύματα εξαιρέσεων που περιέχουν ευαίσθητα δεδομένα.

### Έλεγχοι εύρυθμης λειτουργίας

Υλοποιήστε παρακολούθηση εύρυθμης λειτουργίας υπηρεσιών AI:

Εγκαταστήστε το `fastapi`, `uvicorn`, `httpx`, και το `azure-identity`. Ορίστε το τελικό σημείο/στις παραπάνω μεταβλητές ανάπτυξης και εκχωρήστε στον καλούντα το `Cognitive Services OpenAI User`. Αυτός ο έλεγχος **ετοιμότητας** χρησιμοποιεί το επίπεδο δεδομένων v1 του Azure OpenAI με Entra ID· πραγματοποιεί κλήση μοντέλου με χρέωση. Εκτελέστε το με `uvicorn health:app` αφού το αποθηκεύσετε ως `health.py`. Χρησιμοποιήστε ξεχωριστό, ελαφρύ έλεγχο ζωντανής λειτουργίας, περιορίστε τον ρυθμό/και αποθηκεύστε προσωρινά τα αποτελέσματα ετοιμότητας· μην εκθέτετε αυτήν τη διαδρομή δημόσια χωρίς ελέγχους πρόσβασης.

```python
# health.py
import os
from fastapi import FastAPI, HTTPException
import httpx
from azure.identity.aio import DefaultAzureCredential

app = FastAPI()

@app.get("/health/ai-models")
async def check_ai_models():
    """Check AI model availability."""
    try:
        async with DefaultAzureCredential() as credential:
            token = await credential.get_token("https://ai.azure.com/.default")
        endpoint = os.environ["AZURE_OPENAI_ENDPOINT"].rstrip("/")
        async with httpx.AsyncClient(timeout=20.0) as client:
            response = await client.post(
                f"{endpoint}/openai/v1/chat/completions",
                headers={"Authorization": f"Bearer {token.token}"},
                json={
                    "model": os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"],
                    "messages": [{"role": "user", "content": "Reply OK."}],
                    "max_completion_tokens": 4096,
                },
            )
        response.raise_for_status()
        body = response.json()
        choices = body.get("choices", [])
        if not choices or choices[0].get("finish_reason") != "stop" or not choices[0].get("message", {}).get("content"):
            raise RuntimeError("Model did not complete a text response")
        return {"status": "healthy"}
    except Exception:
        # Record sanitized internal diagnostics, not service responses/tokens.
        raise HTTPException(status_code=503, detail="AI readiness check failed") from None
```

Αναμενόμενο: `GET /health/ai-models` επιστρέφει `200 {"status":"healthy"}` όταν η διαμορφωμένη ανάπτυξη συνομιλίας είναι διαθέσιμη προς χρήση, ή `503` χωρίς να αποκαλύπτει λεπτομέρειες της υποκείμενης υπηρεσίας. Η καταχώριση αναπτύξεων είναι λειτουργία επιπέδου διαχείρισης και δεν αποτελεί έγκυρο έλεγχο εύρυθμης λειτουργίας επιπέδου δεδομένων.

## Επόμενα βήματα

1. **Δείτε τον [Οδηγό ενσωμάτωσης του Microsoft Foundry](microsoft-foundry-integration.md)** για μοτίβα ενσωμάτωσης υπηρεσιών
2. **Ολοκληρώστε το [Εργαστήριο AI](ai-workshop-lab.md)** για πρακτική εμπειρία
3. **Υλοποιήστε τις [Πρακτικές AI για παραγωγή](../chapter-08-production/production-ai-practices.md)** για εταιρικές αναπτύξεις
4. **Εξερευνήστε τον [Οδηγό αντιμετώπισης προβλημάτων AI](../chapter-07-troubleshooting/ai-troubleshooting.md)** για συνηθισμένα ζητήματα

## Πόροι

- [Διαθεσιμότητα μοντέλων Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Τεκμηρίωση του Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Κλιμάκωση του Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Βελτιστοποίηση κόστους μοντέλων AI](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Πλοήγηση κεφαλαίων:**
- **📚 Αρχική σελίδα μαθήματος**: [AZD για αρχάριους](../../README.md)
- **📖 Τρέχον κεφάλαιο**: Κεφάλαιο 2 - Ανάπτυξη με προτεραιότητα στο AI
- **⬅️ Προηγούμενο**: [Πράκτορες AI](agents.md)
- **➡️ Επόμενο**: [Εργαστήριο AI](ai-workshop-lab.md)
- **🚀 Επόμενο κεφάλαιο**: [Κεφάλαιο 3: Διαμόρφωση](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->