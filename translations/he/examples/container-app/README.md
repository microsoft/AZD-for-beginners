# דוגמאות לפריסת Container App עם AZD

תיקייה זו מכילה שני דוגמאות ללמידה עם קוד מקור, Dockerfiles,
תשתית Bicep, ו-`azure.yaml`. אף אחת מהן אינה משופרת לפרודקשן.

## בחר דוגמה

| דוגמה | מה מיושם | דרישות מוקדמות |
|---|---|---|
| [Simple Flask API](../../../../examples/container-app/simple-flask-api) | API בודד עם Python CRUD, פריטים בזיכרון, בדיקות בריאות, גמישות HTTP | ידע בסיסי ב-CLI ו-HTTP |
| [Two-service microservices](../../../../examples/container-app/microservices) | שער Node.js, שירות מוצר Python לקריאה בלבד פנימי, טלמטריה וגמישות | סיים קודם את הדוגמה של שירות בודד |

אפשר 30–60 דקות כולל ההתקנה והאימות. זמני הפריסה ב-Azure משתנים.

## דרישות מוקדמות

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) לפקודות אימות
- Docker עם הדימון שלו פועל לבניית תמונות ה-container הללו
- מנוי Azure עם הרשאות יצירת משאבים ומכסת אזור מספקת
- Bash עבור הדוגמאות בשורת הפקודה, או פקודות PowerShell שוות ערך

```bash
azd version
az version
docker info
azd auth login
az login
```

השתמשו בגרסה יציבה ועדכנית של azd; הגרסה העדכנית
שאומתה במועד הבדיקה (2026-12-10) היא 1.40.1. טענות ישנות יותר לגבי גרסה מינימלית אינן מהוות
ערובה לתאימות.

## התחלה מהירה

משורש המאגר:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

צפוי: HTTP 200 עם `"status": "healthy"`. עקוב אחרי דוגמת README כדי ליצור,
לקרוא, לעדכן ולמחוק פריט, ולבדוק לוגים.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

האספקה הראשונית משתמשת בתמונה ציבורית של hello-world על פורט 80. שירות מסוים
קבצי פרמטרים של Bicep מאפשרים ל-`azd deploy` להחליף אותה בתמונת היישום שנבנתה
ובפורט/בדיקות הנכונים של היישום (8000 עבור Flask/מוצר, 8080 עבור השער).
שמור קבצים אלה עם ההגדרות של `azure.yaml` `module`.

## תצורה: מה משנה מה

`azure.yaml` בוחר תיקיות מקור, שפות, מארחים, ומודולי פריסה.
מעבד מרכזי/זיכרון למכולה, כניסה, בדיקות, מספר שכפולים, וכללים להרחבה מוגדרים
ב-**Bicep**, לא בתכונות שירות שרירותיות של `resources`, `scale`, או `regions`.

`azd env set SOME_VALUE ...` שומר ערך באופן מקומי. הוא משנה רק משאב מופעל
כאשר פרמטר, מיפוי סביבה, או ווּק צורכים במפורש ערך זה.
דוגמאות אלה אינן צורכות `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`, או הגדרות canary מותאמות אישית מערכי הסביבה של azd.
ערוך את Bicep הרלוונטי והרץ `azd up` כדי לאספק מחדש ולפרוס.

אל תשים את קוד המקור של היישום תחת `infra/`. `project` חייב להצביע על תיקיית המקור
שמכילה את Dockerfile והמאפיין להסתמכויות.

## ניטור ועלויות

- `azd monitor --logs` פותח תצוגה בפורטל; זו אינה זרם יומן של מסוף.
  השתמש `az containerapp logs show --follow` עם שם המשאב בפועל.
- ממשק ה-API הפשוט כותב יומני stdout שנאספים דרך Container Apps/Log Analytics.
  משאב Application Insights שהוקצה עבורו אינו עובר אינסטרומנטציה באופן אוטומטי.
