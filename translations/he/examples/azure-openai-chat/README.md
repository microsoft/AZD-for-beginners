# שיחת Azure OpenAI ללא סיסמה

דוגמת הביניים הזו יוצרת **חשבון Microsoft Foundry ייעודי, פרויקט,
ופריסת מודל**, ואז מריצה במחשב שלך ממשק שורת פקודה לצ'אט ב-Python. היא משתמשת ב
כניסה באמצעות Microsoft Entra וב-OpenAI **v1 Responses API**. אין צורך במפתח API, בסיסמה,
בסוד של Key Vault או ביישום צ'אט מתארח.

ברירת המחדל היא `gpt-6.1-sol`, גרסה `2026-09-29`, `GlobalStandard`, קיבולת 10.
קטלוג המודלים של Azure דיווח שגרסה זו היא `GenerallyAvailable` באזור East US 2
ב-10 בדצמבר 2026. הזמינות והמכסות תלויות במנוי שלך. בדוק
את הקטלוג העדכני ואת [ההנחיות לגבי מחזור החיים של המודל](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
לפני הפריסה; אין לבחור גרסאות שהוצאו משימוש או שהוצאו משירות.

## מה תלמדו

- הקצה פרויקט Foundry ומודל מבודדים באמצעות azd/Bicep.
- הענק לזהות המחוברת `Cognitive Services OpenAI User` גישה.
- השתמש ברענון אוטומטי של אסימונים בלי לשמור פרטי כניסה באפליקציה.
- שמור את היסטוריית השיחות באופן מקומי ופרש את נתוני השימוש בלי להמציא עלויות.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## דרישות מוקדמות

השתמשו בגרסה היציבה העדכנית של [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(הגרסה שנבדקה: **1.40.2**), Azure CLI ו-Python **3.11+**. החשבון שמבצע את
הפריסה חייב להיות מורשה ליצור משאבי Foundry, פריסות מודלים ו
הקצאות תפקידים. ההסקה משתמשת בזהות המחוברת, ולא בהרשאות לניהול משאבים
בלבד.

```bash
azd auth login
az login
azd version
az version
```

בחר את המינוי המיועד לכל כלי. אל תעתיק טוקנים או פרטי חשבון
לקוד המקור, לצילומי מסך, לדיווחי תקלות או לתיאורי PR.

## הקצה והפעל

מתיקיית השורש של המאגר, אתחלו את סביבת הדוגמה:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

בדוק את השינויים במשאב ובהקצאת התפקיד לפני האישור. אין
שירותי יישומים ב `azure.yaml`; `azd provision` יוצר את התשתית.
שם הפרויקט הוא `chat-learning` בחשבון החדש שנוצר.

**Bash:**

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

**PowerShell:**

```powershell
$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT
$env:AZURE_OPENAI_MODEL = azd env get-value AZURE_OPENAI_MODEL
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r src\requirements.txt
python src\chat.py
```

צפוי: שם המודל ומגבלת האסימונים מופיעים, ולאחריהם `You:`. בקש ברכה קצרה
תשובה מוצלחת כוללת טקסט ומספר אסימונים שאינו אפס.
ערכת ה-SDK משתמשת ב־ `DefaultAzureCredential` ומרעננת אסימונים באופן אוטומטי.
אימות באמצעות מפתח מקומי מושבת בחשבון.

פקודות: `stats`, `clear`, וגם `quit`/`exit`. `clear` מסירה את היסטוריית השיחה
אך משמרת את סיכומי השימוש בהפעלה. בקשות מגדירות `store=False`; היישום
שומר את ההיסטוריה שלו בזיכרון בלבד. אין בכך ערובה לכך שלא יתבצע רישום או שלא תישמרנה נתונים בצד השירות
או לכך שלא יישמרו נתונים: עיינו במדיניות הטיפול בנתונים של השירות שלכם.

## הגדרות ועלויות

| משתנה בזמן ריצה | משמעות |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | נקודת קצה נדרשת של משאב HTTPS, ללא נתיב API |
| `AZURE_OPENAI_MODEL` | שם הפריסה; ברירת מחדל `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | תקציב הפלט, כולל reasoning; ברירת מחדל 4096, טווח 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | תעריף אופציונלי בדולר ארה״ב לכל 1,000 אסימוני קלט |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | תעריף אופציונלי בדולר ארה״ב לכל 1,000 אסימוני פלט |

הגדירו את **שני** המחירים או אף אחד מהם. בלעדיהם ה-CLI מדווח `not configured`,
ולא אומדן מטעה של אפס דולר. התעריפים לעולם אינם מוסקים משם פריסה
השם. אומדנים שהוגדרו אינם מביאים בחשבון הנחות על קלט שנשמר במטמון, הבדלי SKU לפי/אזור
ים, ניסיונות חוזרים או מסים; אמתו את [התמחור הנוכחי](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

כדי לבחור מודל נוכחי אחר, יש לשנות את `openAIModelName`, `openAIModelVersion`,
ו- `openAICapacity` ב- `infra/main.bicep`, בדקו את מחזור החיים של הקטלוג/SKU/מכסה, ו-
הקצו מחדש. משתנה מודל בזמן ריצה רק בוחר פריסה קיימת.
הדוגמה משמיטה בכוונה את הטמפרטורה, שאינה נתמכת בכל
מודל הסקה. היא משתמשת ב- `max_output_tokens` במקום בגרסה מדור קודם של `max_tokens`.

## אימות ופתרון בעיות

```bash
python -m unittest discover -s tests -p "test_*.py"
```

אלה בדיקות רגרסיה מדומות, לא הוכחה להסקה בענן. ודאו שההסקה בזמן אמת מתבצעת
על ידי הפעלת ה-CLI לאחר ההקצאה. בדקו את ההקשר בכך שתבקשו ממנו לזכור
`cedar`, ואז לשאול אותו איזו מילה סיפקתם. הניסוח המדויק של המודל משתנה.

- **403:** בדקו את הדייר המחובר ואת `Cognitive Services OpenAI User` התפקיד;
  הקצאות תפקידים חדשות עשויות להימשך כמה דקות עד שהן ייכנסו לתוקף.
- **404:** בדקו את נקודת הקצה, את שם הפריסה, את מצב המודל ואת הסביבה שנבחרה.
- **429:** המתינו ובדקו את המכסה האזורית. תורות שנכשלו לא נשמרות בהיסטוריה המקומית.
- **תגובה חלקית:** הגדילו את תקציב אסימוני הפלט או בדקו את מסנני התוכן.
- **שיחה ארוכה:** השתמשו ב־ `clear`; הדוגמה אינה מקצצת את ההקשר.

נקודות קצה ציבוריות מופעלות לצורכי למידה. הוסיפו אימות יישומים ואבטחת רשת
ובקרות, הערכה, ניטור ואחסון מתמשך לפני בניית שירות מתארח.
הפרויקט הזה אינו פורס סוכנים, מעבר אוטומטי לגיבוי או הקשחה לסביבת ייצור.

## ניקוי

מתוך ספריית הדוגמה הזו, בדקו את המשאבים המדויקים לפני האישור:

```bash
azd down
```

**העברה:** גרסאות קודמות יצרו חשבון OpenAI המבוסס על מפתח API ואת Key
Vault. גרסה זו יוצרת חשבון אחר, ללא סיסמה/טופולוגיית הפרויקט.
השתמשו ב־ **סביבה חדשה**, ואז בדקו בנפרד והסירו כל סביבה ישנה;
פריסה מחדש מצטברת אינה מוחקת אוטומטית את הכספת הישנה/סודות.

[API v1 ואימות](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [אינדקס הדוגמאות](../README.md) · [דף הבית של הקורס](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->