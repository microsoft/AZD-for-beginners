# Flask ו-Azure SQL ב-App Service  

**רמה:** בינוני · **זמן:** 30–60 דקות לאחר השלמת התנאים המוקדמים

פריסת API לקריאה בלבד של Flask באמצעות Azure Developer CLI (`azd`). הדוגמה הזו משתמשת ב
אסימוני Microsoft Entra במקום בסיסמאות SQL. זהות מנוהלת היא זהות Azure
המשויכת ליישום שלך; Azure מספקת את פרטי הכניסה שלה.

אותו **Dockerfile פועל באופן מקומי וב־Linux App Service**. בניגוד לפריסת מקור/ZIP
בפריסה זו מותקן גם מנהל ההתקן המערכתי של Microsoft SQL ODBC עצמו, וכן
חבילות Python. סיסמאות, מפתחות API או פרטי כניסה של מנהל הרישום אינם
נדרשים.

## מה תלמדו  

תספקו את התשתית, תאתחלו את מסד הנתונים בתור מנהל
הפריסה, ואז תריצו את ה-API כזהות נפרדת עם הרשאות קריאה בלבד.

תוכלו גם להבחין בין מוצר חסר (404) לבין השבתה של מסד נתונים (503 ב-
נקודת הקצה לבדיקת מוכנות), ולהריץ בדיקות מקומיות ללא מנוי Azure.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

משאבים: קבוצת משאבים ייעודית, תוכנית App Service מסוג B1 עבור Linux, אפליקציית Web App מבוססת מכולה,
Azure Container Registry בסיסי, זהות מנוהלת שהוקצתה על ידי המשתמש, SQL שזמין ל-Entra בלבד
שרת, מסד נתונים SQL בסיסי בנפח 2 ג״ב, Application Insights ו-Log Analytics.

## דרישות מוקדמות  

לצורך הפריסה, התקן את הכלים שלהלן. Docker חייב לפעול עם קונטיינרים של Linux.
ה-Python במחשב המארח מריץ רק hooks לפריסה המשתמשים בספרייה הסטנדרטית; הוא אינו זקוק ל
Flask, ל-pyodbc או למנהל התקן ODBC המותקן באופן מקומי.

השתמשו ב **אותו חשבון Azure, דייר ומינוי** עבור `az` ו `azd`.
תבנית ברירת המחדל מצפה למשתמש אנושי לצורך פריסה, ולא לישות שירות של CI.

• **Azure Developer CLI:** יציבה `azd` **1.40.1 ואילך**, עם תמיכה בפריסת מכלים של App Service.
• **Azure CLI:** היכנס באמצעות זהות שיכולה להפוך למנהל המערכת של SQL ב-Entra.
• **Docker:** בנייה והרצה של Linux `amd64` מכולות, כולל במחשבי פיתוח מבוססי ARM.
• **Python:** Python 3.10 ואילך במחשב המארח עבור ה-hooks; תמונת היישום משתמשת ב- **3.15.3**, הגרסה היציבה האחרונה שאומתה ב-2026-12-10.
• **PowerShell 7:** נדרש עבור hooks של azd ב-Windows. ה-hooks של POSIX משתמשים ב- `sh` וגם ב- `python3`.
• **הרשאות Azure:** יצירת משאבים וכן `Microsoft.Authorization/roleAssignments/write`, לדוגמה Contributor ו-Role Based Access Control Administrator בהיקף הפריסה. תהליך הקצאת המשאבים מעניק לאפליקציה את AcrPull בהיקף של ACR, ולגורם המבצע את הפריסה את AcrPush.
• **רשתות:** ברר מהי כתובת ה-IPv4 הציבורית היוצאת של המחשב שלך. VPN או פרוקסי ארגוני עשויים לשנות את הכתובת ש-SQL רואה.

```powershell
azd version
az version
docker version
azd auth login
az login
```

