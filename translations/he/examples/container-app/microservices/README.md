# מיקרו-שירותים עם שני שירותים — Azure Container Apps

**רמה:** בינוני · **משך:** 45–60 דקות, כולל ההגדרה

דוגמת הלמידה הזו מממשת **שער API ב-Node.js** ו- **שירות מוצר לקריאה בלבד ב-Python
שירות מוצר**. קוד המקור, קובצי Docker, ‏Bicep ותצורת azd כלולים.
זו אינה מערכת מוקשחת לייצור.

## מה תלמדו

- לפרוס שני שירותים באופן עצמאי.
- להשתמש ב-FQDN פנימי של שרת הקצה האחורי באמצעות HTTPS.
- לאמת תגובות של הצלחה, פריט שלא נמצא ושירות שאינו זמין.
- להבין טלמטריה וגבולות של שינוי קנה מידה עצמאי.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

קטלוג המוצרים מכיל חמישה מוצרים קבועים בזיכרון. אין בו **מטפלי POST,
PUT או DELETE**, מסד נתונים, Service Bus, שירות הזמנות/משתמש/שירות התראות,
קוד#, או קוד Go. אלה רעיונות לפיתוח עתידי, ולא תכונות שכלולות כאן.
שער ה-API אינו מאמת משתמשים; כניסה פנימית אינה תחליף
להרשאות ברמת היישום.

## דרישות מקדימות

השלימו תחילה את [ממשק ה-API היחיד של Flask](../../../../../examples/container-app/simple-flask-api) .
התקינו גרסה יציבה עדכנית של azd (גרסה שאומתה ב-2026-12-10: ‏1.40.1), את Azure CLI,
ואת Docker כשהדמון פועל. דרושים לכם מנוי Azure, הרשאות ליצירת משאבים
ולהקצאת תפקידים, וכן מכסת Container Apps באזור.

```bash
azd version
az version
docker info
azd auth login
az login
```

השתמשו באותו מנוי בשני כלי ה-CLI. הפקודות להלן משתמשות ב-Bash.

## פריסה ואימות

מתיקיית השורש של המאגר:

```bash
cd examples/container-app/microservices
azd env new microservices-demo
azd up
GATEWAY_URL=$(azd env get-value API_GATEWAY_URL)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
GATEWAY_NAME=$(azd env get-value API_GATEWAY_NAME)
PRODUCT_NAME=$(azd env get-value PRODUCT_SERVICE_NAME)

curl --fail-with-body "${GATEWAY_URL}/health"
curl --fail-with-body "${GATEWAY_URL}/api/products"
curl --fail-with-body "${GATEWAY_URL}/api/products/1"
curl -i "${GATEWAY_URL}/api/products/999"
```

**הצלחה:** בדיקת תקינות 200; רשימה 200 עם **חמישה** מוצרים; מוצר 1 הוא מחשב נייד
במחיר 999.99 ובמלאי של 50; מוצר לא מוכר מחזיר 404.
התיאורים כלולים בתגובות; חותמות הזמן משתנות.

ההקצאה הראשונית משתמשת בתמונות hello-world ציבוריות ביציאה 80, כדי לא לנסות
למשוך תמונות שאינן קיימות ממאגר ריק. מודולי Bicep וקובצי הפרמטרים הייעודיים
לשירות מחליפים אותן בתמונות שנבנו וביציאות של היישומים/ובבדיקות תקינות במהלך
`azd deploy`. הפרמטרים הראשיים משמרים את שמות התמונות שפורסמו לצורך הקצאות עתידיות.

לצורך האינטגרציה, קלטי המערכת הראשיים נשארים `environmentName`, `location`,
`apiGatewayImage`, ו- `productServiceImage`. ערכי התמונות משויכים ל-
`SERVICE_API_GATEWAY_IMAGE_NAME` ול- `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
פרמטרי השירות צורכים את `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, ואת `PRODUCT_SERVICE_HOST` הפלטים. נקודת הקצה של המאגר
היא `AZURE_CONTAINER_REGISTRY_ENDPOINT`; נקודת הקצה הציבורית לאימות היא
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` כתובת URL פנימית של HTTPS.
אין פרטי כניסה חדשים שסופקו על ידי המשתמש או פרמטרים חדשים להקצאה.

## שירותים ורשתות

| שירות | נקודות קצה חשופות | משאבי ברירת מחדל |
|---|---|---|
| שער API | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, ‏2 GiB, ‏2–20 העתקים |
| מוצר | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, ‏1 GiB, ‏1–10 העתקים |

לכניסה של שירות המוצר יש `external: false` ו- `allowInsecure: false`. ‏Bicep מזרים את
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` לשער ה-API. ‏HTTP היה
מפנה מחדש; HTTPS תואם לכניסה שהוגדרה. שם DNS קצר חייב להתאים לשם
**האמיתי של Container App**, ולא למפתח השירות הלוגי `product-service`.
אל תנסו לקרוא ישירות לכתובת ה-URL הפנימית מהמחשב הנייד שלכם.

