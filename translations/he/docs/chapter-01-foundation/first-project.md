# הפרויקט הראשון שלכם - מדריך מעשי

**ניווט בפרקים:**
- **📚 דף הבית של הקורס**: [AZD למתחילים](../../README.md)
- **📖 הפרק הנוכחי**: פרק 1 - יסודות והתחלה מהירה
- **⬅️ הקודם**: [התקנה והגדרה](installation.md)
- **➡️ הבא**: [שימוש באפליקציה משלכם](bring-your-own-app.md)
- **🚀 הפרק הבא**: [פרק 2: פיתוח בגישת AI תחילה](../chapter-02-ai-development/microsoft-foundry-integration.md)

## מבוא

ברוכים הבאים לפרויקט הראשון שלכם עם Azure Developer CLI! תפרסו אפליקציית משימות עם ממשק React, API של Node.js ו-Azure Cosmos DB. התבנית שומרת על השם ההיסטורי `todo-nodejs-mongo`; התשתית הנוכחית שלה משתמשת ב-Cosmos DB for NoSQL, לכן בדקו את קובץ README שהורדתם ואת `infra/` במקום להסיק מהשם באיזה API של מסד הנתונים מדובר.

> נבדק מול `azd 1.37.2` והתבנית הציבורית בנובמבר 2026. הדוגמאות שלהלן משתמשות ב-Bash; חילוץ JSON מחייב גם את `jq`. פריסות Azure כרוכות בחיובים, ולא בוצעו במהלך הבדיקה.

> **הודעה על תבנית שהוצאה משימוש (2026-12-10):** המאגרים החיצוניים `todo-*` מאגרים
> שבהם נעשה שימוש במדריך ההיסטורי הזה הועברו לארכיון. התאימות של התלויות שלהם/וזמני הריצה
> אינה מאומתת בבדיקות הדוגמאות הנוכחיות של הקורס. לפריסה ראשונה מתוחזקת, פעלו לפי
> המדריך המקומי ל-API של Flask
> [מדריך מקומי ל-API של Flask](../../examples/container-app/simple-flask-api/README.md).
> אל תתייחסו לפקודות התבנית הישנות שלהלן כאל הנתיב המומלץ כיום.

## מטרות למידה

לאחר השלמת המדריך הזה תוכלו:
- לשלוט בתהליך אתחול פרויקט azd באמצעות תבניות
- להבין את מבנה הפרויקט וקובצי ההגדרות של Azure Developer CLI
- לבצע פריסה מלאה של אפליקציה ל-Azure, כולל הקצאת תשתית
- ליישם אסטרטגיות לעדכון אפליקציות ולפריסה מחדש
- לנהל כמה סביבות לפיתוח ולהיערכות
- ליישם שיטות לניקוי משאבים ולניהול עלויות

## תוצרי למידה

עם סיום המדריך תוכלו:
- לאתחל ולהגדיר פרויקטים של azd מתבניות באופן עצמאי
- לנווט במבני פרויקטים של azd ולשנות אותם ביעילות
- לפרוס אפליקציות מלאות ל-Azure באמצעות פקודות יחידות
- לפתור בעיות פריסה נפוצות ובעיות אימות
- לנהל כמה סביבות Azure לשלבים שונים של הפריסה
- ליישם תהליכי פריסה רציפה לעדכוני אפליקציות

## תחילת העבודה

### רשימת בדיקה לתנאים המוקדמים
- ✅ Azure Developer CLI מותקן ([מדריך התקנה](installation.md))
- ✅ אימות AZD הושלם באמצעות `azd auth login`
- ✅ Git מותקן במערכת שלכם
- ✅ Node.js 22 LTS (או גרסה נתמכת שנדרשת לתבנית שהורדתם)
- ✅ Visual Studio Code (מומלץ)

לפני שתמשיכו, הפעילו את כלי אימות ההגדרה מתיקיית השורש של המאגר:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### אימות ההגדרה
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### אימות אופציונלי של Azure CLI

```bash
az account show
```

### בדיקת גרסת Node.js
```bash
node --version
```

## שלב 1: בחירת תבנית ואתחולה

נתחיל בתבנית פופולרית של אפליקציית משימות, הכוללת ממשק React ושרת API עורפי של Node.js.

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

### מה קרה עכשיו?
- קוד התבנית הורד לתיקייה המקומית שלכם
- נוצר קובץ `azure.yaml` עם הגדרות שירותים
- קוד התשתית הוגדר בתיקייה `infra/` ספרייה
- נוצרה הגדרת סביבה

## שלב 2: היכרות עם מבנה הפרויקט

נבדוק מה azd יצר עבורנו:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

אתם אמורים לראות:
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

### קובצי מפתח שכדאי להכיר