תלויות Python נעולות לגרסאות יציבות שנבדקו ב-2026-12-10:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1, וכן
microsoft-opentelemetry 1.6.0. התמונה משתמשת ב-Debian 13 (Trixie), הנתמכת על ידי
Microsoft ODBC Driver 18, ומתקינה את החבילה העדכנית `msodbcsql18` מתוך
המאגר של Microsoft עבור Debian 13. בניית התמונה מחייבת קבלת הסכם הרישיון של מנהל ההתקן (EULA).
בניית Docker משתמשת כברירת מחדל באינדקס PyPI הציבורי; `PYTHON_PACKAGE_INDEX` הוא ארגומנט בנייה
אופציונלי עבור מראת חבילות HTTPS מהימנה של הארגון.
לעולם אל תציבו פרטי גישה למראה בארגומנטים של הבנייה.

## פריסה ואתחול

הפקודות הבאות משתמשות ב-PowerShell משורש המאגר. ספקו את כתובת ה-IPv4 הציבורית שלכם
באופן פרטי; אל תדביקו פרטי חשבון או אסימונים במקומות כמו
Git, דיווחים או יומנים. `azd` מאחסן ערכי סביבה בנתיב המוחרג `.azure`
בתיקייה.

הקצאת משאבים משנה משאבי Azure ויוצרת את הקצאות התפקידים המתועדות.
בדקו את התבנית ואת השלכות העלות לפני הפעלתה.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

בחרו אזור נתמך כשתתבקשו. `AZURE_PRINCIPAL_ID`, שמסופק על ידי azd,
הופך למנהל Entra של SQL. אימות באמצעות סיסמת SQL מושבת.
תהליך ההקצאה משאיר הפניה ממתינה לתמונת קונטיינר; האתר מתחיל להציג
את היישום רק לאחר ש `azd deploy` בונה, דוחף ובוחר את התמונה שלו.

ה `postprovision` הוק:

1. יוצר עותק מקומי של תמונת היישום עם תג ייחודי.
2. משיג אסימון גישה המוגבל ל-SQL מתוך הפעלת Azure CLI שלך, באמצעות
   המנוי שהוקצה.
3. מעביר את האסימון הזה למכולה קצרת־חיים דרך **stdin**, ולא כארגומנטים של פקודה,
   קובץ סביבה, שכבת תמונה או פלטי פריסה.
4. יוצר `dbo.products` ומזריע חמש שורות רק כשהטבלה ריקה.
5. יוצר משתמש הכלול במסד הנתונים עבור הזהות המנוהלת של היישום ומעניק
   **הרשאת SELECT על `dbo.products` בלבד**. יצירה מפורשת המבוססת על SID מונעת את הצורך ב
   הרשאות לקריאת ספרייה עבור זהות שרת ה-SQL. עבור `TYPE = E`
   זהויות מנוהלות, SID זה מקודד את **מזהה הלקוח**, ולא את
   מזהה אובייקט/ישות. ה-hook קורא את `WEB_IDENTITY_CLIENT_ID`; היישום בוחר
   באותה זהות דרך `AZURE_CLIENT_ID`.
   מזהי ישות נשארים נכונים עבור הקצאות תפקידים ב-Azure, אך אסור להשתמש בהם עבור SID זה של SQL.
6. מבצע commit באופן אטומי, או מבצע rollback במקרה של כשל, ואז מסיר את המכולה שלו ואת
   התמונה בעלת התג הייחודי. נעילת יישום טרנזקציונית מסדרת את הרצות תהליך האתחול.
   הבעלות על הטרנזקציה נשארת בידי ODBC (`autocommit=False` ו־
   `commit()`/`rollback()`); לא מתווסף SQL מפורש `BEGIN TRANSACTION` בנוסף לכך.
   ההצלחה נרשמת ביומן רק לאחר שההתחייבות וסגירת החיבור הושלמו.

