# התאמה אישית של תבנית

[!TIP]
> **בסוף המודול הזה תוכלו:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 קביעת קו בסיס

השתמשו במאגר [תחילת העבודה עם סוכני AI](https://github.com/Azure-Samples/get-started-with-ai-agents) שאותחל במודולים הקודמים. תעדו את גרסת התבנית, גרסת AZD, הסביבה שנבחרה, פריסת המודל ושאלות לדוגמה שעובדות, לפני שתשנו משהו.

הדוגמה מממשת יישום צ'אט המבוסס על סוכן. היא **לא** הופכת למערכת קמעונאית עם שני סוכנים רק באמצעות הגדרת משתני סביבה או שמירת קובצי הוראות נוספים. הוספת סוכנים, מטפלים בכלים, ניתוב, הרשאות וגישה לנתונים מחייבת קוד יישום.

בדקו ב-Foundry את ההוראות והכלים של הסוכן שפרוס כעת. בדקו שאלה עובדתית אחת, שאלת אחזור אחת ושאלה אחת שאין לה תשובה בנתוני הדוגמה. ודאו שהציטוטים תואמים למסמכי המקור בפועל, במקום להניח שתשובה שוטפת היא בהכרח נכונה.

## 5.2 התאמה אישית של אחזור ידע

התבנית תומכת באחזור מבוסס קבצים ובשילוב אופציונלי עם Azure AI Search. פעלו לפי [המדריך העדכני של AI Search](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) לצורך יצירת אינדקס והגדרת הכלים.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

הפעלת השירות היא רק חלק אחד מתהליך האחזור. לפני העלאת נתונים משלכם:

1. ודאו שיש לכם הרשאה להשתמש במסמכים והסירו מידע רגיש.
2. בחרו מודל הטמעות שנתמך באזור שלכם והגדירו גרסה תואמת, סוג פריסה וממדי וקטור.
3. צרו/ואכלסו את האינדקס באמצעות התהליך המתועד של הדוגמה.
4. הגדירו את כלי האחזור של הסוכן כך שישתמש באינדקס הזה.
5. בדקו אחזור, ציטוטים, הרשאות והתנהגות כשאין מסמך רלוונטי.

אל תעברו מ- `text-embedding-3-small` למודל הטמעות אחר בלי לבדוק את הממדים ולבנות מחדש/או `retail-products` ליצור מחדש את הווקטורים לפי הצורך. שם כמו

## 5.3 מעקב וניטור

פעלו לפי [מדריך התצפיתיות של הדוגמה](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). ודאו שמשאב Application Insights הנדרש והחיבור אליו כבר קיימים; אם משנים הגדרות תשתית, השתמשו ב- `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

שלחו בקשת בדיקה, ואז בדקו את יומני היישום של Container App ואת תצוגת המעקב של הסוכן ב-Foundry. בדקו זמן השהיה, קריאות לכלים, שגיאות ומתאם בין הבקשה למעקב. אל תניחו שהטלמטריה מחוברת רק מפני שהפריסה הצליחה.

השאירו את `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` מושבת, אלא אם בדקתם במפורש הסכמה, הסרת פרטים מזהים, שמירה ובקרת גישה. מעקבים עשויים להכיל ארגומנטים רגישים של כלים או תוכן מסמכים, גם כשיומני היישום הרגילים נראים תמימים.

## 5.4 הערכת סוכנים

נקודת הכניסה להערכה בדוגמה היא כעת [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), ולא `evals/` תיקייה. מתיקיית השורש של הדוגמה, השתמשו בסביבת Python שעומדת בדרישות המתועדות שלה:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

לפני ההרצה, השלימו את [דרישות הקדם להערכה](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). הבדיקות טוענות את ההגדרות מהסביבה שנבחרה ב- `.azure/<environment>/.env`; ודאו שהסביבה המיועדת נבחרה. הקלטים החשובים כוללים:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, בפורמט הנדרש בדוגמה הנוכחית (בגרסה שנבדקה נעשה שימוש ב- `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, המשמש לפריסת מודל השופט

בדקו את הבדיקות כדי להבין את בחירת המעריך, הספים, התפקידים הנדרשים ועלויות המודלים. הרצה שהושלמה אינה מעידה אוטומטית על עמידה בסף האיכות; בדקו ציונים, מקרים שנכשלו או/מקרים עם שגיאות ואת התוצאות המקושרות ב-Foundry.

### הרחבת הערכות נפרדת של AZD

בדיקת Python שלעיל היא **תהליך עבודה ייחודי לדוגמה**. ההרחבה האופציונלית של `azure.ai.evaluations` היא תהליך עבודה אחר, עם הגדרות משלה. היא מותקנת בנפרד ואינה כלולה בחבילת `evals/azure.eval.yaml` 1.0 הזמינה לציבור הרחב: `microsoft.foundry` להגדרה מלאה של ההרחבה, עיינו ב-

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

לפרטים על הגדרה מלאה של ההרחבה, ראו [תהליכי עבודה להערכה והעברה](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). החל מגרסת agents extension beta.22, אל תשתמשו בפקודות `azd ai agent eval` שהוסרו. התקנת הרחבת ההערכות אינה ממירה את בדיקות ה-Python של הדוגמה ואינה יוצרת באופן אוטומטי תצורת הערכה.

לתרגול נפרד של **סוכן מתארח בזמינות כללית**, השתמשו בתיקייה ריקה מחוץ לדוגמה של הסדנה הזאת ופעלו לפי [ההדרכה של Foundry ממקומי לענן](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). היא דורשת AZD 1.37.0 ומעלה, את חבילת `microsoft.foundry` , Python 3.13 ומעלה ואת הגרסה העדכנית של uv. תבדקו את `azure.yaml`, תבצעו בדיקות מקומיות באמצעות Agent Inspector, תפרסו את קוד המקור לצורך בנייה מרוחקת ב-Foundry ותיצרו/תבדקו מערך נתונים ומחוון לפני שתגדירו את `azd ai eval init --name quality`. אל תחליפו את הבדיקות של הדוגמה הזאת ואל תניחו שהתקנת החבילה משנה את מודל האירוח שלה.

## 5.5 בדיקות צוות אדום והערכה רציפה של AI

הדוגמה העדכנית כוללת את [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). השלימו את דרישות הקדם שלה ובדקו את יעד הבדיקה ואת העלויות הצפויות לפני ההרצה:

```bash
pytest tests/test_red_teaming.py -s
```

השתמשו בפריסת בדיקה מורשית ובנתונים סינתטיים. בדקו את התקיפות שנוצרו ואת התוצאות; הסריקה הזאת אינה מוכיחה שהיישום מאובטח או תואם לתקנות.

גם [מדריך התצפיתיות](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) מתאר הערכה רציפה שמוגדרת בעת הפעלת המכולה. היא מעריכה אינטראקציות אמיתיות של משתמשים, ולא תעבורת בדיקה שנוצרה, והתמיכה במעריכים משתנה מאזור לאזור. בלי אינטראקציות לא ייווצרו רשומות הערכה. בדקו את גרסת הדוגמה המותקנת ואת תצורת המעריך, במקום להניח שלכל הפריסות אותן הגדרות ברירת מחדל.

הזדהות היא עניין נפרד מהערכה. פעלו לפי התיעוד של הדוגמה להגדרת זהות ו/גישה. אין מנגנון מתועד של "חלופה לאימות בסיסי" שאפשר להסתמך עליו כדי להגן על נקודת קצה ציבורית.

## 5.6 תרגיל תכנון: התאמה אישית לקמעונאות

> [!WARNING]
> **תרגיל תכנון, לא פריסה שהושלמה**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

כתבו תוכנית קצרה המתייחסת לנושאים הבאים:

| תחום | החלטה וראיות לאיסוף |
|------|----------------------------------|
| תחומי האחריות של הסוכן | התחילו בסוכן אחד, או נמקו את ההפרדה לסוכני קונים ונאמנות ואת לוגיקת הניתוב |
| נתונים | הגדירו קטלוג סינתטי/ומערך נתוני תגמולים, וכן מי אחראי לעדכונים |
| כלים | ממשו תחילה מטפלים לקריאה בלבד; הגדירו הרשאות ואימות לכל פעולת כתיבה |
| מודלים | בחרו מודל זמין/וגרסת/ושילובי SKU, ואמתו את המכסה; הימנעו מהקצאת מודלים שלא ייעשה בהם שימוש |
| אחזור | הגדירו יצירת אינדקס, ממדי הטמעות, ציטוטים ובקרות גישה ברמת המסמך |
| הערכה | הוסיפו מקרים של תשובות צפויות, שאלות ללא תשובה נתמכת, שימוש בכלים ובטיחות, עם ספים מפורשים |
| תפעול | הגדירו טלמטריה, זמן השהיה/תקציבי שגיאות, מגבלות עלויות ואחריות לניקוי |

שמירת `custom-agents/shopper-agent-instructions.md` אינה גורמת לדוגמה לטעון אותו. מצאו את קוד היישום שיוצר את/ומעדכן את הסוכן, חברו אליו את ההוראות שבדקתם ואמתו את גרסת הסוכן שהתקבלה לפני הבדיקה. הוראות אינן יכולות להעניק גישה לנתונים או לכלים שלא מימשתם.

בצעו שינוי אחד בכל פעם, פרסו מחדש את הרכיבים שהושפעו והפעילו שוב את שאלות הבסיס וההערכות. שמרו גרסה תקינה להשוואה. לקבלת השראה לארכיטקטורה, עיינו ב- [תוכנית האב הקמעונאית](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), שגם היא אינה יישום קמעונאי מלא.

> [!NOTE]
> **בסוף המעבדה הזאת אמורים להיות לכם**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

המשיכו אל [הסרת התשתית](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->