לשער ה-API יש פסק זמן של חמש שניות לקריאות למוצר. מזהי מוצרים חסרים
מועברים הלאה כ-404; כשלי תעבורה/כשלים אחרים בשרת הקצה האחורי מחזירים 503. שער ה-API
`/health` בודק רק את שער ה-API, ולא את זמינות שרת הקצה האחורי.
התגובות אינן חושפות כתובות של שרתי קצה אחוריים או פרטי חריגות. JSON פגום
מחזיר 400, גוף JSON גדול מדי מחזיר 413, ונתיבים לא מוכרים מחזירים JSON עם 404.

## קבצים ותצורה

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/abbreviations.json
infra/core/container-apps-environment.bicep
infra/core/monitor.bicep
infra/app/api-gateway.bicep
infra/app/api-gateway.parameters.json
infra/app/product-service.bicep
infra/app/product-service.parameters.json
src/api-gateway/{app.js,app.test.js,telemetry.test.js,package.json,package-lock.json,Dockerfile}
src/product-service/{main.py,requirements.txt,Dockerfile}
```

קנה מידה, מעבד/זיכרון, יציאות ובדיקות תקינות מוגדרים ב- `infra/app/*.bicep`. שנו את הקבצים האלה
והריצו את `azd up` כדי להחיל את התשתית ולפרוס מחדש. בדוגמה הזו אין פרמטר של
`GATEWAY_MAX_REPLICAS` משתנה סביבה.

לשינויים בקוד בלבד:

```bash
azd deploy product-service
azd deploy api-gateway
```

תמונת Node משתמשת ב-Node 26 LTS; תמונת Python משתמשת ב-Python 3.15, שעומדת ב-
דרישה של Microsoft OpenTelemetry 1.6.0. שתי התמונות פועלות כמשתמשים שאינם root ונקשרות ל- `Python >=3.10` דרישה. שתיהן פועלות כמשתמשים שאינם root ונקשרות ל-
`0.0.0.0`. בדיקות התקינות/של הכניסה משתמשות ביציאה 8080 (של השער) וביציאה 8000 (של המוצר), בהתאמה.
משיכות תמונות פרטיות משתמשות בזהויות מנוהלות נפרדות, שהוגבלו להיקף המאגר, `AcrPull`,
ולא בסיסמאות מנהל של המאגר. חשבון מנהל המאגר מושבת.

לבדיקות רגרסיה של קוד המקור, השתמשו באופן מקומי ב-Python 3.15 וב-Node.js 26.12.1 או בגרסת 26.x חדשה יותר:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

צפוי: שש בדיקות מוצר ושמונה תוצאות בדיקה של Node יעברו. בדיקות השער
בודקות שרת קצה אחורי מקומי לבדיקה, כולל פסק זמן, ניתוק, שגיאת שרת קצה אחורי 500,
404, מזהים לא תקינים, JSON פגום וקלט גדול מדי. הן אינן דורשות פרטי כניסה של Azure.
בדיקות הרגרסיה לטלמטריה מופעלת בודקות גם את ערכות ה-SDK האמיתיות בתהליכים חדשים,
ולוכדות מקטעים באופן מקומי במקום לשלוח אותם ל-Azure.
עיינו ב- [מדריך הגרסאות ובדיקות HTTP](../README.md#versions-and-local-regression-checks)
לקבלת גרסאות יציבות מדויקות, מקורות רשמיים וארגומנטים אופציונליים לבניית מראה של חבילות.

## פיתוח מקומי באמצעות Docker

הריצו מתוך תיקיית הדוגמה הזו. השתמשו ברשת שהגדרתם בעצמכם, **ולא `localhost`
מתוך מכל אחד כדי לגשת לאחר**:

```bash
docker network create azd-microservices-demo
docker build -t local-product ./src/product-service
docker build -t local-gateway ./src/api-gateway
docker run -d --name azd-product --network azd-microservices-demo \
  -p 127.0.0.1:8001:8000 local-product
docker run -d --name azd-gateway --network azd-microservices-demo \
  -p 127.0.0.1:8080:8080 -e PRODUCT_SERVICE_URL=http://azd-product:8000 local-gateway
curl --fail-with-body http://localhost:8080/api/products
```

צפוי: חמישה מוצרים. משתמשים ב-HTTP רק ברשת Docker המקומית הזו.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## ניטור

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` פותח תצוגה בפורטל; הוא אינו מזרים יומנים למסוף.
יש להפעיל את ה-SDK של Node **לפני טעינת Express ו-Axios**. התמיכה של
Application Insights 3.17.1 בגרסת זמן הריצה שנבדקה, Node.js 26.15.0, (מנוע Node 26 שלה
הוא בטווח `^26.12.1`). עקיפות npm משאירות בכוונה את המייצא בגרסה
`1.0.0-beta.47`, בהתאם לתלות של Azure Monitor 1.21.0, ואת OpenTelemetry API
בגרסה `1.9.1`, בתוך טווח התאימות של SDK 2.x. המייצא `beta.48` מביא אתו תלויות של SDK 3.x
; הכללת שני דורות ה-API בגרף הזה גרמה לשגיאות רישום
ולספק מעקב שאינו עושה דבר. שמרו על מגבלות התאימות האלה עד
שעדכון של ה-SDK יעבור את בדיקת הרגרסיה כשהטלמטריה מופעלת.
העקיפה של מכשור HTTP מקבעת את `@opentelemetry/instrumentation-http` ל-
`0.222.0` כדי לתקן את [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
גרסה זו מסירה ממקטעי בקשות נכנסות פרמטרים רגישים מוכרים של שאילתות, כגון פרטי
כניסה של כתובות URL חתומות. בדיקת הרגרסיה של הטלמטריה מאמתת את ההסרה הזו
תוך שמירה על פרמטרים לא רגישים של שאילתות.

ה-SDK של Node אוסף בקשות שער/ותלויות. Python משתמשת ב-
`microsoft-opentelemetry` ההפצה הנתמכת, ולא ב-OpenCensus שהוצאה משימוש. לפני יצירת Flask,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
מגדיר מכשור אוטומטי לבקשות Flask, מכשור לתלויות נתמכות
ויומני יישום. ייבאו את `Flask` **אחרי** הקריאה הזו: ה-
מכשיר מחדש את `flask.Flask`, ולכן ייבוא מוקדם יותר `from flask import Flask`
משאיר מחלקה ללא מכשור, גם אם רישום היומנים ותלויות ה-HTTP פועלים.
ההפצה קוראת את
`APPLICATIONINSIGHTS_CONNECTION_STRING` מהסביבה, ומוזרק כסוד של Container Apps באמצעות Bicep. לא מופעל מייצא טלמטריה
אם הערך חסר, כך שבדיקות מקומיות פועלות במצב לא מקוון. המכשור של Node ושל Python אמור
להעביר הקשר עקיבה סטנדרטי; עדיין נדרש אימות פריסה לקליטה ב-Azure ולמתאם בין שירותים.
העברת הקשר עקיבה סטנדרטי; עדיין נדרש אימות פריסה לקליטה ב-Azure ולמתאם בין שירותים.
עדיין נדרש אימות פריסה.

מקטעי HTTP SERVER נכנסים אמורים לאכלס את `requests`; מקטעי HTTP CLIENT יוצאים
ממלאים את `dependencies`. הודעות Python `logger.info` ממלאות את `traces`,
ולא את `requests`, גם כשהטקסט שלהן אומר „Request”. הודעות השער `console.log`
נשארות ביומני stdout; טלמטריה למסוף אינה מופעלת. דגימה
ועיכוב בקליטה גורמים לכך שלא בהכרח יהיה אותו מספר שורות בטבלאות האלה.
משתנה זמן ריצה שלא הוגדר `OTEL_SERVICE_NAME` יוצר תפקיד חלופי, כגון
`unknown_service:python3.15`; הדבר כשלעצמו אינו מעיד שמעקב הבקשות מקולקל.
משתנה זמן הריצה הזה אינו מוזרק כרגע באמצעות Bicep או ממופה מ-azd env.

ב-Application Insights Logs, צרו בקשות ובדקו:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

עבור הודעות יישום של Python:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

הביאו בחשבון עיכוב בקליטה ודגימה; אל תצפו למספר מדויק של בקשות או
להשהיה מובטחת. לא הוגדרו התראות מותאמות אישית או לוחות מחוונים.

## תרגילים מעשיים

### תרגיל 1: שינוי הקטלוג

**נקודת התחלה:** `src/product-service/main.py`.
**מטרה:** לאמת פריסה עצמאית של שירות.
שנו את המלאי של Laptop מ-50 ל-49 ברשימה הקבועה `products` , הריצו את
`azd deploy product-service`, ואז בקשו את `${GATEWAY_URL}/api/products/1`.

**קריטריוני הצלחה / פתרון:** HTTP 200 עם `"stock":49`. שחזרו את הערך 50 ופרסו מחדש.
**בעיה נפוצה:** עריכת שער ה-API במקום השירות שבבעלותו הקטלוג.
כך משנים את נתוני המקור, לא מסד נתונים מתמשך של מלאי.

### תרגיל 2: אימות תצורת העתקים

**נקודת התחלה:** `infra/app/product-service.bicep`.
**מטרה:** לראות שינוי בתשתית בלי לנחש לגבי שינוי קנה מידה אוטומטי.
שנו את `minReplicas: 1` ל- `minReplicas: 2`, הריצו את `azd up`, ואז:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**קריטריוני הצלחה:** המינימום שהוגדר הוא 2 והמקסימום נשאר 10.
שחזרו את המינימום ל-1 והריצו את `azd up`.
**בעיה נפוצה:** `azd deploy` לבדה אינה מחילה שינויים בתשתית משותפת שאינה קשורה.
אל תגדירו את `maxReplicas` לאפס כדי לדמות כשל.
כך מאמתים תצורה, ולא בדיקת עומס או מספר העתקים מיידי מובטח.

### תרגיל 3: בדיקת טיפול בשירות לא זמין באופן מקומי

**נקודת התחלה:** שני מכלי Docker המקומיים שלמעלה פועלים.
**מטרה:** להבחין בין כשל בשרת הקצה האחורי לבין מוצר חסר.
עצרו רק את מכל המוצר:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**קריטריוני הצלחה:** בזמן שהוא עצור, שער ה-API מחזיר 503 עם
`"error":"Product service unavailable"`; לאחר ההפעלה מחדש, הרשימה מחזירה 200.
במידת הצורך, נסו שוב לאחר השהיה קצרה בזמן ההפעלה.
**בעיה נפוצה:** עצירת שער ה-API בודקת סוג אחר של כשל (אין תגובת HTTP).

## עלויות ופערים לקראת ייצור

מספר העתקים מינימלי כברירת מחדל משאיר את משאבי המחשוב פעילים. גם המאגר והניטור
כרוכים בעלויות. אין סכום חודשי קבוע ומאומת $50/: העריכו את המעבד האזורי/והזיכרון,
שעות הפעלת העתקים, בקשות, מאגר ושמירת יומנים באמצעות
[מחשבון התמחור של Azure](https://azure.microsoft.com/pricing/calculator/).
. מחקו בהקדם את משאבי הלמידה.

עבודת ההכנה לייצור כוללת אימות זהות/והרשאות, זהויות מנוהלות מוגבלות להיקף הנדרש,
נתונים מתמשכים, אימות קלט/ותגובה, אימות יכולת התצפית,
בדיקות עומס/וכשל, CI/CD, התראות ונהלי התאוששות. הוספת שירות הזמנות,/תור או מסד נתונים היא משימת מימוש נפרדת, לא תרגיל שהושלם
ולא תכונה שכבר זמינה כאן.
הוספת שירות הזמנות, תור או מסד נתונים היא משימת מימוש נפרדת, לא תרגיל שהושלם או תכונה שכבר זמינה כאן.

## פתרון בעיות וניקוי

- **התמונה לא נמצאה במהלך ההקצאה הראשונה:** אתחול המערכת אמור להשתמש בתמונה ציבורית;
  בדקו את ברירות המחדל של פרמטר התמונה הראשי ואת המיפויים של מודולי הפריסה.
- **503 מהמוצרים:** בדקו את יומני המוצר, את גרסת התמונה ואת כתובת ה-URL הפנימית של HTTPS שהוזרקה.
- **נתיב לא צפוי מחזיר 404:** ממשק ה-API של המוצר הוא לקריאה בלבד; בדקו את הנתיב ולא מטפל CRUD שאינו קיים.
- **אין טלמטריה:** בדקו את מחרוזות החיבור של זמן הריצה בלי לחשוף אותן, ו-
  המתינו לקליטה. ודאו שמשתנה הסביבה של מחרוזת החיבור
  קיים לפני ההפעלה; הרצות מקומיות משאירות את הטלמטריה מושבתת בכוונה.
  הקפידו להפעיל את ה-SDK לפני ייבוא מסגרת העבודה ולהתקין את קובץ הנעילה שבמאגר
  באמצעות `npm ci`; דורות מעורבים של OpenTelemetry API עלולים להשבית בשקט את ספק Node.
  יומני עקיבות לבדם אינם מוכיחים שמכשור בקשות Flask פועל.

מתיקיית הדוגמה הזו:

```bash
azd down
```

בדקו את בקשות האישור למחיקה וודאו שקבוצת המשאבים הייעודית הוסרה.

[הקודם: ממשק API של Flask](../../../../../examples/container-app/simple-flask-api) · [הבא: יישום מסד נתונים](../../../../../examples/database-app) ·
[פיתוח בינה מלאכותית](../../../docs/chapter-02-ai-development/README.md) ·
[דף הבית של הקורס](../../../README.md) · [דיווח על בעיה](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->