**azure.yaml** - הליבה של פרויקט azd שלכם:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - הגדרת התשתית:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## שלב 3: התאמת הפרויקט (אופציונלי)

לפני הפריסה, תוכלו להתאים את האפליקציה:

### שינוי הממשק הקדמי
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

בצעו שינוי פשוט:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### הגדרת משתני סביבה
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

שני הערכים המותאמים האלה מדגימים אחסון מקומי בלבד. התבנית המקורית אינה משתמשת ב- `WEBSITE_TITLE` או ב- `API_VERSION`, ולכן הם לא משנים את האפליקציה. עריכת המקור המפורשת שלמעלה משנה את הכותרת המוצגת.

## שלב 4: פריסה ל-Azure

ועכשיו לחלק המלהיב - פריסת הכול ל-Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### מה קורה במהלך הפריסה?

תהליך העבודה מקצה תשתית ואורז/את הקוד ופורס אותו. ניתן להתאים את סדר הפעולות המדויק באמצעות `workflows.up` ב- `azure.yaml`; התבנית הזאת מציינת הקצאה ולאחר מכן פריסה. אל תניחו שסדר השלבים אחיד בכל התבניות.

### פלט צפוי
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## שלב 5: בדיקת האפליקציה

### גישה לאפליקציה
לחצו על כתובת ה-URL שמופיעה בפלט הפריסה, או קבלו אותה בכל עת:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### בדיקת אפליקציית המשימות
1. **הוספת פריט משימה** - לחצו על "Add Todo" והזינו משימה
2. **סימון כהושלם** - סמנו את המשימות שהושלמו
3. **מחיקת פריטים** - הסירו משימות שאינכם צריכים עוד

### ניטור האפליקציה
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ אימות הפריסה

לפני שתמשיכו, עברו על רשימת הבדיקה הקצרה הזאת כדי לוודא שהכול אכן עובד—אל תניחו ש"הפריסה הצליחה" פירושו ש"האפליקציה עובדת":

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

**הפריסה מאומתת כאשר:**
- ✅ `azd show` מציג כתובת URL נגישה של נקודת קצה
- ✅ כתובת ה-URL נפתחת בדפדפן ללא שגיאות
- ✅ התכונות העיקריות פועלות (הוספה/השלמה/מחיקת משימה)
- ✅ `azd monitor --logs` מציג בקשות נכנסות ללא שגיאות בלתי צפויות

אם אחת הבדיקות נכשלת, עברו אל [פרק 7: פתרון בעיות](../chapter-07-troubleshooting/README.md).

## שלב 6: ביצוע שינויים ופריסה מחדש

נבצע שינוי ונראה כמה קל לעדכן:

### שינוי ה-API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

הוסיפו כותרת תגובה מותאמת אישית:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### פריסת שינויי הקוד בלבד
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## שלב 7: ניהול כמה סביבות

צרו סביבת staging כדי לבדוק שינויים לפני העברה לייצור:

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

### השוואת סביבות
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## שלב 8: ניקוי משאבים

לאחר שתסיימו להתנסות, נקו את המשאבים כדי להימנע מחיובים מתמשכים:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## אפליקציה קלאסית לעומת אפליקציה מבוססת AI: אותו תהליך עבודה

הרגע פרסתם אפליקציית אינטרנט מסורתית. אבל מה אם תרצו לפרוס אפליקציה מבוססת AI במקום זאת—למשל, אפליקציית צ'אט שמגובה ב-Microsoft Foundry Models?

החדשות הטובות: **תהליך העבודה זהה.**

| שלב | אפליקציית משימות קלאסית | אפליקציית צ'אט מבוססת AI |
|------|-----------------|-------------|
| אתחול (תיקייה ריקה) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| אימות | `azd auth login` | `azd auth login` |
| פריסה | `azd up` | `azd up` |
| ניטור | `azd monitor` | `azd monitor` |
| ניקוי | `azd down --force --purge` | `azd down --force --purge` |

פקודות מחזור החיים זהות, אך התנאים המוקדמים שונים. תבנית AI עשויה לדרוש גישה למודלים, מכסה אזורית, קליטת נתונים והגדרות נוספות. קראו את קובץ README שלה לפני הפריסה; `azd up` אינו יכול לספק הרשאות או מכסה חסרות.

זהו עקרון הליבה של azd: **תהליך עבודה אחד, כל עומס עבודה.** המיומנויות שתרגלתם במדריך הזה—אתחול, פריסה, ניטור, פריסה מחדש וניקוי—ישימות באותה מידה גם לאפליקציות AI ולסוכנים.

---

## מה למדתם

כל הכבוד! הצלחתם:
- ✅ לאתחל פרויקט azd מתבנית
- ✅ להכיר את מבנה הפרויקט ואת קובצי המפתח
- ✅ לפרוס אפליקציה מלאה ל-Azure
- ✅ לשנות קוד ולפרוס מחדש
- ✅ לנהל כמה סביבות
- ✅ לנקות משאבים