- שער המיקרו-שירותים משתמש ב-SDK של Application Insights עבור Node.js; שירות Python
  משתמש בהפצת Microsoft OpenTelemetry הנתמכת עבור בקשות Flask,
  יחסי תלות נתמכים ויומני יישום כאשר מחרוזת החיבור שלו מוגדרת.
- הגדלה מאפס יכולה להפחית את עלויות המחשוב, אך הרישום ביומן וקליטת היומנים ו/האחסון
  עדיין עלולים לעלות כסף. ברירות המחדל של המיקרו-שירותים משאירות העתקים פעילים.
  הערך את האזור ואת השימוש שלך ב
  [מחשבון התמחור של Azure](https://azure.microsoft.com/pricing/calculator/).

## דפוסים מתקדמים — לא יישומים מופיעים כאן

אלה הם כיווני עיצוב, לא פרויקטים מקומיים נוספים או סניפטים של העתק-הדבק:

- **נתונים מתמשכים ואימות:** החליפו מאגרי זיכרון פנימיים והוסיפו
  אימות/הרשאה של Microsoft Entra ID לפני הייצור.
- **כחול-ירוק/קנרית:** השתמשו במצב רב-גרסאות של Container Apps, תוויות גרסאות,
  משקלי תנועה, אימות בריאות, ונהלי שקיעה (rollback).
  אין תצורת `deploymentStrategy: canary` azd בדוגמאות אלו.
  ראו [ניהול גרסאות](https://learn.microsoft.com/azure/container-apps/revisions).
- **רב-אזורי:** צרו סביבות ואפליקציות נפרדות ב-Bicep ועצבו
  ניתוב גלובלי ועקביות נתונים. רשימת שירותים `regions` אינה מנגנון פריסת azd.
- **עובדי תור:** הוסיפו מקור עובד, תלות, משאבי תור, ניהול
- **עובדי תור:** הוסף מקור עובד, תלותים, משאבי תור, ניהול מנוהל
  זהות עם תפקידי data-plane, וכלל סקלינג מאומת. אל תעתיק
  נתיב `src/worker` ריק ותחכה לפרויקט שניתן להרצה.
- **Dapr:** אספקת רכיבים, קביעת תצורה ל-sidecar, התקנת SDK המתאים,
  ויישום טיפול בשגיאות במצב/pub-sub.
- **Secrets:** השתמש בזהות מנוהלת ובהקצאות תפקידים כאשר ניתן. יצירת Key Vault בלבד
  אינה מעניקה גישה ליישומים או טוענת סודות.

## גרסאות ובדיקות רגרסיה מקומיות

התמונות משתמשות ב-Node.js 26 LTS וב-Python 3.15. Microsoft OpenTelemetry 1.6.0
מצהיר `Python >=3.10` ללא גבול עליון; המסווגים שלו ב-PyPI מציגים כרגע
גרסאות עד 3.14, אך אין בכך החרגה מפורשת של 3.15.
התלויות מקובעות לגרסאות יציבות שאומתו ב-2026-12-10.

• **ממשקי API של Python**: Flask 3.1.3, Werkzeug 3.1.9 ו-Gunicorn 27.0.1.
• **שער**: Express 5.3.0, Axios 1.22.0 ו-Application Insights 3.17.1.
  `npm ci` משתמש בקובץ הנעילה שנכלל במאגר ותקינותו נבדקה.
  עקיפות התאימות משמרות את היצואן `1.0.0-beta.47` ואת API של OpenTelemetry
  `1.9.1` עבור גרף OpenTelemetry 2.x של ה-SDK; היצואן `beta.48` מושך פנימה
  גרף 3.x שאינו תואם. בדיקת הרגרסיה האמיתית עם SDK מופעל מגינה על הגבול הזה.
• **טלמטריה של Python**: `microsoft-opentelemetry` מחליפה את
  `opencensus-ext-azure`שיצאה משימוש. ההפצה היציבה שלה כוללת גרסאות טרום-הפצה של הפרויקטים במעלה הזרם
  חבילות האינסטרומנטציה של OpenTelemetry/מייצאים; זוהי קבוצת התלויות של החבילה הנתמכת
  ולא טענה שכל חבילה תלויה היא בגרסה זמינה כללית.
• **משיכת תמונות**: לכל אפליקציה יש זהות מנוהלת שהוקצתה למשתמש משלה, עם
  בהיקף מוגבל לרישום `AcrPull`; סיסמאות מנהל הרישום מושבתות. הגורם הפורס
  זקוק להרשאה ליצור הקצאות תפקידים, וגם משאבים.
  `LegacyRegistryPermissions` בוחר במפורש במצב RBAC של ACR לצורך `AcrPull`;
  מעבר ל-ABAC דורש תפקידי מאגר שונים.

פעל תחילה לפי פקודות בדיקות המקור של כל דוגמה. לאחר מכן, משורש המאגר,
הרץ את בדיקות העשן המשותפות של HTTP מול **המכולות המקומיות שלך בלבד**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

פרסם את יציאת המוצר 8000 כיציאת המארח 8001 עבור בדיקות המוצר הישירות.
כתובות URL שלא הוגדרו מדלגות על הדגימה הזו. עצור רק את קונטיינר המוצר שלך, ואז בדוק טיפול בכשלים באמצעות
טיפול באמצעות `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
ואותה פקודת unittest (השאר `PRODUCT_URL` לא מוגדר). הפעל אותו מחדש לאחר מכן.
הבדיקות מכסות CRUD אמיתי, מוצרים לקריאה בלבד, העברה דרך שער, ושגיאות 503 שעברו ניקוי.
אין צורך בפעולות Azure או בפרטי גישה.

מקורות רשמיים: [מחזור החיים של Python](https://devguide.python.org/versions/),
[מהדורות Node.js](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[תמיכה ב-API ובזמן ריצה של Microsoft OpenTelemetry 1.6.0](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[היסטוריית המהדורות של upstream](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
וכן [המלצת Microsoft לתחילת העבודה](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

בניות Docker משתמשות כברירת מחדל ב-PyPI הציבורי/npm. אם הסביבה שלך משתמשת במראה מאושרת
אנונימית, העבר `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` או
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`. לעולם אל תכניס פרטי גישה אל תוך תהליך הבנייה
ארגומנטים, קובצי נעילה, `.env` קבצים או קוד מקור שנשמר במאגר. צור מחדש את קובץ הנעילה של npm
באמצעות `npm install --package-lock-only --omit-lockfile-registry-resolved` כך ש
כתובות של פידים ספציפיים לסביבה/כתובות חשבונות לא יירשמו; גיבובי תקינות יישארו.

תבניות Bicep משתמשות בממשקי API יציבים:
[Container Apps/סביבות 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
וגם [קבוצות משאבים 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
קומפילציה מקומית אינה מוכיחה שהפריסה תצליח; חבילות טיפוסים ישנות יותר של Bicep עשויות
להציג אזהרה שסכמת Registry העדכנית ביותר אינה זמינה.

### תמונת מצב של האימות — 2026-12-10

תמונת השער נבנתה בהצלחה במנוע Docker מקומי של ARM64
(Node.js 26.15.0). שתי תמונות Python נבנו מחדש ונבדקו עם
`--platform linux/amd64`, כשהן מריצות Python 3.15.3. כל התמונות פועלות כ-UID 1000. נעשה שימוש במראה אנונימית מאושרת של
חבילות, מכיוון שלחיצות היד TLS אל CDN ציבורי של חבילות נכשלו בסביבת
הבדיקה; לא הושבתו בדיקות אישורים ולא הונמכו גרסאות.
`azd` כברירת מחדל, Container Apps בונה תמונות עבור AMD64; בדיקות תמונות מקומיות אינן
תחליף לאימות הפריסה וקליטת הטלמטריה ב-Azure.

• **בדיקות קוד המקור**: Flask 5/5, מוצר 6/6, שער 8/8 עברו, כולל
  timeout של חמש שניות בכל נתיב מוצר של השער. שתי תמונות Python עברו
  `python -m pip check`; השער `npm ls --omit=dev` לא דיווח על בעיות.
• **בדיקות עשן של HTTP**: כל שלוש הסוויטות עברו מול הקונטיינרים שנבנו, ביציאות לולאה חוזרת
  שהוקצו באופן דינמי. עצירת קונטיינר המוצר בלבד
  הניבה תגובות 503 מסוננות מהשער; הפעלתו מחדש החזירה תגובות 200.
  ההרצות שנעצרו/והופעלו מחדש דילגו במכוון על שתי הסוויטות הלא קשורות.
  בדיקות המחסנית המלאה האלה השתמשו תחילה ב-Python 3.14; לאחר העדכון ל-3.15.3,
  שתי תמונות Python עברו שוב את בדיקות קוד המקור, בדיקות התלויות ובדיקות אמיתיות של
  CRUD של HTTP באמצעות Gunicorn/במצב קריאה בלבד, ב-AMD64.
• **הפעלת טלמטריה**: מייצא המסוף של הפצת Microsoft המותקנת
  הפיק span אמיתי של בקשת Flask במצב לא מקוון. הייצוא והקליטה ב-Azure
  לא נבדקו. בדיקות רגרסיה עוקבות עם טלמטריה מופעלת שיחזרו את היעדרם של
  spans מסוג SERVER לפני תיקון סדר ייבוא המסגרת. גם Node דרש גרף תלויות נקי ותואם,
  של OpenTelemetry: גרסאות ה-API המעורבות הקודמות שלו
  הותירו ספק no-op למרות שבדיקות HTTP בלבד עברו. קובץ הנעילה המתוקן
  נוצר ללא אזהרות פתרון peer הקודמות, ו-SDK האמיתי
  מייצא כעת spans של בקשות שנלכדו מקומית/ושל תלויות, עם מזהה trace משותף.
• **תשתית**: הפקודות המקומיות בלבד האלה הידרו את שתי התבניות הראשיות
  ואת מודולי השירות שלהן באמצעות Bicep 0.48.1:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

המהדר הציג אזהרה `BCP081` עבור Registry API 2026-11-01 (סוגים שעדיין אינם קיימים ב־
חבילת המהדר המקומית הזו) והציע גרסה חדשה יותר של Bicep; לא בוצע עדכון של כלים גלובליים
כלשהם. `git diff --check -- examples/container-app` עבר בהצלחה. בודק הקישורים הלא מקוון של
המאגר אימת את כל שלושת קובצי ה־README הערוכים: 15 קישורים מקומיים, אפס
כשלים (ההרצה בוצעה במכולה חד־פעמית, מכיוון שבמחשב המארח לא היה Markdown).
לא בוצעו פעולות במשאבי Azure
פריסה בענן, פרסום תמונות או אימות טלמטריה בזמן אמת עבור הדוגמאות האלה.
הקצאה/פריסה והפצת Azure RBAC
נותרים בדיקות אינטגרציה נפרדות.

## ניקוי

מתיקיית הדוגמא:

```bash
azd down
```

בדוק את הודעות המחיקה ואשר שקבוצת המשאבים הייעודית הוסרה.
אל תשתמש בדוגמאות אלו כבסיס יצור ללא עיצוב נוסף ובדיקות.

[מפתח דוגמאות](../README.md) · [דף הבית של הקורס](../../README.md) ·
[תיעוד אפליקציות מכולות](https://learn.microsoft.com/azure/container-apps/) ·
[דווח על תקלה](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->