# פריסת מודלי AI באמצעות Azure Developer CLI

**ניווט בפרקים:**
- **📚 דף הבית של הקורס**: [AZD למתחילים](../../README.md)
- **📖 הפרק הנוכחי**: פרק 2 - פיתוח בגישה של AI תחילה
- **⬅️ הקודם**: [סוכני AI](agents.md)
- **➡️ הבא**: [מעבדת סדנת AI](ai-workshop-lab.md)
- **🚀 הפרק הבא**: [פרק 3: תצורה](../chapter-03-configuration/configuration.md)

מדריך זה מספק הוראות מקיפות לפריסת מודלי AI באמצעות תבניות AZD, מבחירת המודל ועד לדפוסי פריסה בסביבת ייצור.

> **סקירת המהדורה (2026-11-04):** השינויים הרלוונטיים ב-CLI נבדקו מול `azd` `1.37.2`; זמינות המודלים, הגרסאות והמכסות עדיין תלויות באזור ובמינוי. `azd deploy --timeout <seconds>` קובע את חלון הפריסה של השירות, ואינו מבטיח הפעלה של סוכן. ראו את [הערות המהדורה העדכניות וההנחיות להעברת AI](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **רענון מודלים (2026-12-10):** הדוגמאות שלהלן משתמשות במודלים GA שאומתו בקטלוג,
> ולא בגרסאות GPT-4.1 שמסומנות כעת כ- `Legacy`. בדקו את מחזור החיים **ואת** ה-SKU/והמכסה לפני
> כל פריסה; אל תכללו גרסאות מדור קודם, שהוצאו משימוש או שפרשו. לפרויקט מלא ללא סיסמה וללקוח v1 עדכני, השתמשו ב-
> ב
> [דוגמת הצ'אט המקומית](../../examples/azure-openai-chat/README.md).

## תוכן העניינים

- [אסטרטגיית בחירת מודל](#model-selection-strategy)
- [תצורת AZD למודלי AI](#azd-configuration-for-ai-models)
- [דפוסי פריסה](#deployment-patterns)
- [ניהול מודלים](#model-management)
- [שיקולים לסביבת ייצור](#production-considerations)
- [ניטור ויכולת תצפית](#monitoring-and-observability)

## אסטרטגיית בחירת מודל

### מודלי Azure OpenAI ב-Microsoft Foundry

בחרו את המודל המתאים לתרחיש השימוש שלכם:

הצהירו על פריסות מודלים ב-Bicep (להלן), ולא ב- `services.*.config.AZURE_OPENAI_MODELS` הגדרות שרירותיות. AZD אינו מפרש הגדרה כזו כרשימה של משאבי מודל. ה- `project` של שירות מפנה לקוד המקור של היישום, ולא ל- `infra/` ספרייה שלו.

הדוגמאות משתמשות ב- `gpt-5.4-mini` גרסה **`2026-03-17`**, `gpt-6.1-sol` גרסה
**`2026-09-29`**, וגרסה להטמעה **`1`**. הן הופיעו כ-
`GenerallyAvailable` ב-East US 2 בעת הבדיקה. אשרו כל גרסת מודל מדויקת
ואת ה-SKU של הפריסה באזור שלכם/ובחשבון שלכם לפני ההקצאה.

### תכנון קיבולת מודלים

| סוג מודל | תרחיש שימוש | דרישת אסימונים להמחשה | שיקולי עלות |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | צ'אט, שאלות ותשובות | 10,000-50,000 אסימונים לדקה | בצעו השוואת עלות ואיכות עבור העומס שלכם |
| gpt-6.1-sol | משימות מורכבות | 20,000-100,000 אסימונים לדקה | העריכו את שיפור האיכות מול עלות האסימונים |
| text-embedding-3-large | חיפוש, RAG | 30,000-120,000 אסימונים לדקה | קחו בחשבון גם תעבורת קליטה וגם תעבורת שאילתות |
| Whisper | דיבור לטקסט | תכננו לפי משך השמע ומגבלות הבקשות | אל תיישמו נוסחת קיבולת TPM של מודל טקסט |

TPM פירושו אסימונים לדקה. ARM `sku.capacity` משתמש ב- **יחידות ספציפיות למודל/ול-SKU**,
ולא ב-TPM גולמי. אל תניחו שיחידה אחת תמיד שווה ל-1,000 TPM במודל הסקה מודרני
. בדקו את TPM ליחידה ואת RPM ליחידה מול
[תיעוד המכסות](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
הטווחים האלה מציגים דרישה להמחשה, ואינם המלצות לקביעת גודל.

## תצורת AZD למודלי AI

### תצורת תבנית Bicep

צרו פריסות מודלים באמצעות תבניות Bicep:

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

זוהי דוגמה לתשתית **פיתוח בהיקף של קבוצת משאבים**, ולא תבנית יישום AZD מלאה. החשבון מאפשר גישה דרך הרשת הציבורית ודורש אימות RBAC של Entra ID/באמצעות (`Cognitive Services OpenAI User` עבור קוראים). סביבת ייצור דורשת נקודת קצה פרטית, DNS וקישוריות יישומים כמתואר בפרק 8. AZD זקוק גם למיפוי פרמטרים של תבנית ראשית/ולמשאבים של מארח היישום; השתמשו בדוגמה עובדת לצורך פריסה מלאה.

### משתני סביבה

הגדירו את סביבת היישום שלכם:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

אלה שמות שהיישום מגדיר; חברו אותם לתצורת המארח שלכם. נקודת הקצה v1 של Azure OpenAI שבה נעשה שימוש בבדיקת התקינות שלהלן אינה דורשת את פרמטר השאילתה המתוארך `api-version` ; לקוחות ישנים יותר `AzureOpenAI` כן דורשים אותו, לכן פעלו לפי דור ה-API שבו משתמש היישום שלכם.

## דפוסי פריסה

### דפוס 1: פריסה באזור יחיד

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

מתאים ל:
- פיתוח ובדיקות
- יישומים לשוק יחיד
- מיטוב עלויות

### דפוס 2: פריסה במספר אזורים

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

מאפייני החשבון שהושמטו/יש לספק את ה-SKU; לא ניתן לפרוס את הקטע הזה כפי שהוא. פרסו מודלים בכל חשבון וממשו ניתוב/בקרות מעבר לגיבוי ושהיית נתונים בנפרד.

מתאים ל:
- יישומים גלובליים
- דרישות לזמינות גבוהה
- חלוקת עומסים

### דפוס 3: פריסה היברידית

שלבו מודלים של Microsoft Foundry עם שירותי AI אחרים:

הקטעים הבאים מניחים שהשמות וה- `location` מסופקים בתבנית המכילה אותם.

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

## ניהול מודלים

### ניהול גרסאות

עקבו אחר גרסאות המודלים בתצורת היישום או ב-IaC. JSON זה הוא דוגמה שהוגדרה על ידי היישום **להמחשה**, ולא סכמת מודלים מובנית של AZD; יש לממש ולפרוס במפורש אפשרות חלופית:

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

### עדכוני מודלים

השתמשו ב-hook של AZD לבדיקת זמינות לקריאה בלבד, ואז עדכנו את IaC והקצו את התשתית:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

הריצו את `azd up` **מחוץ ל-** hook כדי להחיל שינויים בתשתית המודלים ולפרוס קוד. לעולם אל תקראו ל- `azd deploy` מתוך `predeploy` hook: הוא מפעיל מחדש באופן רקורסיבי את אותו hook. `azd deploy --timeout 1800` מאריך את הזמן הקצוב לפריסת יישום; הוא אינו מעדכן משאבי Bicep.

### בדיקת/A/B

המשאב להמחשה שלהלן בוחר שם פריסה וקיבולת; הוא יוצר **פריסה אחת** ולא בדיקת A//B. לצורך ניסוי אמיתי, הקצו שני משאבי פריסה נפרדים, נתחו חלק מבוקר מהבקשות לכל אחד מהם והשוו איכות, זמן השהיה ועלות. הוא מניח שימוש ב- `openAi` מדוגמת החשבון:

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

## שיקולים לסביבת ייצור

### תכנון קיבולת

חשבו את הקיבולת הנדרשת על סמך דפוסי השימוש:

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

תוצאה צפויה: `Required capacity: 9100 TPM`. חלקו ב-/של ה-SKU של המודל שנבחר,
ב-TPM ליחידה המתועד, עגלו כלפי מעלה ואמתו את אומדן ה-RPM והגבלת קצב השירות,
כולל תקציב הפלט המבוקש. אומדן זה אינו מבטיח שלא תחול הגבלת קצב.

### תצורת שינוי קנה מידה אוטומטי

הגדירו שינוי קנה מידה אוטומטי עבור Container Apps:

**משאב חלקי:** מזגו את `template.scale` ההגדרות לתוך Container App מלא הכולל מיקום, סביבה מנוהלת, תמונת קונטיינר, משאבים וכניסה. שינוי קנה המידה של העתקים אינו מגדיל את מכסת המודל.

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

### מיטוב עלויות

הטמיעו בקרות עלויות:

**משאב תקציב להמחשה:** הגדירו את `budgetStartDate` כיום הראשון של החודש הנוכחי ב-UTC (לדוגמה `2026-11-01T00:00:00Z` עבור סקירה זו), והחליפו את כתובת איש הקשר. תאריך ההתחלה חייב לעמוד בדרישות התאריך העדכניות של השירות. תקציבים שולחים התראות על נתוני חיוב שמגיעים בעיכוב; הם אינם עוצרים הוצאות.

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

## ניטור ויכולת תצפית

### שילוב עם Application Insights

הגדירו ניטור עבור עומסי עבודה של AI:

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

קטע המשאב מניח שקיים `applicationInsightsName`, `location`וכן `logAnalyticsWorkspace`. הוא מקצה משאבי ניטור, אך אינו מוסיף מכשור לאפליקציה ואינו יוצר מדדים מותאמים אישית.

### מדדים מותאמים אישית

עקבו אחר מדדים ייחודיים ל-AI:

השתמשו ב- [הפצת Azure Monitor OpenTelemetry הנתמכת](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), ולא ב- `applicationinsights` ערכת ה-SDK של Python הישנה. התקינו את `azure-monitor-opentelemetry`, הגדירו את `APPLICATIONINSIGHTS_CONNECTION_STRING`, ואתחלו פעם אחת בעת ההפעלה:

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

הדבר מדגים פליטת מאפיינים, ולא הוספת מכשור בפועל לקריאות מודל. עטפו את הבקשה האמיתית ב-span כדי למדוד את משכה; בדקו את `dependencies`/`traces` ב-Application Insights. אל תשלחו הנחיות, תגובות, מפתחות או הודעות חריגה גולמיות המכילות מידע רגיש.

### בדיקות תקינות

הטמיעו ניטור תקינות של שירותי AI:

התקינו את `fastapi`, `uvicorn`, `httpx`, ואת `azure-identity`. הגדירו את נקודת הקצה/במשתני הפריסה שלעיל והעניקו למתקשר `Cognitive Services OpenAI User`. בדיקת **המוכנות** משתמשת במישור הנתונים v1 של Azure OpenAI עם Entra ID; היא מבצעת קריאה למודל הכרוכה בתשלום. הריצו באמצעות `uvicorn health:app` לאחר שמירת הקובץ בשם `health.py`. השתמשו בבדיקת חיות נפרדת וקלה, הגבילו קצב/ושמרו תוצאות בדיקת מוכנות במטמון; אל תחשפו את הנתיב הזה לציבור ללא בקרות גישה.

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

צפוי: `GET /health/ai-models` מחזיר `200 {"status":"healthy"}` כאשר פריסת הצ'אט שהוגדרה זמינה לשימוש, או `503` מבלי לחשוף פרטים מהשירות במעלה הזרם. הצגת רשימת פריסות היא פעולת מישור הניהול ואינה בדיקת תקינות תקפה של מישור הנתונים.

## השלבים הבאים

1. **עיינו ב- [מדריך השילוב של Microsoft Foundry](microsoft-foundry-integration.md)** לקבלת דפוסי שילוב שירותים
2. **השלימו את [מעבדת סדנת AI](ai-workshop-lab.md)** כדי להתנסות באופן מעשי
3. **הטמיעו את [שיטות העבודה המומלצות ל-AI בסביבת ייצור](../chapter-08-production/production-ai-practices.md)** לפריסות ארגוניות
4. **עיינו ב- [מדריך לפתרון בעיות ב-AI](../chapter-07-troubleshooting/ai-troubleshooting.md)** לקבלת פתרונות לבעיות נפוצות

## משאבים

- [זמינות מודלי Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [תיעוד Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [שינוי קנה מידה של Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [מיטוב עלויות של מודלי AI](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**ניווט בפרקים:**
- **📚 דף הבית של הקורס**: [AZD למתחילים](../../README.md)
- **📖 הפרק הנוכחי**: פרק 2 - פיתוח בגישה של AI תחילה
- **⬅️ הקודם**: [סוכני AI](agents.md)
- **➡️ הבא**: [מעבדת סדנת AI](ai-workshop-lab.md)
- **🚀 הפרק הבא**: [פרק 3: תצורה](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->