האפליקציה לעולם אינה מאתחלת סכימה או מזינה נתונים בעת ההפעלה, ואין לה הרשאות DDL/כתיבה
הרשאות. Gunicorn רק משרת בקשות. תהליך האתחול מנסה שוב לזמן קצר עד שמתקבלת מוכנות של SQL
אם הפעולה נכשלת, בדקו את זהות ה-CLI שלכם, את מנהל המערכת של SQL Entra ואת
כתובת חומת האש, ואז נסו שוב:

```powershell
azd hooks run postprovision
azd deploy
```

מחיקת/החלפת זהות היישום אינה ממפה מחדש בשקט משתמש קיים
ב-SQL: תהליך האתחול נכשל כדי שמנהל מערכת יוכל לבדוק תחילה את המשתמש הזה.
ההגירה מגרסה ישנה יותר של הדוגמה הזו, המבוססת על סיסמה, צריכה להשתמש בסביבת
**azd חדשה**; המרת שיטת האימות והמשתמשים של שרת קיים
היא הגירה ניהולית נפרדת.

## אמת את ה-API שנפרס

לאחר הפריסה, קראו לנקודות הקצה שלהלן. ל-API אין ממשק משתמש בדפדפן או תמיכה בכתיבה דרך
נתיבים. טבלה ריקה היא תקינה; במסד נתונים שלא נעשה בו שינוי, אמורים לראות חמישה
מוצרים.

`/health` בודק שהיישום יכול לבצע שאילתה בטבלת **המוצרים בפועל**, ולא רק
לפתוח חיבור. לכן הוא מזהה סכימה חסרה והרשאת SELECT חסרה
וכן כשלים בחיבור.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

צפוי: דף הבית 200; בדיקת תקינות 200 עם `status: healthy`; חמישה מוצרים; מחשב נייד במחיר
1299.99; מזהה שאינו קיים 404. כשל במסד הנתונים מחזיר בדיקת תקינות 503 ושאילתה 500,
עם הודעות שגיאה כלליות שאינן חושפות את פרטי החיבור של/החשבון.

## אימות מקומי ללא Azure

הפקודות האלה בונות את סביבת זמן הריצה האמיתית ומריצות בדיקות יחידה של הספרייה הסטנדרטית.
הבדיקות מדמות חיבורי SQL ופרטי גישה, **לא** ניתוב Flask או סריאליזציה של תגובות. התחברות ל-Azure, שירות SQL, סוד או יעד טלמטריה אינם
נדרשים
לכך.

מתקן ה-HTTP שלהלן משתמש במפורש ב **SQL מדומה**: הוא מאמת את Gunicorn ואת חוזה ה-HTTP, ולא את
חוזה ה-HTTP, ולא את האימות מול Azure SQL או את תחביר SQL. קובצי הבדיקות אינם כלולים
בתמונת האפליקציה.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

לבדיקת HTTP מקומית בזמן אמת, בחרו שם ייחודי למכולה ופורט שלא נמצא בשימוש:

```powershell
$Name = "database-app-mock-$([guid]::NewGuid().ToString('N').Substring(0,12))"
docker run -d --platform linux/amd64 --name $Name -p 127.0.0.1:18080:8000 `
  --mount "type=bind,source=$Sample\tests,target=/tests,readonly" `
  database-app:local gunicorn --bind 0.0.0.0:8000 --pythonpath /app `
  --chdir /tests mock_wsgi:application
