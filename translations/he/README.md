# AZD למתחילים: מסע למידה מובנה

![AZD למתחילים](../../translated_images/he/azdbeginners.5527441dd9f74068.webp) 

[![עוקבים ב-GitHub](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![מזלגות ב-GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![כוכבים ב-GitHub](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Discord של Azure](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Discord של Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### תרגומים אוטומטיים (תמיד מעודכן)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[ערבית](../ar/README.md) | [בנגלית](../bn/README.md) | [בולגרית](../bg/README.md) | [בורמזית (מיאנמר)](../my/README.md) | [סינית (מפושטת)](../zh-CN/README.md) | [סינית (מסורתית, הונג קונג)](../zh-HK/README.md) | [סינית (מסורתית, מקאו)](../zh-MO/README.md) | [סינית (מסורתית, טאיוואן)](../zh-TW/README.md) | [קרואטית](../hr/README.md) | [צ'כית](../cs/README.md) | [דנית](../da/README.md) | [הולנדית](../nl/README.md) | [אסטונית](../et/README.md) | [פינית](../fi/README.md) | [צרפתית](../fr/README.md) | [גרמנית](../de/README.md) | [יוונית](../el/README.md) | [עברית](./README.md) | [הינדי](../hi/README.md) | [הונגרית](../hu/README.md) | [אינדונזית](../id/README.md) | [איטלקית](../it/README.md) | [יפנית](../ja/README.md) | [קנאדה](../kn/README.md) | [חמרית](../km/README.md) | [קוריאנית](../ko/README.md) | [ליטאית](../lt/README.md) | [מלאית](../ms/README.md) | [מלאיאלאם](../ml/README.md) | [מראטהית](../mr/README.md) | [נפאלית](../ne/README.md) | [פידג'ין ניגרי](../pcm/README.md) | [נורווגית](../no/README.md) | [פרסית (פרסית)](../fa/README.md) | [פולנית](../pl/README.md) | [פורטוגזית (ברזיל)](../pt-BR/README.md) | [פורטוגזית (פורטוגל)](../pt-PT/README.md) | [פונג'אבי (גורמוקי)](../pa/README.md) | [רומנית](../ro/README.md) | [רוסית](../ru/README.md) | [סרבית (קירילית)](../sr/README.md) | [סלובקית](../sk/README.md) | [סלובנית](../sl/README.md) | [ספרדית](../es/README.md) | [סווהילית](../sw/README.md) | [שוודית](../sv/README.md) | [טגאלוג (פיליפינית)](../tl/README.md) | [טמילית](../ta/README.md) | [טלוגו](../te/README.md) | [תאית](../th/README.md) | [טורקית](../tr/README.md) | [אוקראינית](../uk/README.md) | [אורדו](../ur/README.md) | [וייטנאמית](../vi/README.md)

> **מעדיפים לשכפל למחשב המקומי?**
>
> המאגר הזה כולל תרגומים ליותר מ-50 שפות, מה שמגדיל משמעותית את נפח ההורדה. כדי לשכפל בלי התרגומים, השתמשו ב-sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> כך תקבלו את כל מה שנחוץ להשלמת הקורס, בהורדה מהירה בהרבה.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 מה חדש ב-azd היום

> **קו בסיס לאימות הדוגמאות (2026-12-10):** הגרסה היציבה העדכנית ביותר של הליבה היא
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> בגרסה זו שונתה החלפת משתני סביבה כך שתשמר מרכאות, לוכסנים הפוכים,
> ושורות חדשות בפרמטרים של Bicep/ו-Terraform. יש להריץ מחדש צינורות קיימים
> `azd pipeline config` ולבדוק את השינויים שנוצרו. התמיכה החדשה ב-
> `azd infra generate` ספקי הרחבות נותרת **בתצוגה מקדימה**.
> עיינו ב- [רישום אימות הדוגמאות](examples/VALIDATION.md) כדי לראות מה נבדק בפועל
> ; סקירת גרסה אינה הוכחה לפריסה מוצלחת בענן.

### מה מלמדות בדיקות הדוגמאות מדצמבר על הלמידה שלכם

התחילו עם [ארבע דוגמאות היישומים המקומיות](examples/README.md)שכוללות
ראיות אימות מתוארכות המבוססות על Azure. גם מלאי קמעונאי וקריאות הטמעה
עברו בהצלחה, אך הפריסה הקמעונאית המלאה בכמה אזורים עדיין חסומה;
המכולות שלה הן מצייני מקום, ולא יישום רב-סוכני פעיל.

תמונת dev-container המלאה של Bookworm [של](docs/chapter-01-foundation/dev-containers.md)
נבנית. ברירת המחדל של post-create נתקלה בכשלי TLS מול PyPI הציבורי ברשת האימות;
מראה מפורש שאומת באמצעות אישור השלים את ההגדרה. מבין עשרה
מאגרי קוד חיצוניים מקובעים, 11 מתוך 20 בדיקות בניית רכיבים/הושלמו ותשע
עדיין חסומות. תוצאות אלה אינן מאשרות פריסות Azure חיצוניות.
היעזרו ב- [מדריך הלימוד](resources/study-guide.md) למסלול תרגול וב-
[רישום האימות](examples/VALIDATION.md) כדי לראות ראיות ומגבלות מדויקות.

> 📌 **עדכון זמינות כללית של Foundry (2026-11-09):** החבילה **`microsoft.foundry` 1.0 זמינה כעת באופן כללי**, הוכרז ב- [5 בנובמבר 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). השתמשו ב- **`azd >= 1.37.0`** והתקינו אותה באמצעות `azd ext install microsoft.foundry`. היעזרו ב- [מדריך העבודה עם סוכן מתארח](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) להגדרה, לבדיקה מקומית ולפריסה. עדכון זה מבוסס על הנחיות שפורסמו, ולא על פריסת Azure פעילה; זמינותה הכללית של החבילה אינה הופכת כל תכונה אופציונלית, הרחבה או SDK לזמינים באופן כללי.

Azure Developer CLI תומך בסוגי יישומים רבים, כולל אפליקציות אינטרנט, ממשקי API וסוכני AI, באמצעות מארחים, תבניות והרחבות נתמכים.

הנה המשמעות עבורכם:

- **חבילה זמינה כללית לפיתוח עם Foundry.** `microsoft.foundry` מתקינה שבע הרחבות ליבה, כולל סוכנים, פרויקטים ו-Agent Inspector. קוד הסוכן והגדרות הפריסה נשארים יחד בתוך `azure.yaml`.
- **בדקו מקומית, ואז פרסו את הקוד.** השתמשו ב- `azd ai agent init --deploy-mode code`, `azd provision`, ב- `azd ai agent run` כדי לבדוק בקשות ותגובות מקומיות. לאחר מכן השתמשו ב- `azd deploy` לבנייה מרוחקת ב-Foundry, ללא צורך בבניית מכולה מקומית.
- **מדדו איכות בנפרד.** התקינו את **`azure.ai.evaluations`** עבור `azd ai eval generate`, `init`, ואת `run start`; היא אינה כלולה בחבילה. שמרו מערכי נתונים ומדדי הערכה שעברו בדיקה יחד עם הקוד. בפרויקטים ישנים, פעלו לפי [מדריך ההעברה של הערכה ואופטימיזציה](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **השתמשו מחדש בהגדרות בתהליכי CI/ו-CD.** לאחר הצלחה של `azd up`, הגדירו צינור באמצעות `azd pipeline config`. התקינו את החבילה בסוכן הריצה ושמרו את הגדרות האימות והסביבה שנוצרו.
- **שיפורים בשימוש היומיומי.** גרסאות אחרונות הפכו את `azd init` לניתנת להרצה חוזרת בבטחה (()), פינו אוטומטית אסימונים שפג תוקפם והוסיפו `azd auth login` הנחיית הגדרה ידידותית `azd tool` בהפעלה הראשונה.
- **תהליך העבודה המרכזי לא השתנה.** בין אם אתם פורסים אפליקציית משימות, מיקרו-שירות או פתרון AI רב-סוכני, הפקודות זהות.

> **הערה למשתמשי Aspire:** Microsoft מכנה כעת את המוצר בפשטות **Aspire** (שנקרא בעבר ".NET Aspire"). התמיכה של azd ב-Aspire לא השתנתה — עודכן רק השם.

אם כבר השתמשתם ב-azd, התמיכה ב-AI היא הרחבה טבעית — לא כלי נפרד או מסלול מתקדם. אם אתם מתחילים מאפס, תלמדו תהליך עבודה אחד שמתאים לכל דבר.

---

## 🚀 מהו Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** הוא כלי שורת פקודה נוח למפתחים, שמקל על פריסת יישומים ל-Azure. במקום ליצור ולחבר ידנית עשרות משאבי Azure, אפשר לפרוס יישומים שלמים בפקודה אחת.

### הקסם של `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

התבנית מספקת את היישום ואת תצורת התשתית. פריסה מוצלחת עדיין דורשת שירותים נתמכים,/מודלים, מכסה והרשאות מספקות, קלטים נכונים ואימות של היישום שנפרס. `azd up` אינה הופכת תבנית באופן אוטומטי למאובטחת, תואמת לתקנות או מוכנה לייצור.

---

## ❓ Azure Developer CLI לעומת Azure CLI: מה ההבדל?

זו השאלה הנפוצה ביותר שמתחילים שואלים. הנה התשובה הפשוטה:

| תכונה | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **מטרה** | ניהול של משאבי Azure בודדים | פריסת יישומים שלמים |
| **גישה** | התמקדות בתשתית | התמקדות ביישום |
| **דוגמה** | `az webapp create --name myapp...` | `azd up` |
| **עקומת למידה** | צריך להכיר שירותי Azure | צריך להכיר רק את האפליקציה שלכם |
| **מתאים במיוחד ל-** | DevOps ותשתיות | מפתחים ואבות-טיפוס |

### אנלוגיה פשוטה

- **Azure CLI** דומה להצטיידות בכל הכלים לבניית בית — פטישים, מסורים ומסמרים. אפשר לבנות כל דבר, אבל צריך להכיר את מלאכת הבנייה.
- **Azure Developer CLI** דומה לשכירת קבלן — מתארים מה רוצים, והוא דואג לבנייה.

### מתי להשתמש בכל אחד

| תרחיש | השתמשו בזה |
|----------|----------|
| ״אני רוצה לפרוס את אפליקציית האינטרנט שלי במהירות״ | `azd up` |
| ״אני צריך ליצור חשבון אחסון בלבד״ | `az storage account create` |
| ״אני בונה יישום AI מלא״ | `azd init --template azure-search-openai-demo` |
| ״אני צריך לאתר בעיה במשאב Azure מסוים״ | `az resource show` |
| ״אני רוצה לפרוס לסביבת הייצור שהגדרתי״ | בדקו את התצורה, הגישה, העלויות ותנאי התפעול לפני `azd up --environment production` |

### הם עובדים יחד!

ל-AZD ול-Azure CLI יש אימות ותצורה נפרדים. השתמשו ב- `azd auth login` עבור AZD, וב- `az login` כאשר hook או פקודת אבחון דורשים במפורש את Azure CLI. אפשר להשתמש בשניהם:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 מצאו תבניות ב-Awesome AZD

אל תתחילו מאפס! **Awesome AZD** הוא אוסף קהילתי של תבניות מוכנות לפריסה:

| משאב | תיאור |
|----------|-------------|
| 🔗 [**הגלריה של Awesome AZD**](https://azure.github.io/awesome-azd/) | עיינו ביותר מ-200 תבניות עם פריסה בלחיצה אחת |
| 🔗 [**שליחת תבנית**](https://github.com/Azure/awesome-azd/issues) | תרמו לקהילה תבנית משלכם |
| 🔗 [**מאגר GitHub**](https://github.com/Azure/awesome-azd) | תנו כוכב ועיינו בקוד המקור |

### תבניות AI פופולריות מ-Awesome AZD

בחרו תבנית אחת והפעילו אותה בספרייה ריקה משלה; הפקודות שלהלן הן חלופות. התו `.` מאתחל את הספרייה.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 מתחילים בשלושה שלבים

לפני שמתחילים, ודאו שהמחשב שלכם מוכן לתבנית שברצונכם לפרוס:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

אם בדיקה נדרשת כלשהי נכשלת, תקנו זאת תחילה ואז המשיכו להתחלה המהירה.

### שלב 1: התקנת AZD (2 דקות)

**Windows:**
```powershell
winget install microsoft.azd
```

**macOS:**
```bash
brew tap azure/azd && brew install azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

### שלב 2: אימות עבור AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

אם אינכם בטוחים באיזו אפשרות לבחור, פעלו לפי תהליך ההגדרה המלא שב- [התקנה והגדרה](docs/chapter-01-foundation/installation.md#authentication-setup).

### שלב 3: פריסת האפליקציה הראשונה שלך

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

צפוי: HTTP 200 עם `"status": "healthy"`. הודעה על השלמת הפריסה
לבדה אינה הוכחה שהאפליקציה פועלת. התבנית הישנה `todo-nodejs-mongo`
הועברה לארכיון; למדריך המהיר הזה השתמשו בדוגמה המקומית המתוחזקת.

### ניקוי משאבים (אל תשכחו!)

```bash
# Review the resources before confirming their removal
azd down
```

הפעילו את הניקוי מתוך תיקיית הדוגמה שנבחרה, ובדקו את הסביבה המדויקת
ואת קבוצת המשאבים לפני האישור. ודאו שהמשאבים הוסרו ב-Azure; שליחת בקשת
מחיקה אינה מעידה שהמחיקה הושלמה. למשאבי Foundry שנעשה בהם שימוש חוזר ולפריסות ARM של קמעונאות
נדרשת בדיקת ניקוי [משלהם](examples/README.md#cleanup).
אל תכללו אישורים, מזהי חשבונות פרטיים/ומזהי משאבים, או ייצואי סביבה
בקומיטים, בדיווחי בעיות או בבקשות משיכה.

---

## 📚 כיצד להשתמש בקורס הזה

הקורס הזה מיועד ללמידה **הדרגתית** - התחילו במקום שנוח לכם והתקדמו בקצב שלכם:

| הניסיון שלכם | התחילו כאן |
|-----------------|------------|
| **חדשים לגמרי ב-Azure** | [פרק 1: יסודות](#-chapter-1-foundation--quick-start) |
| **מכירים את Azure, חדשים ב-AZD** | [פרק 1: יסודות](#-chapter-1-foundation--quick-start) |
| **רוצים לפרוס אפליקציות AI** | [פרק 2: פיתוח שמתמקד ב-AI](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **רוצים להתנסות מעשית** | [🎓 סדנה אינטראקטיבית](workshop/README.md) - מעבדה מודרכת של 3–4 שעות |
| **זקוקים לדפוסים לסביבת ייצור** | [פרק 8: ייצור וארגונים](#-chapter-8-production--enterprise-patterns) |

### הגדרה מהירה

1. **צרו Fork למאגר הזה**: [![Forks של GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **שכפלו אותו**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **קבלו עזרה**: [קהילת Azure ב-Discord](https://discord.com/invite/ByRwuEEgH4)

> **מעדיפים לשכפל למחשב המקומי?**

> המאגר הזה כולל יותר מ-50 תרגומים לשפות שונות, דבר שמגדיל משמעותית את גודל ההורדה. כדי לשכפל בלי התרגומים, השתמשו ב-sparse checkout:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> כך תקבלו את כל הדרוש להשלמת הקורס, בהורדה מהירה הרבה יותר.


## סקירת הקורס

שלטו ב-Azure Developer CLI (azd) באמצעות פרקים מובנים שנועדו ללמידה הדרגתית. **דגש מיוחד על פריסת אפליקציות AI עם שילוב Microsoft Foundry.**

### מדוע הקורס הזה חיוני למפתחים מודרניים

מפתחים הפורסים עומסי עבודה של AI זקוקים לרוב להדרכה בנושאים הבאים:
- ארכיטקטורות AI מורכבות מרובות שירותים
- שיטות מומלצות לפריסת AI בסביבת ייצור  
- שילוב והגדרה של שירותי Azure AI
- מיטוב עלויות של עומסי עבודה של AI
- פתרון בעיות פריסה ייחודיות ל-AI

### יעדי למידה

לאחר השלמת הקורס המובנה הזה, תוכלו:
- **לשלוט ביסודות AZD**: מושגי יסוד, התקנה והגדרה
- **לפרוס אפליקציות AI**: להשתמש ב-AZD עם שירותי Microsoft Foundry
- **ליישם תשתית כקוד**: לנהל משאבי Azure באמצעות תבניות Bicep
- **לפתור בעיות בפריסות**: לפתור בעיות נפוצות ולאתר תקלות
- **למטב לסביבת ייצור**: אבטחה, התאמה להיקף, ניטור וניהול עלויות
- **לבנות פתרונות מרובי סוכנים**: לפרוס ארכיטקטורות AI מורכבות

## לפני שמתחילים: חשבונות, גישה והנחות

לפני שתתחילו בפרק 1, ודאו שהדברים הבאים מוכנים. שלבי ההתקנה בהמשך המדריך מניחים שהיסודות האלה כבר טופלו.

- **מינוי Azure**: אפשר להשתמש במינוי קיים מהעבודה או בחשבון האישי שלכם, או ליצור [גרסת ניסיון בחינם](https://aka.ms/azurefreetrial) כדי להתחיל.
- **הרשאה ליצור משאבי Azure**: ברוב התרגילים, נדרשת לפחות הרשאת **Contributor** במינוי היעד או בקבוצת המשאבים. בפרקים מסוימים עשויה להידרש גם הרשאה ליצור קבוצות משאבים, זהויות מנוהלות והקצאות RBAC.
- [**חשבון GitHub**](https://github.com): הוא שימושי ליצירת Fork של המאגר, למעקב אחר השינויים שלכם ולשימוש ב-GitHub Codespaces בסדנה.
- **דרישות מקדימות להפעלת התבניות**: תבניות מסוימות זקוקות לכלים מקומיים, כמו Node.js,‏ Python,‏ Java או Docker. הפעילו את כלי אימות ההגדרה לפני שתתחילו, כדי לזהות כלים חסרים מבעוד מועד.
- **היכרות בסיסית עם מסוף הפקודות**: אין צורך להיות מומחים, אבל כדאי להרגיש בנוח להריץ פקודות כגון `git clone`, `azd auth login`, וגם `azd up`.

> **עבודה במינוי ארגוני?**
> אם סביבת Azure שלכם מנוהלת בידי מנהל מערכת, ודאו מראש שאתם יכולים לפרוס משאבים במינוי או בקבוצת המשאבים שבהם אתם מתכננים להשתמש. אם לא, בקשו מינוי ארגז חול או הרשאת Contributor לפני שתתחילו.

> **חדשים ב-Azure?**
> התחילו עם גרסת הניסיון של Azure או עם מינוי בתשלום לפי שימוש בכתובת https://aka.ms/azurefreetrial כדי שתוכלו להשלים את התרגילים מתחילתם ועד סופם בלי להמתין לאישורים ברמת הדייר.

## 🗺️ מפת הקורס: ניווט מהיר לפי פרקים

לכל פרק יש README ייעודי עם יעדי למידה, התחלה מהירה ותרגילים:

| פרק | נושא | שיעורים | משך | רמת מורכבות |
|---------|-------|---------|----------|------------|
| **[פרק 1: יסודות](docs/chapter-01-foundation/README.md)** | תחילת העבודה | [יסודות AZD](docs/chapter-01-foundation/azd-basics.md) &#124; [התקנה](docs/chapter-01-foundation/installation.md) &#124; [פרויקט ראשון](docs/chapter-01-foundation/first-project.md) | 30–45 דקות | ⭐ |
| **[פרק 2: פיתוח AI](docs/chapter-02-ai-development/README.md)** | אפליקציות שמתמקדות ב-AI | [שילוב Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [סוכני AI](docs/chapter-02-ai-development/agents.md) &#124; [פריסת מודלים](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [סדנה](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1–2 שעות | ⭐⭐ |
| **[פרק 3: הגדרה](docs/chapter-03-configuration/README.md)** | אימות ואבטחה | [הגדרה](docs/chapter-03-configuration/configuration.md) &#124; [אימות ואבטחה](docs/chapter-03-configuration/authsecurity.md) | 45–60 דקות | ⭐⭐ |
| **[פרק 4: תשתית](docs/chapter-04-infrastructure/README.md)** | IaC ופריסה | [מדריך פריסה](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [הקצאת משאבים](docs/chapter-04-infrastructure/provisioning.md) | 1–1.5 שעות | ⭐⭐⭐ |
| **[פרק 5: ריבוי סוכנים](docs/chapter-05-multi-agent/README.md)** | פתרונות סוכני AI | [תרחיש קמעונאות](examples/retail-scenario.md) &#124; [דפוסי תיאום](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2–3 שעות | ⭐⭐⭐⭐ |
| **[פרק 6: הכנות לפריסה](docs/chapter-06-pre-deployment/README.md)** | תכנון ואימות | [בדיקות מקדימות](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [תכנון קיבולת](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [בחירת SKU](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | שעה אחת | ⭐⭐ |
| **[פרק 7: פתרון בעיות](docs/chapter-07-troubleshooting/README.md)** | איתור באגים ותיקון | [בעיות נפוצות](docs/chapter-07-troubleshooting/common-issues.md) &#124; [איתור באגים](docs/chapter-07-troubleshooting/debugging.md) &#124; [בעיות AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1–1.5 שעות | ⭐⭐ |
| **[פרק 8: ייצור](docs/chapter-08-production/README.md)** | דפוסים ארגוניים | [שיטות עבודה בסביבת ייצור](docs/chapter-08-production/production-ai-practices.md) | 2–3 שעות | ⭐⭐⭐⭐ |
| **[🎓 סדנה](workshop/README.md)** | מעבדה מעשית | [מבוא](workshop/docs/instructions/0-Introduction.md) &#124; [בחירה](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [אימות](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [פירוק](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [הגדרה](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [התאמה אישית](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [הסרת משאבים](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [סיכום](workshop/docs/instructions/7-Wrap-up.md) | 3–4 שעות | ⭐⭐ |

**משך הקורס הכולל:** ~10–14 שעות | **התקדמות במיומנויות:** מתחילים → מוכנים לסביבת ייצור

---

## 📚 פרקי הלימוד

*בחרו מסלול למידה בהתאם לניסיון ולמטרות שלכם*

### 🚀 פרק 1: יסודות והתחלה מהירה
**דרישות מקדימות**: מינוי Azure והיכרות בסיסית עם שורת הפקודה  
**משך**: 30–45 דקות  
**רמת מורכבות**: ⭐

#### מה תלמדו
- הבנת יסודות Azure Developer CLI
- התקנת AZD בפלטפורמה שלכם
- הפריסה המוצלחת הראשונה שלכם

#### משאבי למידה
- **🎯 התחילו כאן**: [מהו Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 תיאוריה**: [יסודות AZD](docs/chapter-01-foundation/azd-basics.md) - מושגי יסוד ומינוח
- **⚙️ הגדרה**: [התקנה והגדרה](docs/chapter-01-foundation/installation.md) - מדריכים ייעודיים לפלטפורמה
- **🛠️ התנסות מעשית**: [הפרויקט הראשון שלכם](docs/chapter-01-foundation/first-project.md) - מדריך שלב אחר שלב
- **📋 מדריך עזר מהיר**: [דף עזר לפקודות](resources/cheat-sheet.md)

#### תרגילים מעשיים
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 תוצאת הפרק**: פריסה מוצלחת של אפליקציית אינטרנט פשוטה ל-Azure באמצעות AZD

**✅ אימות הצלחה:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 השקעת זמן:** 30–45 דקות  
**📈 רמת המיומנות לאחר מכן:** יכולת לפרוס אפליקציות בסיסיות באופן עצמאי

---

### 🤖 פרק 2: פיתוח שמתמקד ב-AI (מומלץ למפתחי AI)
**דרישות מקדימות**: השלמת פרק 1  
**משך**: 1–2 שעות  
**רמת מורכבות**: ⭐⭐

#### מה תלמדו
- שילוב Microsoft Foundry עם AZD
- פריסת אפליקציות מבוססות AI
- הבנת הגדרות שירותי AI

#### משאבי למידה
- **🎯 התחילו כאן**: [שילוב Microsoft Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 סוכני AI**: [מדריך לסוכני AI](docs/chapter-02-ai-development/agents.md) - פריסת סוכנים חכמים באמצעות AZD
- **📖 דפוסים**: [פריסת מודלי AI](docs/chapter-02-ai-development/ai-model-deployment.md) - פריסה וניהול של מודלי AI
- **🛠️ סדנה**: [מעבדת סדנת AI](docs/chapter-02-ai-development/ai-workshop-lab.md) - הכנת פתרונות ה-AI שלכם לעבודה עם AZD
- **🎥 מדריך אינטראקטיבי**: [חומרי הסדנה](workshop/README.md) - למידה בדפדפן באמצעות MkDocs * סביבת DevContainer
- **📋 תבניות**: [תבניות Microsoft Foundry](#featured-microsoft-foundry-templates)
- **📝 דוגמאות**: [דוגמאות לפריסה באמצעות AZD](examples/README.md)

#### תרגילים מעשיים
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 תוצאת הפרק**: פריסה והגדרה של אפליקציית צ'אט מבוססת AI עם יכולות RAG

**✅ אימות הצלחה:**
```bash
# After Chapter 2, you should be able to:
azd init --template azure-search-openai-demo .
azd up
# Test the AI chat interface
# Ask questions and get AI-powered responses with sources
# Verify search integration works
azd monitor  # Check Application Insights shows telemetry
azd down --force --purge
```

**📊 השקעת זמן:** 1–2 שעות  
**📈 רמת המיומנות לאחר מכן:** יכולת לפרוס אפליקציות למידה מבוססות AI ולזהות דרישות נוספות למוכנות לסביבת ייצור
**💰 מודעות לעלויות:** הבנת $80-150/עלויות הפיתוח לחודש, $300-3500/עלויות הייצור לחודש

#### 💰 שיקולי עלות בפריסות AI

**סביבת פיתוח (משוער $80-150/לחודש):**
- מודלים של Microsoft Foundry (תשלום לפי שימוש): $0-50/לחודש (בהתאם לשימוש באסימונים)
- AI Search (רמת Basic): $75/לחודש
- Container Apps (צריכה): $0-20/לחודש
- אחסון (Standard): $1-5/לחודש

**סביבת ייצור (משוער $300-3,500+/לחודש):**
- מודלים של Microsoft Foundry (PTU לביצועים עקביים): $3,000+/לחודש או תשלום לפי שימוש בהיקף גבוה
- AI Search (רמת Standard): $250/לחודש
- Container Apps (ייעודי): $50-100/לחודש
- Application Insights: $5-50/לחודש
- אחסון (Premium): $10-50/לחודש

**💡 טיפים למיטוב עלויות:**
- בדקו את תמחור הסקת המודלים ואת הזיכויים הספציפיים לחשבון שלכם; Azure OpenAI אינו כולל מכסה חודשית אוניברסלית של 50,000 אסימונים בחינם
- הפעילו `azd down` כדי למחוק משאבים כשאין בהם עוד צורך, לאחר בדיקת הסביבה שנבחרה
- התחילו בחיוב לפי צריכה, ושדרגו ל-PTU רק עבור סביבת ייצור
- השתמשו ב- `azd provision --preview` כדי לבדוק את התשתית המתוכננת, ואז תמחור המשאבים שיתקבלו באמצעות מחשבון התמחור של Azure
- הפעילו התאמה אוטומטית להיקף: שלמו רק על השימוש בפועל

**ניטור עלויות:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ פרק 3: הגדרה ואימות
**דרישות מקדימות**: השלמת פרק 1  
**משך**: 45–60 דקות  
**רמת מורכבות**: ⭐⭐

#### מה תלמדו
- הגדרה וניהול של סביבות
- שיטות עבודה מומלצות לאימות ולאבטחה
- מתן שמות וארגון של משאבים

#### משאבי למידה
- **📖 הגדרה**: [מדריך הגדרה](docs/chapter-03-configuration/configuration.md) - הגדרת סביבה
- **🔐 אבטחה**: [דפוסי אימות וזהות מנוהלת](docs/chapter-03-configuration/authsecurity.md) - דפוסי אימות
- **📝 דוגמאות**: [דוגמה לאפליקציית מסד נתונים](examples/database-app/README.md) - דוגמאות למסדי נתונים ב-AZD

#### תרגילים מעשיים
- הגדרת סביבות מרובות (פיתוח, הכנה וייצור)
- הגדרת אימות באמצעות זהות מנוהלת
- יישום הגדרות ייחודיות לסביבה

**💡 תוצאת הפרק**: ניהול סביבות מרובות עם אימות ואבטחה מתאימים

---

### 🏗️ פרק 4: תשתית כקוד ופריסה
**דרישות קדם**: השלמת פרקים 1–3  
**משך**: 1–1.5 שעות  
**רמת מורכבות**: ⭐⭐⭐

#### מה תלמדו
- דפוסי פריסה מתקדמים
- תשתית כקוד באמצעות Bicep
- אסטרטגיות להקצאת משאבים

#### משאבי למידה
- **📖 פריסה**: [מדריך פריסה](docs/chapter-04-infrastructure/deployment-guide.md) - תהליכי עבודה מלאים
- **🏗הקצאה**: [הקצאת משאבים](docs/chapter-04-infrastructure/provisioning.md) - ניהול משאבי Azure
- **📝 דוגמאות**: [דוגמה לאפליקציית Container App](../../examples/container-app) - פריסות מבוססות קונטיינרים

#### תרגילים מעשיים
- יצירת תבניות Bicep מותאמות אישית
- פריסת יישומים מרובי שירותים
- יישום אסטרטגיות פריסה כחולה-ירוקה

**💡 תוצאת הפרק**: פריסת יישומים מורכבים מרובי שירותים באמצעות תבניות תשתית מותאמות אישית

---

### 🎯 פרק 5: פתרונות AI מרובי סוכנים (מתקדם)
**דרישות קדם**: השלמת פרקים 1–2  
**משך**: 2–3 שעות  
**רמת מורכבות**: ⭐⭐⭐⭐

#### מה תלמדו
- דפוסי ארכיטקטורה מרובת סוכנים
- תזמור ותיאום של סוכנים
- פריסות AI מוכנות לייצור

#### משאבי למידה
- **🤖 תכנון נבחר**: [פתרון קמעונאי מרובה סוכנים](examples/retail-scenario.md) - תוכנית ארכיטקטורה, לא יישום מלא
- **🛠תבניות ARM**: [חבילת תבניות ARM](../../examples/retail-multiagent-arm-template) - שלד תשתית; יש לבדוק את דרישות הקדם ואת רכיבי היישום החסרים
- **📖 ארכיטקטורה**: [דפוסים לתיאום בין סוכנים מרובים](docs/chapter-06-pre-deployment/coordination-patterns.md) - דפוסים

#### תרגילים מעשיים
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 תוצאת הפרק**: הבנת תכנון של מערכות מרובות סוכנים וזיהוי עבודת היישום, האימות והתפעול הנדרשת מעבר לשלד תשתית

---

### 🔍 פרק 6: אימות ותכנון לפני פריסה
**דרישות קדם**: השלמת פרק 4  
**משך**: שעה אחת  
**רמת מורכבות**: ⭐⭐

#### מה תלמדו
- תכנון קיבולת ואימות משאבים
- אסטרטגיות לבחירת SKU
- בדיקות מקדימות ואוטומציה

#### משאבי למידה
- **📊 תכנון**: [תכנון קיבולת](docs/chapter-06-pre-deployment/capacity-planning.md) - אימות משאבים
- **💰 בחירה**: [בחירת SKU](docs/chapter-06-pre-deployment/sku-selection.md) - בחירות חסכוניות
- **✅ אימות**: [בדיקות מקדימות](docs/chapter-06-pre-deployment/preflight-checks.md) - סקריפטים אוטומטיים

#### תרגילים מעשיים
- הרצת סקריפטים לאימות קיבולת
- מיטוב בחירת SKU כדי לחסוך בעלויות
- יישום בדיקות אוטומטיות לפני פריסה

**💡 תוצאת הפרק**: אימות ומיטוב של פריסות לפני ביצוען

---

### 🚨 פרק 7: פתרון בעיות וניפוי שגיאות
**דרישות קדם**: השלמת פרק פריסה כלשהו  
**משך**: 1–1.5 שעות  
**רמת מורכבות**: ⭐⭐

#### מה תלמדו
- גישות שיטתיות לניפוי שגיאות
- בעיות נפוצות ופתרונות
- פתרון בעיות ייחודיות ל-AI

#### משאבי למידה
- **🔧 בעיות נפוצות**: [בעיות נפוצות](docs/chapter-07-troubleshooting/common-issues.md) - שאלות נפוצות ופתרונות
- **🕵ניפוי שגיאות**: [מדריך לניפוי שגיאות](docs/chapter-07-troubleshooting/debugging.md) - שיטות עבודה שלב אחר שלב
- **🤖 בעיות AI**: [פתרון בעיות ייחודיות ל-AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - בעיות בשירותי AI

#### תרגילים מעשיים
- אבחון כשלים בפריסה
- פתרון בעיות אימות
- ניפוי שגיאות בקישוריות לשירותי AI

**💡 תוצאת הפרק**: אבחון ופתרון עצמאי של בעיות פריסה נפוצות

---

### 🏢 פרק 8: דפוסי ייצור וארגונים
**דרישות קדם**: השלמת פרקים 1–4  
**משך**: 2–3 שעות  
**רמת מורכבות**: ⭐⭐⭐⭐

#### מה תלמדו
- אסטרטגיות פריסה לייצור
- דפוסי אבטחה לארגונים
- ניטור ומיטוב עלויות

#### משאבי למידה
- **🏭 ייצור**: [שיטות עבודה מומלצות ל-AI בייצור](docs/chapter-08-production/production-ai-practices.md) - דפוסים ארגוניים
- **📝 דוגמאות**: [דוגמה לארכיטקטורת Microservices](../../examples/microservices) - ארכיטקטורות מורכבות
- **📊 ניטור**: [שילוב Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - ניטור

#### תרגילים מעשיים
- יישום דפוסי אבטחה ארגוניים
- הגדרת ניטור מקיף
- פריסה לייצור עם ממשל מתאים

**💡 תוצאת הפרק**: פריסת יישומים מוכנים לארגונים עם יכולות ייצור מלאות

---

## 🎓 סקירת הסדנה: חוויית למידה מעשית

> **⚠סטטוס הסדנה: בפיתוח פעיל**  
> חומרי הסדנה נמצאים כעת בפיתוח ובשיפור. מודולי הליבה פועלים, אך חלק מהפרקים המתקדמים עדיין אינם שלמים. אנו פועלים באופן פעיל להשלמת כל התוכן. [מעקב אחר ההתקדמות ←](workshop/README.md)

### חומרי סדנה אינטראקטיביים
**למידה מעשית מקיפה באמצעות כלים בדפדפן ותרגילים מודרכים**

חומרי הסדנה שלנו מספקים חוויית למידה מובנית ואינטראקטיבית המשלימה את תוכנית הלימודים של הפרקים שלמעלה. הסדנה מיועדת ללמידה בקצב אישי וגם למפגשים בהנחיית מדריך.

#### תכונות הסדנה
- **ממשק מבוסס דפדפן**: סדנה מלאה המבוססת על MkDocs וכוללת חיפוש, העתקה וערכות נושא
- **שילוב עם GitHub Codespaces**: הגדרת סביבת פיתוח בלחיצה אחת
- **מסלול למידה מובנה**: תרגילים מודרכים ב-8 מודולים (3–4 שעות בסך הכול)
- **מתודולוגיה הדרגתית**: מבוא → בחירה → אימות → פירוק → הגדרה → התאמה אישית → הסרה → סיכום
- **סביבת DevContainer אינטראקטיבית**: כלים ותלויות שהוגדרו מראש

#### 📚 מבנה מודולי הסדנה
הסדנה פועלת לפי **מתודולוגיה הדרגתית בת 8 מודולים** שמובילה אתכם משלב הגילוי ועד לשליטה בפריסה:

| מודול | נושא | מה תעשו | משך |
|--------|-------|----------------|----------|
| **0. מבוא** | סקירת הסדנה | הבנת יעדי הלמידה, דרישות הקדם ומבנה הסדנה | 15 דקות |
| **1. בחירה** | גילוי תבניות | בחינת תבניות AZD ובחירת תבנית ה-AI המתאימה לתרחיש שלכם | 20 דקות |
| **2. אימות** | פריסה ואימות | פריסת התבנית באמצעות `azd up` ואימות שהתשתית פועלת | 30 דקות |
| **3. פירוק** | הבנת המבנה | שימוש ב-GitHub Copilot כדי לבחון את ארכיטקטורת התבנית, קובצי Bicep וארגון הקוד | 30 דקות |
| **4. הגדרה** | צלילה לעומק של azure.yaml | שליטה ב- `azure.yaml` בהגדרות, ב-hooks של מחזור החיים ובמשתני סביבה | 30 דקות |
| **5. התאמה אישית** | התאימו אותה לצרכים שלכם | הפעלת חיפוש AI, מעקב והערכה, והתאמה לתרחיש שלכם | 45 דקות |
| **6. הסרה** | ניקוי | ביטול הקצאת משאבים בטוח באמצעות `azd down --purge` | 15 דקות |
| **7. סיכום** | השלבים הבאים | סקירת ההישגים והמושגים המרכזיים והמשך מסע הלמידה | 15 דקות |

**מהלך הסדנה:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 תחילת העבודה עם הסדנה
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 תוצאות הלמידה בסדנה
בסיום הסדנה, המשתתפים יוכלו:
- **לפרוס יישומי AI לייצור**: להשתמש ב-AZD עם שירותי Microsoft Foundry
- **לשלוט בארכיטקטורות מרובות סוכנים**: ליישם פתרונות AI מתואמים המבוססים על סוכנים
- **ליישם שיטות עבודה מומלצות לאבטחה**: להגדיר אימות ובקרת גישה
- **למטב לצורך הרחבה**: לתכנן פריסות חסכוניות ובעלות ביצועים גבוהים
- **לפתור בעיות בפריסות**: לפתור בעיות נפוצות באופן עצמאי

#### 📖 משאבי הסדנה
- **🎥 מדריך אינטראקטיבי**: [חומרי הסדנה](workshop/README.md) - סביבת למידה מבוססת דפדפן
- **📋 הנחיות לפי מודולים**:
  - [0. מבוא](workshop/docs/instructions/0-Introduction.md) - סקירת הסדנה ויעדיה
  - [1. בחירה](workshop/docs/instructions/1-Select-AI-Template.md) - איתור ובחירת תבניות AI
  - [2. אימות](workshop/docs/instructions/2-Validate-AI-Template.md) - פריסת תבניות ואימותן
  - [3. פירוק](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - בחינת ארכיטקטורת התבנית
  - [4. הגדרה](workshop/docs/instructions/4-Configure-AI-Template.md) - שליטה ב-azure.yaml
  - [5. התאמה אישית](workshop/docs/instructions/5-Customize-AI-Template.md) - התאמה לתרחיש שלכם
  - [6. הסרה](workshop/docs/instructions/6-Teardown-Infrastructure.md) - ניקוי המשאבים
  - [7. סיכום](workshop/docs/instructions/7-Wrap-up.md) - סקירה והשלבים הבאים
- **🛠מעבדת סדנת AI**: [מעבדת סדנת AI](docs/chapter-02-ai-development/ai-workshop-lab.md) - תרגילים המתמקדים ב-AI
- **💡 התחלה מהירה**: [מדריך להגדרת הסדנה](workshop/README.md#browser-based-guide) - הגדרת סביבה

**מתאים במיוחד ל**: הכשרה ארגונית, קורסים באוניברסיטה, למידה בקצב אישי ומחנות הכשרה למפתחים.

---

## 📖 צלילה לעומק: היכולות של AZD

מעבר ליסודות, AZD מספק יכולות רבות עוצמה לפריסות ייצור:

- **פריסות מבוססות תבניות** - שימוש בתבניות מוכנות מראש לדפוסי יישומים נפוצים
- **תשתית כקוד** - ניהול משאבי Azure באמצעות Bicep או Terraform  
- **תהליכי עבודה משולבים** - הקצאה, פריסה וניטור של יישומים בצורה חלקה
- **ידידותי למפתחים** - מותאם להגברת הפרודוקטיביות ולשיפור חוויית המפתחים

### **AZD ו-Microsoft Foundry: שילוב מושלם לפריסות AI**

**למה לבחור ב-AZD לפתרונות AI?** AZD נותן מענה לאתגרים המרכזיים שמפתחים בתחום ה-AI מתמודדים איתם:

- **תבניות מוכנות ל-AI** - תבניות מוגדרות מראש עבור Microsoft Foundry Models, שירותי Azure AI ועומסי עבודה של ML
- **פריסות AI מאובטחות** - דפוסי אבטחה מובנים לשירותי AI, למפתחות API ולנקודות קצה של מודלים  
- **דפוסי AI לייצור** - שיטות עבודה מומלצות לפריסת יישומי AI ניתנים להרחבה וחסכוניים
- **תהליכי עבודה מקצה לקצה של AI** - מפיתוח מודלים ועד לפריסה לייצור, עם ניטור מתאים
- **מיטוב עלויות** - הקצאה חכמה של משאבים ואסטרטגיות הרחבה לעומסי עבודה של AI
- **שילוב עם Microsoft Foundry** - חיבור חלק לקטלוג המודלים ולנקודות הקצה של Microsoft Foundry

---

## 🎯 ספריית תבניות ודוגמאות

### נבחר: תבניות Microsoft Foundry
**התחילו כאן אם אתם פורסים יישומי AI!**

> **הערה:** תבניות אלו מדגימות דפוסי AI שונים. חלקן דוגמאות Azure חיצוניות, ואחרות הן מימושים מקומיים.

| תבנית | פרק | רמת מורכבות | שירותים | סוג |
|----------|---------|------------|----------|------|
| [**תחילת העבודה עם צ'אט AI**](https://github.com/Azure-Samples/get-started-with-ai-chat) | פרק 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | חיצוני |
| [**תחילת העבודה עם סוכני AI**](https://github.com/Azure-Samples/get-started-with-ai-agents) | פרק 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| חיצוני |
| [**הדגמת Azure Search ו-OpenAI**](https://github.com/Azure-Samples/azure-search-openai-demo) | פרק 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (ברירת מחדל) + אחסון | חיצוני |
| [**התחלה מהירה של אפליקציית צ'אט OpenAI**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | פרק 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | חיצוני |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | פרק 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | חיצוני |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | פרק 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | חיצוני |
| [**פתרון קמעונאי מרובה סוכנים**](examples/retail-scenario.md) | פרק 5 | ⭐⭐⭐⭐ | ארכיטקטורה מוצעת ושלד תשתית; נדרש מימוש של היישום | **תוכנית מקומית** |

### נבחר: תרחישי למידה מלאים
**תבניות למידה המשויכות לפרקים; יש לאמת את הסטטוס של כל פרויקט מקור**

ה `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, ו `contoso-chat` המאגרים היו **בארכיון**
בעת הבדיקה ב-10 בדצמבר 2026. הקישורים שלהלן הם הפניות היסטוריות,
ולא המלצות לפריסה המתוחזקות כיום. השתמשו ב-
[יישומים המקומיים](examples/README.md) או בתבנית פעילה שאת דרישות הקדם שלה
בדקתם. אף תבנית חיצונית אינה מאושרת כאן לשימוש בסביבת ייצור.

| תבנית | פרק לימוד | רמת מורכבות | מה לומדים |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | פרק 2 | ⭐ | תבניות בסיסיות לפריסת AI |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | פרק 2 | ⭐⭐ | מימוש RAG באמצעות Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | פרק 2 | ⭐⭐ | צ'אט המבוסס על סוכנים ובדיקות הערכה ייחודיות לדוגמה |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | פרק 5 | ⭐⭐⭐ | מסגרת עבודה לסוכנים וקריאה לפונקציות |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | פרק 8 | ⭐⭐⭐ | תזמור AI ארגוני |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | פרק 5 | ⭐⭐⭐⭐ | ארכיטקטורה מרובת סוכנים עם סוכני לקוחות ומלאי |

### סוג הלמידה באמצעות דוגמאות

> **📌 דוגמאות מקומיות לעומת חיצוניות:**  
> **דוגמאות מקומיות** (במאגר זה) = בדקו בקובץ README של הדוגמה את מצב המימוש ואת דרישות הקדם
> **דוגמאות חיצוניות** (דוגמאות Azure) = שכפלו ממאגרים מקושרים

#### דוגמאות מקומיות (מוכן לשימוש)
- [**Retail Multi-Agent Solution**](examples/retail-scenario.md) - תוכנית אב לארכיטקטורה עם שלד תשתית של ARM
  - תפקידים מוצעים לסוכני לקוחות ומלאי
  - יש לממש ולאמת את קוד הניטור, ההערכה והיישום
  - הקצאת משאבים בלבד אינה יוצרת יישום קמעונאי עובד

#### דוגמאות מקומיות — יישומי Container (פרקים 2–5)
**דוגמאות מקיפות לפריסת קונטיינרים במאגר זה:**
- [**דוגמאות ליישומי Container**](examples/container-app/README.md) - מדריך מלא לפריסות מבוססות קונטיינרים
  - [API פשוט של Flask](../../examples/container-app/simple-flask-api) - API REST בסיסי עם הגדלה לאפס
  - [ארכיטקטורת מיקרו־שירותים](../../examples/container-app/microservices) - דוגמת לימוד הכוללת שני שירותים; הקשחה לשימוש בייצור היא עבודה נוספת
  - תבניות פריסה להתחלה מהירה, לייצור ולמתקדמים
  - הנחיות לניטור, לאבטחה ולאופטימיזציה של עלויות

#### דוגמאות חיצוניות — יישומים פשוטים (פרקים 1–2)
**מקורות היסטוריים ודוגמת קונטיינר פעילה (בדקו את המצב לפני השימוש):**
- [יישום Web פשוט — Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - תבניות פריסה בסיסיות
- [אתר סטטי — React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - פריסת תוכן סטטי
- [יישום Container — Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - פריסת API REST

#### דוגמאות חיצוניות — שילוב מסדי נתונים (פרקים 3–4)  
- [יישום מסד נתונים — C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - תבניות להתחברות למסד נתונים
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - זרימת עבודה ללא שרת לעיבוד נתונים

#### דוגמאות חיצוניות — תבניות מתקדמות (פרקים 4–8)
- [מיקרו־שירותים ב-Java](https://github.com/Azure-Samples/java-microservices-aca-lab) - ארכיטקטורות מרובות שירותים
- [משימות של Container Apps](https://github.com/Azure-Samples/container-apps-jobs) - עיבוד ברקע  
- [צינור עיבוד ML ארגוני](https://github.com/Azure/mlops-v2) - תבניות ייחוס ל-MLOps; לא תבנית AZD מוכנה לשימוש מיידי

### אוספי תבניות חיצוניים
- [**גלריית התבניות הרשמית של AZD**](https://azure.github.io/awesome-azd/) - אוסף נבחר של תבניות רשמיות ותבניות מהקהילה
- [**תבניות Azure Developer CLI**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - תיעוד תבניות של Microsoft Learn
- [**ספריית הדוגמאות**](examples/README.md) - דוגמאות לימוד מקומיות עם הסברים מפורטים

---

## 📚 משאבי למידה ומקורות עיון

### מדריכי עזר מהירים
- [**דף עזר לפקודות**](resources/cheat-sheet.md) - פקודות azd חיוניות, מאורגנות לפי פרקים
- [**מילון מונחים**](resources/glossary.md) - מונחים של Azure ושל azd  
- [**שאלות נפוצות**](resources/faq.md) - שאלות נפוצות המאורגנות לפי פרקי הלמידה
- [**מדריך לימוד**](resources/study-guide.md) - תרגילי תרגול מקיפים

### סדנאות מעשיות
- [**מעבדת סדנת AI**](docs/chapter-02-ai-development/ai-workshop-lab.md) - הפכו את פתרונות ה-AI שלכם למוכנים לפריסה באמצעות AZD (2–3 שעות)
- [**סדנה אינטראקטיבית**](workshop/README.md) - תרגילים מודרכים ב-8 מודולים באמצעות MkDocs ו-GitHub Codespaces
  - כוללת את השלבים: מבוא → בחירה → אימות → פירוק → הגדרה → התאמה אישית → הסרה → סיכום

### משאבי למידה חיצוניים
- [תיעוד Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [מרכז הארכיטקטורה של Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [מחשבון התמחור של Azure](https://azure.microsoft.com/pricing/calculator/)
- [מצב Azure](https://status.azure.com/)

### מיומנויות של סוכני AI לעורך שלכם
- [**מיומנויות Microsoft Azure ב-skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 מיומנויות פתוחות לסוכנים בתחומי Azure AI, Foundry, פריסה, אבחון, אופטימיזציית עלויות ועוד. התקינו אותן ב-GitHub Copilot, ב-Cursor, ב-Claude Code או בכל סוכן נתמך:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 מדריך מהיר לפתרון בעיות

**בעיות נפוצות למתחילים ופתרונות מיידיים:**

<details>
<summary><strong>❌ "azd: command not found"</strong></summary>

```bash
# Install AZD first
# Windows (PowerShell):
winget install microsoft.azd

# macOS:
brew tap azure/azd && brew install azd

# Linux:
curl -fsSL https://aka.ms/install-azd.sh | bash

# Verify installation
azd version
```
</details>

<details>
<summary><strong>❌ "No subscription found" או "Subscription not set"</strong></summary>

```bash
# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id-or-name>"

# Set for AZD environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# Verify
az account show
```
</details>

<details>
<summary><strong>❌ "InsufficientQuota" או "Quota exceeded"</strong></summary>

```bash
# Try different Azure region
azd env set AZURE_LOCATION "westus2"
azd up

# Or use smaller SKUs in development
# Edit infra/main.parameters.json:
{
  "sku": "B1"  // Instead of "P1V2"
}
```
</details>

<details>
<summary><strong>❌ "azd up" נכשל באמצע</strong></summary>

```bash
# Option 1: Inspect the error and retry after correcting its cause
azd show
azd up --debug

# Option 2: Just fix infrastructure
azd provision

# Option 3: Check detailed status
azd show

# Option 4: Check logs in Azure Monitor
azd monitor --logs
```
</details>

<details>
<summary><strong>❌ "Authentication failed" או "Token expired"</strong></summary>

```bash
# Re-authenticate for AZD
azd auth logout
azd auth login

# Optional: refresh Azure CLI too if you are running az commands
az logout
az login

# Verify authentication
az account show
```
</details>

<details>
<summary><strong>❌ "Resource already exists" או התנגשויות שמות</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ פריסת התבנית נמשכת זמן רב מדי</strong></summary>

**זמני המתנה רגילים:**
- יישום Web פשוט: 5–10 דקות
- יישום עם מסד נתונים: 10–15 דקות
- יישומי AI: 15–25 דקות (הקצאת OpenAI איטית)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ "Permission denied" או "Forbidden"</strong></summary>

```bash
# Check your Azure role
az role assignment list --assignee $(az account show --query user.name -o tsv)

# You need at least "Contributor" role
# Ask your Azure admin to grant:
# - Contributor (for resources)
# - User Access Administrator (for role assignments)
```
</details>

<details>
<summary><strong>❌ לא מצליחים למצוא את כתובת ה-URL של היישום שנפרס</strong></summary>

```bash
# Show all service endpoints
azd show

# Or open Azure Portal
azd monitor

# Check specific service
azd env get-values
# Look for *_URL variables
```
</details>

### 📚 משאבים מלאים לפתרון בעיות

- **מדריך לבעיות נפוצות:** [פתרונות מפורטים](docs/chapter-07-troubleshooting/common-issues.md)
- **בעיות ייחודיות ל-AI:** [פתרון בעיות ב-AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **מדריך לניפוי שגיאות:** [ניפוי שגיאות שלב אחר שלב](docs/chapter-07-troubleshooting/debugging.md)
- **קבלת עזרה:** [Discord של Azure](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 השלמת הקורס והסמכה

### מעקב אחר ההתקדמות
עקבו אחר התקדמות הלמידה שלכם בכל פרק:

- [ ] **פרק 1**: יסודות והתחלה מהירה ✅
- [ ] **פרק 2**: פיתוח בגישת AI תחילה ✅  
- [ ] **פרק 3**: הגדרה ואימות ✅
- [ ] **פרק 4**: תשתית כקוד ופריסה ✅
- [ ] **פרק 5**: פתרונות AI מרובי סוכנים ✅
- [ ] **פרק 6**: אימות ותכנון לפני פריסה ✅
- [ ] **פרק 7**: פתרון בעיות וניפוי שגיאות ✅
- [ ] **פרק 8**: תבניות לייצור ולארגונים ✅

### אימות הלמידה
לאחר השלמת כל פרק, אמתו את הידע שלכם באמצעות:
1. **תרגיל מעשי**: השלימו את הפריסה המעשית של הפרק
2. **בדיקת ידע**: עיינו בסעיף השאלות הנפוצות של הפרק
3. **דיון קהילתי**: שתפו את החוויה שלכם ב-Discord של Azure
4. **הפרק הבא**: המשיכו לרמת המורכבות הבאה

### יתרונות השלמת הקורס
לאחר השלמת כל הפרקים, יהיו לכם:
- **ניסיון בסביבת ייצור**: פרסתם יישומי AI אמיתיים ב-Azure
- **מיומנויות מקצועיות**: יכולות פריסה המוכנות לארגונים  
- **הכרה בקהילה**: חברים פעילים בקהילת המפתחים של Azure
- **קידום הקריירה**: מומחיות מבוקשת ב-AZD ובפריסת AI

---

## 🤝 קהילה ותמיכה

### קבלת עזרה ותמיכה
- **בעיות טכניות**: [דווחו על באגים ובקשו תכונות](https://github.com/microsoft/azd-for-beginners/issues)
- **שאלות על הלמידה**: [קהילת Microsoft Azure ב-Discord](https://discord.gg/microsoft-azure) ו- [![Microsoft Foundry ב-Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **עזרה בנושאי AI**: הצטרפו ל- [![Microsoft Foundry ב-Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **תיעוד**: [התיעוד הרשמי של Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### תובנות מהקהילה ב-Microsoft Foundry ב-Discord

**נושאים שבהם הקהילה דנה:**
- פריסות מרובות שירותים, ניהול אישורים ומוכנות לייצור
- תבניות ייחודיות ל-AI, מדריכים לפתרון בעיות ושיטות עבודה מומלצות

**הצטרפו לקהילה שלנו כדי:**
- לשתף את החוויות שלכם עם AZD ו-AI ולקבל עזרה
- לקבל גישה לתצוגות מקדימות מוקדמות של תבניות AI חדשות
- לתרום לשיטות העבודה המומלצות לפריסת AI
- להשפיע על פיתוח תכונות עתידיות של AI ו-AZD

### תרומה לקורס
נשמח לקבל תרומות! קראו בבקשה את [מדריך התרומה](CONTRIBUTING.md) לקבלת פרטים על:
- **שיפורים בתוכן**: שפרו פרקים ודוגמאות קיימים
- **דוגמאות חדשות**: הוסיפו תרחישים ותבניות מהעולם האמיתי  
- **תרגום**: עזרו לתחזק תמיכה בריבוי שפות
- **דיווח על באגים**: שפרו את הדיוק ואת הבהירות
- **כללי הקהילה**: פעלו לפי הנחיות הקהילה המכילה שלנו

---

## 📄 פרטי הקורס

### רישיון
הפרויקט הזה מופץ ברישיון MIT — עיינו בקובץ [LICENSE](../../LICENSE) לפרטים.

### משאבי למידה קשורים של Microsoft

הצוות שלנו מפיק קורסי למידה מקיפים נוספים:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j למתחילים](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js למתחילים](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain למתחילים](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / סוכנים
[![AZD למתחילים](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI למתחילים](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP למתחילים](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![סוכני AI למתחילים](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### סדרת AI גנרטיבי
[![AI גנרטיבי למתחילים](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI גנרטיבי (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![AI גנרטיבי (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![AI גנרטיבי (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### למידת יסודות
[![ML למתחילים](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![מדע הנתונים למתחילים](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI למתחילים](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![אבטחת סייבר למתחילים](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![פיתוח Web למתחילים](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT למתחילים](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![פיתוח XR למתחילים](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### סדרת Copilot
[![Copilot לתכנות בזוג עם AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot ל-C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![הרפתקת Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ ניווט בקורס

**🚀 מוכנים להתחיל ללמוד?**

**למתחילים**: התחילו ב־ [פרק 1: יסודות והתחלה מהירה](#-chapter-1-foundation--quick-start)  
**מפתחי AI**: עברו אל [פרק 2: פיתוח בגישת AI תחילה](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**מפתחים מנוסים**: התחילו ב־ [פרק 3: הגדרות ואימות](#️-chapter-3-configuration--authentication)

**השלבים הבאים**: [התחילו בפרק 1 - יסודות AZD](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->