## 🎯 תרגילי אימות מיומנויות

### תרגיל 1: פריסת תבנית אחרת (15 דקות)
**מטרה**: להפגין שליטה בתהליך האתחול והפריסה של azd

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

**קריטריוני הצלחה:**
- [ ] האפליקציה נפרסת ללא שגיאות
- [ ] ניתן לגשת לכתובת ה-URL של האפליקציה בדפדפן
- [ ] האפליקציה פועלת כראוי (הוספה/הסרת משימות)
- [ ] כל המשאבים נוקו בהצלחה

### תרגיל 2: התאמת ההגדרות (20 דקות)
**מטרה**: לתרגל אחסון מקומי של ערכי סביבה בלי לבלבל בינו לבין הגדרות זמן ריצה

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

**קריטריוני הצלחה:**
- [ ] הסביבה המותאמת אישית נוצרה בהצלחה
- [ ] משתני הסביבה הוגדרו וניתן לאחזר אותם
- [ ] `azd env get-value APP_TITLE` מציג `My Custom Todo App`
- [ ] אפשר להסביר מדוע הערכים האלה אינם משנים את האפליקציה המקורית, אלא אם הקוד/או התשתית משתמשים בהם

### תרגיל 3: תהליך עבודה עם כמה סביבות (25 דקות)
**מטרה**: לשלוט בניהול סביבות ובאסטרטגיות פריסה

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

**קריטריוני הצלחה:**
- [ ] נוצרו שתי סביבות עם הגדרות שונות
- [ ] שתי הסביבות נפרסו בהצלחה
- [ ] אפשר לעבור בין סביבות באמצעות `azd env select`
- [ ] משתני הסביבה שונים בין הסביבות
- [ ] שתי הסביבות נוקו בהצלחה

## 📊 ההתקדמות שלכם

**הזמן שהושקע**: ~60-90 דקות  
**מיומנויות שנרכשו**:
- ✅ אתחול פרויקט מבוסס תבנית
- ✅ הקצאת משאבי Azure
- ✅ תהליכי פריסת אפליקציות
- ✅ ניהול סביבות
- ✅ ניהול הגדרות
- ✅ ניקוי משאבים וניהול עלויות

**השלב הבא**: אתם מוכנים ל [מדריך ההגדרות](../chapter-03-configuration/configuration.md) כדי ללמוד תבניות הגדרה מתקדמות!

## פתרון בעיות נפוצות

### שגיאות אימות
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### כשלים בפריסה
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### התנגשויות בשמות משאבים
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### יציאה/בעיות רשת
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## השלבים הבאים

כעת, לאחר שהשלמתם את הפרויקט הראשון, תוכלו להעמיק בנושאים המתקדמים האלה:

### 1. התאמת התשתית
- [תשתית כקוד](../chapter-04-infrastructure/provisioning.md)
- [הוספת תשתית למסד נתונים](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. הגדרת CI/ו-CD
- [מדריך פריסה](../chapter-04-infrastructure/deployment-guide.md) - תהליכי CI/ו-CD מלאים
- [התיעוד של Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - הגדרת צינורות

### 3. שיטות עבודה מומלצות לייצור
- [מדריך פריסה](../chapter-04-infrastructure/deployment-guide.md) - אבטחה, ביצועים וניטור

### 4. היכרות עם תבניות נוספות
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

## משאבים נוספים

### חומרי למידה
- [התיעוד של Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [מרכז הארכיטקטורה של Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [מסגרת Azure Well-Architected](https://learn.microsoft.com/en-us/azure/well-architected/)

### קהילה ותמיכה
- [Azure Developer CLI ב-GitHub](https://github.com/Azure/azure-dev)
- [קהילת המפתחים של Azure](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### תבניות ודוגמאות
- [גלריית התבניות הרשמית](https://azure.github.io/awesome-azd/)
- [תרומות תבניות מהקהילה](https://github.com/Azure/awesome-azd)
- [מקור תבנית המשימות](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**כל הכבוד על השלמת פרויקט azd הראשון שלכם!** אתם מוכנים כעת לבנות ולפרוס אפליקציות מדהימות ב-Azure בביטחון.

---

**ניווט בפרקים:**
- **📚 דף הבית של הקורס**: [AZD למתחילים](../../README.md)
- **📖 הפרק הנוכחי**: פרק 1 - יסודות והתחלה מהירה
- **⬅️ הקודם**: [התקנה והגדרה](installation.md)
- **➡️ הבא**: [שימוש באפליקציה משלכם](bring-your-own-app.md)
- **🚀 הפרק הבא**: [פרק 2: פיתוח בגישת AI תחילה](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->