try {
    curl.exe --fail-with-body http://127.0.0.1:18080/health
    curl.exe --fail-with-body http://127.0.0.1:18080/products
} finally {
    docker rm -f $Name
}
```

המתן רגע עד ש-Gunicorn יתחיל לפעול לפני שליחת בקשות. כדי לבדוק כשלים,
הפעל את התמונה כרגיל **ללא הגדרות SQL**: `/` נשאר 200 ו `/health`
מחזיר 503. בכוונה אין מתג בזמן ריצה שמפעיל מסד נתונים מזויף.

הידור של תשתית ללא הקצאה:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## פיתוח מקומי עם SQL אמיתי

התקן Python 3.15 ואת Microsoft ODBC Driver 18 לפיתוח מקומי.
האפליקציה משתמשת בזהות Azure CLI שלך כאשר `AZURE_CLIENT_ID` אינו מוגדר. Azure מגדירה את
המשתנה הזה לזהות המנוהלת שהוקצתה במכולה שנפרסה.

היכנס כמנהל SQL Entra שהוקצה, או בקש ממנהל
ליצור משתמש מפתח נפרד עם הרשאות מתאימות למסד הנתונים. ודא
שכלל חומת האש למפתחים תואם לכתובת היוצאת הנוכחית שלך.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` הוא הפניה, **ולא נטען אוטומטית**. האפליקציה בונה מחרוזת
חיבור מוצפנת מהגדרות נפרדות של שם המארח/ומסד הנתונים, ומספקת
אסימון גישה חדש של Entra עבור כל חיבור. איגום ODBC מושבת, כך ש־
לא נעשה שימוש חוזר באופן בלתי צפוי בחיבורים סגורים שאומתו באמצעות אסימון.

## ניטור וטיפול בבעיות

האפליקציה משתמשת ב־ **Microsoft OpenTelemetry Distro**, , שכעת מומלצת על ידי
Microsoft Learn עבור מכשור חדש של Python והעברות מ־OpenCensus.
היא מאותחלת לפני Flask ובוחרת רק את ה־ `database_app` logger.
הגדרות Application Insights מסופקות באמצעות תשתית, ולא נשמרות בקוד כ־
מחרוזות חיבור או כפלטי פריסה מודפסים.

טלמטריה אוטומטית של בקשות Flask ויומני יישום בעלי שם מופעלים כאשר
`APPLICATIONINSIGHTS_CONNECTION_STRING` קיים. הדבר **אינו** מגדיר
ביקורת SQL, מקטעי תלות של SQL, התראות או רשת פרטית. בדיקות מקומיות
משאירות את הטלמטריה מושבתת. אין לאתחל גם את ההפצות של Microsoft וגם את ההפצות של Azure Monitor
באותו תהליך, או להפעיל אינסטרומנטציה אוטומטית כפולה של App Service.

לאחר שליחת בקשות, בדקו את יומני Application Insights, תוך התחשבות בעיכוב בקליטת הנתונים:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **פריסת תמונת המכולה נכשלת:** בדקו את גרסת azd, את Docker, את פלט נקודת הקצה של ACR ואת הפצת הקצאת התפקידים ברישום. נסו שוב `azd deploy` לאחר הפצת ההרשאות; אל תפעילו סיסמאות מנהל עבור הרישום.
• **שגיאות ODBC:** התמונה מתקינה את Driver 18 וגם את `libgssapi-krb5-2`. פיתוח מקומי זקוק לאותו מנהל התקן נתמך; התקנת pyodbc לבדה אינה מספיקה.
• **האתחול נכשל:** ודאו שזהות ה-CLI והמינוי תואמים ל-azd, בדקו `SQL_CLIENT_IP`ולאחר מכן הריצו שוב את ה-hook. ה-hook מסתיר בכוונה חריגות גולמיות של פרטי התחברות/חריגות של מנהל ההתקן.
  כשלים מדווחים רק על SQLSTATE ועל קודי שגיאה מספריים של SQL, ולעולם לא על הודעת מנהל ההתקן
  SQLSTATE `42000` עם קוד SQL `40615` מצביע על חסימה בחומת האש של SQL.
  שירות HTTPS להחזרת כתובת IP, שניגשים אליו דרך proxy, עשוי לדווח על כתובת IP ציבורית שונה
  מכתובת ה-IP היוצאת שבה משתמש חיבור ה-SQL/חיבור TDS. בדקו באופן פרטי את כתובת היציאה בפועל של לקוח ה-SQL, ואפשרו רק את כתובת ה-IPv4 המדויקת הזו;
  לעולם אל תרחיבו את חומת האש כך שתאפשר את כל כתובות הלקוחות לצורכי פתרון בעיות.
  תקינות 503
• **בדקו את הסכימה, את SID של המשתמש הכלול, את הרשאת SELECT ואת חומת האש של SQL. לעולם אל תשביתו אימות TLS כדי לעקוף שגיאת חיבור.:** יומני ריצה מכילים רק SQLSTATE וקודי SQL מספריים. במקרה של כשלי התחברות,
  ודאו ש-SID של SQL מקודד את מזהה הלקוח של הזהות המנוהלת שנבחרה
  מזהה הלקוח **תהליך האתחול דוחה בכוונה משתמש קיים עם SID שונה; על**.
  מנהל מערכת לבדוק וליצור מחדש את משתמש הדוגמה במקום למפות אותו מחדש
  בשקט.
  שינויי סכימה
• **עדכנו את מיגרציות האתחול הניהוליות:** והריצו שוב את ה-hook./לבדו אינו יכול לשנות את הסכימה בכוונה. `azd deploy` לבדו אינו יכול לשנות את הסכימה בכוונה.

## תרגילים, עלויות וניקוי

נסה מזהה מוצר שאינו קיים, ואז קבע את מחירו של מוצר לאפס באמצעות SQL Query
Editor כמנהל מערכת. `/products/1` אמור להחזיר `0.0`, ולא `null`.
שחזר את המחיר המקורי לאחר מכן. אל תתרגל על נתוני ייצור.

B1 App Service, Basic SQL ו-Basic ACR כרוכים בחיובים שוטפים; Log Analytics
קליטת נתונים ואחסון עשויים להוסיף עלויות. עצירת אפליקציית האינטרנט אינה מפסיקה את חיובי App Service
של התוכנית. עיינו ב [מחשבון התמחור](https://azure.microsoft.com/pricing/calculator/).

**קיצורי דרך להדרכה:** רשת ציבורית של SQL מופעלת. `AllowAzureServices`
מתיר תעבורה שמקורה ב-Azure ממינויים של לקוחות אחרים, וכן
את האפליקציה הזו, שעדיין כפופה להרשאה של Entra. `DeveloperBootstrap` מאפשר את שלך
כתובת IP אחת שסופקה ונשמרת, כך שהפעלה חוזרת של bootstrap/מאפשרת פיתוח מקומי.
הסירו את הכלל הזה כשאין בו עוד צורך, או הסירו את הדוגמה כולה באמצעות azd.
בסביבת ייצור נדרשים גם אימות API ורשת פרטית/עם היקף מוגדר, ותהליכים פורמליים של
מיגרציה, סקירת יכולת תצפית, בדיקות גיבוי/ושחזור, וכן עדכוני תלויות.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

עיין בהנחיית המחיקה והסר רק את המשאבים הייעודיים של הדוגמה.
הסר את תמונת הבדיקה המקומית שלך באמצעות `docker image rm database-app:local`.

## הפניות רשמיות

המימוש נבדק מול המקורות האלה בתאריך **2026-12-10**.
פריסה בענן, אימות Entra/הרשאות וקליטת טלמטריה עדיין
דורשים מנוי בפועל כדי לאמת זאת; תחליפים מקומיים אינם מוכיחים זאת.

• [מהדורות יציבות של Python](https://www.python.org/downloads/)
• [הגדרת Microsoft OpenTelemetry עבור Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [קוד המקור של הפצת Microsoft OpenTelemetry](https://github.com/microsoft/opentelemetry-distro-python)
• [קונטיינרים של App Service עם azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [הוקים של azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 ב-Linux](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [אסימוני גישה של Entra עבור ODBC](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER עם SID ו-TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [תצורת Entra עבור Azure SQL](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[דוגמאות לקונטיינרים](../../../../examples/container-app) · [דף הבית של הקורס](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->