# יומן שינויים - AZD למתחילים

## מבוא

יומן שינויים זה מתעד את כל השינויים, העדכונים והשיפורים הבולטים במאגר AZD למתחילים. אנו פועלים לפי עקרונות ניהול גרסאות סמנטי ומתחזקים יומן זה כדי לעזור למשתמשים להבין מה השתנה בין הגרסאות.

## יעדי למידה

עיון ביומן שינויים זה יאפשר לכם:
- להישאר מעודכנים בתכונות חדשות ובתוספות תוכן
- להבין אילו שיפורים בוצעו בתיעוד הקיים
- לעקוב אחר תיקוני באגים ותיקונים להבטחת הדיוק
- לעקוב אחר התפתחות חומרי הלמידה לאורך זמן

## תוצאות למידה

לאחר עיון ברשומות יומן השינויים, תוכלו:
- לזהות תוכן ומשאבים חדשים הזמינים ללמידה
- להבין אילו מקטעים עודכנו או שופרו
- לתכנן את מסלול הלמידה שלכם על סמך החומרים העדכניים ביותר
- לתרום משוב והצעות לשיפורים עתידיים

## היסטוריית גרסאות

### [Unreleased] - 2026-12-10

#### מודרניזציה ואימות של דוגמאות
- תועדו גרסת azd **1.40.2**, תלויות היישומים המקומיים הנוכחיים, וכן ההבדל בין מהדורת הליבה הנוכחית לבין הגרסה המינימלית של חבילת Foundry.
- בוצעה מודרניזציה לארבעת היישומים המקומיים ואומתה התנהגותם המתועדת המגובה ב-Azure: CRUD ב-Flask, שער/בקשות מוצרים וט telemetry מתואם, התמדה ב-SQL עם הזהות המנוהלת הנכונה, וצ'אט ללא סיסמה עם היסטוריית שיחות.
- תוקנו ערכי ברירת המחדל של מודל הקמעונאות/הגרסה/וה-SKU, ונוסף בודק הסקה סינתטי מבוסס Entra עם הגנות לתגובה שהושלמה, תשובה מדויקת, מבנה הטמעות, הפניה מחדש ושגיאות פרטיות. אחת עשרה בדיקות רגרסיה לקמעונאות פועלות ב-CI של התיעוד ללא פרטי Azure.
- נבנתה תמונת התכונות המלאה של מכל הפיתוח Bookworm ותוקנו בעיות בתכונות Docker, בהתקנת חבילות Node אופציונליות ובאריזת Azure CLI.
- ננעלו עשרה מאגרים חיצוניים ותועדו כל 20 תוצאות הרכיבים: ארבע תמונות, שני תהליכי הידור של C# API וחמש בדיקות בנייה של מודולי Java/הושלמו; תשע יחידות עדיין חסומות.

#### תיעוד ומסלול למידה
- קישור אל [רשומת אימות לדוגמה](examples/VALIDATION.md) מנקודות הכניסה של הקורס והפרקים, תוך הפרדה בין סקירות פרקים היסטוריות לבין בדיקות דוגמאות שבוצעו לאחרונה.
- עודכנו [מדריך הלימוד](resources/study-guide.md) ומדריכי ההתחלה למתחילים, כך שישתמשו בדוגמת Flask המתוחזקת במקום בתבניות todo שהועברו לארכיון.
- הובחנה ההפרדה בין יישומים מקומיים שניתן להריץ, מצייני מקום קמעונאיים, בניית קוד מקור חיצוני, הסקת מודלים ועבודה לקראת מוכנות לייצור.
- תועדו חמש תוכניות פריסה חיצוניות נפרדות, קלטים סינתטיים בלבד, אימות ללא סיסמה ובעלות מפורשת על הניקוי.

#### מגבלות ופרטיות
- הקצאה מלאה של משאבים קמעונאיים במספר אזורים עדיין חסומה עקב מגבלת קיבולת שירות והגבלה בצד השירות. הסקת הטמעות של מלאי בהצלחה/אינה מאשרת את תקינותו של היישום הקמעונאי המלא.
- פעולת post-create ברירת המחדל של מכל הפיתוח נתקלה בכשלים של TLS ב-PyPI הציבורי; הנתיב המפורש דרך מראה עם אימות אישור הצליח. לא נבדקו סביבת זמן ריצה של Docker-in-Docker עם הרשאות מוגברות והפעלה אינטראקטיבית של Codespaces.
- בדיקות הבנייה החיצוניות השתמשו בקוד מקור ציבורי נקי, ונתיבי העברה חלופיים לחבילות ציבוריות סומנו במפורש; לא נעשה שימוש בפריסות ענן חיצוניות, בנתונים פרטיים, במפתחות API שמורים או בסיסמאות.
- הרשומות הציבוריות אינן כוללות מזהי חשבונות או משאבים פרטיים/ערכי נקודות קצה, ייצואי סביבה, אסימונים, פלטי מודלים או וקטורים. הפניות בארכיון ורשומות ישנות יותר ביומן השינויים הן היסטוריות ואינן המלצות פריסה עדכניות.
- הניקוי הקמעונאי שאושר בנפרד הושלם, והיעדר קבוצת המשאבים אומת במפורש. קבוצת Foundry הייעודית לצ'אט עדיין קיימת ונשמרה; הקבוצות הזמניות המקוריות וקבוצת החלופה שלא נעשה בה שימוש אינן קיימות. לא הוגשה שוב בקשת מחיקה, ולא בוצעה מחיקה של משאבים לא קשורים או מחיקה סופית של פריטים שנמחקו זמנית.

### [v3.25.0] - 2026-11-09

#### ההרחבה של Microsoft Foundry 1.0 זמינה כעת באופן כללי

החבילה `microsoft.foundry` 1.0 היא **זמינה באופן כללי**, כפי שהוכרז ב- [5 בנובמבר 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). הקורס מלמד כעת את תהליך העבודה של גרסת GA שפורסמה, ולא גרסה עתידית. התחילו לעבוד עם AZD **1.37.0 ואילך** ו `azd ext install microsoft.foundry`.

#### זמין בעדכון זה של הקורס
- ההנחיות באנגלית משתמשות בחבילת GA כנתיב ההתקנה המוגדר כברירת מחדל ומסבירות על שבע הרחבות הליבה, שכל אחת מהן מנוהלת בגרסה עצמאית.
- מדריך [לסוכן מתארח](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) עוסק בדוגמת Responses API של Python Agent Framework במעלה הזרם, ב-uv העדכני, ב-Python 3.13 ואילך, בבחירת פרויקט חדש או קיים/ובשימוש חוזר במודלים ובסקירה של `azure.yaml`.
- תהליך העבודה ממקומי לענן כולל בדיקות באמצעות Agent Inspector, עלויות קריאות למודל המגובות ב-Azure, בניות קוד מרוחקות, הפעלה בפריסה, מעקב בענן, תצוגה מקדימה של פריסה, יומנים ואבחון.
- הנחיות נפרדות להערכה עוסקות ביצירה ובסקירה של מערכי נתונים/וקריטריונים, בהגדרת הערכה בעלת שם, ברישום נכסים ובבדיקת תוצאות. הוראות ישנות יותר לאופטימיזציית הערכה/נותרו כחלק מהיסטוריית ההעברה ואינן קו הבסיס של הגרסה הנוכחית.
- הנחיות Foundry ל-CI/ול-CD כוללות התקנת הרחבות ב-runner, פריסה מאומתת, גישה לנכסי הערכה/ושער איכות מפורש.
- הנחיות הניקוי מבחינות בין פרויקטים חדשים של Foundry לבין פרויקטים שנעשה בהם שימוש חוזר. הסדנה מקשרת לתרגיל GA נפרד בלי להחליף את הבדיקות הייחודיות לדוגמה שלה.
- ניווט הקורס, יעדי הלמידה, דרישות ההתקנה המוקדמות, דף העזר, השאלות הנפוצות ומדריך הלימוד משקפים את תהליך העבודה של GA. תרגומים שנוצרו אוטומטית אינם נערכים ידנית.

#### היקף הסקירה
- מבוסס על הודעת GA, ההנחיות המקושרות ב-Microsoft Learn ותצורת הדוגמה במעלה הזרם. לא בוצעו הקצאת משאבים פעילה ב-Azure, פריסה, הפעלת מודל או הערכה.
- הזמינות הכללית של החבילה אינה משמעה שכל תכונה אופציונלית, הרחבה עצמאית או SDK זמינים באופן כללי, ואינה מאשרת שהדוגמאות מוכנות לייצור.

### [v3.24.0]- 2026-11-04

#### תוקן
- תוקנו הניווט בקורס באנגלית, נתיבים של דפים שהועברו, עוגנים חסרים והפניות חיצוניות מיושנות, לרבות הקישור בפרק 2 למדריך AI לייצור.
- ההנחיות העדכניות נבדקו מול AZD 1.37.2, agents 1.0.0-beta.23 ו-evaluations 1.0.0-beta.2 שפורסמו. תועד תהליך ההעברה הנפרד של `azd ai eval` תהליך העבודה ותצורת האופטימיזציה.
- תוקנו דגלי CLI שאינם נתמכים, גבולות האימות, הנחיות לגבי סודות בסביבה בטקסט פשוט/עדכוני תשתית, תצורת מודלים ודוגמאות לשחזור הרסני.
- הסדנה עודכנה בהתאם לדוגמת AI Agents העדכנית, לרבות hooks בפועל, קלטי תצורה, בדיקות הערכה, נקודות כניסה ל-red teaming ויכולת תצפית.
- תוקנו טענות לגבי מימוש דוגמאות ותוקנו בעיות התצורה הקשורות של היישום/והתשתית/הקמעונאית. חומרי ארכיטקטורת הקמעונאות מובחנים במפורש מיישום עובד מלא.
- הוחזרה מטריצת השפות של CodeQL, נבחרה גרסת Node.js 24 הנתמכת עבור מכל הפיתוח, ומאמתים של ההתקנה הוגדרו לדווח על פקודות גרסה שנכשלו.

#### נוסף
- בודק עוגנים לקישורים באנגלית בלבד, ללא חיבור לרשת/בדיקות רגרסיה ותהליך עבודה של תיעוד שבונה גם את הסדנה במצב strict. תרגומים שנוצרו אוטומטית ותמונות מתורגמות אינם נכללים.

#### היקף האימות
- בדיקות קוד מקור, תחביר, תצורה, התנהגות מקומית וקישורי רשת אינן מוכיחות יכולת פריסה פעילה ב-Azure, מכסות, RBAC, זמינות מודלים באזור, חיוב, תאימות אבטחה או מוכנות לייצור.
- הרשומות הישנות שלהלן הן תיעוד היסטורי, ולא הוראות עדכניות לפקודות או לגרסאות.

### [v3.23.0] - 2026-07-13

#### רענון AZD 1.27.1: עדכון עדכניות הגרסאות
**גרסה זו מאמתת מחדש את הקורס מול `azd` `1.27.1` (המהדורה היציבה העדכנית ביותר, מיולי 2026) והרחבת סוכני ה-AI הנוכחית בתצוגה מקדימה `azure.ai.agents` `1.0.0-beta.5`, ומעדכנת את כל כרזות "אומת מול" לאחר פרסום הגרסאות 1.26.0, 1.27.0 ו-1.27.1.**

#### שינויים
- **✅ עודכן בסיס האימות** מ- `azd 1.25.6` (יוני 2026) ל- `azd 1.27.1` (יולי 2026) ב-README הראשי, בכל קובצי README של הפרקים, בשיעור מכל הפיתוח של פרק 1 (לרבות דוגמאות עם גרסאות נעולות), בשיעור התבניות המותאמות אישית של פרק 4, בשיעור ריבוי הסוכנים של פרק 5 ובמסמכי הסדנה
- **🤖 עודכן בסיס פרק 2** מ- `azd 1.23.12` (מרץ 2026) ל- `azd 1.27.1` ב- `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`, וגם `microsoft-foundry-integration.md`; תאריכי הערות האימות עודכנו ל-2026-07-13
- **🧩 שודרגה הרחבת סוכני ה-AI** מ- `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` לגרסה העדכנית `1.0.0-beta.5` ב-README של פרק 2 ובדוגמת האימות של `agents.md`
- **🧪 הסדנה** (`azd version` הפלט) עודכן ל- `1.27.1`

#### הערות על גרסאות azd הרלוונטיות (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** תמיכה ב-Go עבור Azure Functions ב-Flex Consumption, `azd config sub-filter` מסנני מנויים לפי דייר, חבילות הרחבה עצמאיות (`azd x pack --bundle`), וכן `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** מידול פרויקטים של Azure AI Foundry/וסוכנים ישירות ב- `azure.yaml` (אתחול ללא Bicep/וללא Terraform), תמיכה בפריסת מכלים עבור App Service (`host: appservice` + `language: docker`), פקודת `-s/--source` ישירה עבור `azd extension` ופקודות, וכן `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` דגל עבור `azd extension install`, מודלים שהוצאו משימוש אינם נכללים בקטלוג/בקשות מכסה כברירת מחדל, וכן כמה תיקוני באגים

#### קבצים שעודכנו
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md`
- `docs/chapter-01-foundation/dev-containers.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/custom-templates.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

### [v3.22.0] - 2026-06-16

#### השלמת פערים למתחילים #2: כתיבת תבניות, מכלי פיתוח, Pulumi, Azure DevOps, מנהלי שירות ועוד
**גרסה זו סוגרת את פערי הביניים שנותרו וזוהו בניתוח azd-coverage: כיצד ליצור ולפרסם תבנית משלכם, סביבות מכלי פיתוח/ו-Codespaces שניתנות לשחזור, ספק התשתית Pulumi, מדריך CI/ו-CD של Azure DevOps, אימות באמצעות מנהל שירות, הנחיות לבחירת מארח (AKS/ו-Spring Apps), `azd restore`/`azd package` הסברים, טיפול בשגיאות hooks ושיטות עבודה של סביבות/משותפות.**

#### נוסף
- **🧱 שיעור חדש בפרק 4** `docs/chapter-04-infrastructure/custom-templates.md` — כתיבת תבנית azd משלכם: מבנה נדרש (`azure.yaml`, `infra/`, `src/`), ה- `metadata.template` שדה, פרמטריזציה של תשתית באמצעות `uniqueString()` אסימון המשאב ותג `azd-env-name` בדיקה מקומית באמצעות `azd init --template <local-path>`, פרסום ב-GitHub ושליחה לגלריית Awesome AZD
- **📦 שיעור חדש בפרק 1** `docs/chapter-01-foundation/dev-containers.md` — סביבות azd שניתנות לשחזור באמצעות Dev Containers ו-GitHub Codespaces: `.devcontainer/devcontainer.json` מינימלי המשתמש בתכונה הרשמית `ghcr.io/azure/azure-dev/azd` , תכונות ספציפיות לשפה, `docker-in-docker` עבור מארחי מכלים, וכן `azd auth login --use-device-code` לכניסה מרוחקת
- **🧩 Pulumi עם azd** מקטע ב- `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, מבנה התיקיות של Pulumi, מיפוי של stacks לסביבות azd ופלטים נדרשים/תיוג, ותהליך העבודה הזהה של `azd up` / `azd down` זרימת עבודה
- **🎯 הנחיות לבחירת מארח** ב- `docs/chapter-04-infrastructure/provisioning.md` — השוואה נגישה למתחילים בין `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`, וכן `springapp`, עם הנחיות לבחירה ב-AKS או ב-Azure Spring Apps
- **🛠️ מדריך CI של Azure DevOps/ו-CD** ב- `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, חיבור שירות באמצעות איחוד זהויות של workload ((OIDC)), ה- `azure-dev.yml`שנוצר, והגדרת קבוצת משתנים
- **🔑 מנהלי שירות (תבנית 4)** נוספה ל- `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, אימות ללא אינטראקציה `azd auth login` באמצעות סוד לקוח לעומת פרטי OIDC מאוחדים/, מתי להשתמש בהם ואחסון בטוח של פרטי אימות
- **🪝 טיפול בשגיאות hooks** תת-מקטע ב- `docs/chapter-04-infrastructure/deployment-guide.md` — קודי יציאה ו- `set -e`, `continueOnError`, בדיקת hooks בבידוד באמצעות `azd hooks run`, מעטפות מערכת הפעלה ייעודיות ו- `--debug`
- **👥 צוותים / וסביבות משותפות** מקטע ב- `docs/chapter-03-configuration/configuration.md` — מה נמצא ב- `.azure/`, מה יש להוסיף ל-gitignore, סביבות לכל מפתח `azd env list`/`select`, ואספקת ערכי סביבה ב-CI/וב-CD
- **🧰 `azd restore` והרחיב את `azd package`** ההסברים ב- `resources/cheat-sheet.md` — שחזור התלויות ובניית ארטיפקט שניתן לפרוס, בלי לבצע פריסה

#### שונה
- **🧭 טבלת השיעורים בפרק 4** עודכנה כך שתכלול את השיעור החדש "כתיבת תבנית משלכם" (שיעור 3)
- **🧭 טבלת השיעורים בפרק 1** עודכנה כך שתכלול את השיעור החדש "Dev Containers ו-Codespaces" (שיעור 5); כותרות תחתונות לניווט חוברו בין `bring-your-own-app.md` לבין `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### השלמת פערים למתחילים: שיעור מעשי על ריבוי סוכנים, "הביאו את האפליקציה שלכם", Terraform והדרכה על CI/CD
**גרסה זו סוגרת את הפערים הגדולים ביותר במדריך מקיף למתחילים, באמצעות הוספת שני שיעורים מעשיים חדשים (הדרכה מעשית לפריסה של ריבוי סוכנים והוספת azd לאפליקציה קיימת), מבוא נגיש למתחילים ל-hooks, פרק על Terraform עם azd, הדרכה שלב אחר שלב על צינור GitHub Actions, הסבר על הרחבות התצוגה המקדימה החדשות ורשימת בדיקה מפורשת לאימות הפריסה.**

#### נוסף
- **🤝 שיעור חדש בפרק 5** `docs/chapter-05-multi-agent/multi-agent-basics.md` — הדרכה מעשית לחלוטין לפריסה של שני סוכנים (מתזמר + מומחים) באמצעות תבנית אמיתית (`contoso-creative-writer`), כולל הסבר מתי להשתמש בריבוי סוכנים, `azd up` תהליך העבודה, הבנת המשאבים שנפרסו, מעקב בין סוכנים, התאמה אישית וניקוי
- **📦 שיעור חדש בפרק 1** `docs/chapter-01-foundation/bring-your-own-app.md` — איך להוסיף את azd לפרויקט קיים באמצעות `azd init` ("שימוש בקוד שבתיקייה הנוכחית"), הבנת `azure.yaml` ו- `infra/`, `azd infra generate`, זיהוי המארח ופריסה באמצעות `azd up`
- **🌐 Terraform עם azd** נוסף לפרק `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` תצורה, `.tf` מבנה תיקיות, פלטים נדרשים של `AZURE_*` ותיוג, וכן תהליך העבודה הזהה של `azd-env-name` ו- `azd up` / `azd down` תהליך העבודה (סוגר את הפער שבו נטען שיש תמיכה ב-Terraform, אך הוצג רק Bicep)
- **⚙️ הדרכה שלב אחר שלב על GitHub Actions** ב- `docs/chapter-08-production/production-ai-practices.md` — ממאגר GitHub ועד לפריסות אוטומטיות: `azd pipeline config`, אישורים מאוחדים של OIDC (ללא סודות שמורים), הקובץ שנוצר `azure-dev.yml`, והנחיות בנוגע לסודות לעומת משתנים
- **🪝 מבוא למתחילים: "חדשים ב-hooks?"** ב- `docs/chapter-04-infrastructure/deployment-guide.md` — מהו hook, טבלה של שלבי hooks, hook ראשון בסיסי והפעלה ידנית של hooks באמצעות `azd hooks run`
- **✅ "רשימת בדיקה "אימות הפריסה שלכם"** נוספה לשלב 5 של `docs/chapter-01-foundation/first-project.md` — בדיקת עשן, בדיקת נקודת קצה של תקינות וקריטריוני הצלחה מפורשים
- **🧩 הסבר על הרחבות התצוגה המקדימה החדשות** `azure.ai.skills` ו- `azure.ai.connections` (מה הן ומתי כדאי להשתמש בהן) ב- `docs/chapter-08-production/production-ai-practices.md`

#### שונה
- **🧭 טבלת השיעורים בפרק 5** תוקנה: `multi-agent-basics.md` הוא כעת שיעור 1 (השיעור המעשי היחיד במלואו), תוך ציון מדויק ששיעור 2 נמצא בפרק 6 ושתרחיש Retail הוא מתווה ארכיטקטורה, ולא תבנית להפעלה בפקודה אחת
- **🧭 טבלת השיעורים בפרק 1** כוללת כעת את השיעור החדש "הביאו את האפליקציה שלכם" (שיעור 4)
- **🔗 כותרות תחתונות לניווט** עודכנו: `first-project.md` כעת מפנה קדימה אל `bring-your-own-app.md`

#### תוקן
- **🧱 נסגר הפער של Terraform, שעליו נטען אך שלא הוצג** — הקורס התייחס בעבר לתמיכה ב-Terraform בלי להציג אותה
- **🔀 תוקנו קישורים מטעים בין פרקי פרק 5** שיצרו רושם שקיימת הטמעה מלאה של ריבוי סוכנים, כשלמעשה היה רק מתווה ארכיטקטורה

#### קבצים שעודכנו
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(חדש)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(חדש)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### רענון AZD 1.25.6, פקודות מלאות למחזור החיים של סוכן ומיתוג מחדש של Aspire
**גרסה זו מאמתת מחדש את התאמת הקורס ל- `azd` `1.25.6` (יוני 2026) ול- `azure.ai.agents` `0.1.40-preview` הרחבה, מרחיבה את ההנחיות בנושא AI מ"יצירת שלד לסוכן" למחזור החיים המלא של הסוכן (בדיקה → הערכה → אופטימיזציה → בדיקה → מחיקה), מציגה את ההרחבות החדשות של `azure.ai.skills` ו- `azure.ai.connections` תצוגה מקדימה ומציינת את שינוי המיתוג של המוצר מ-".NET Aspire" ל-"Aspire".**

#### נוסף
- **🔁 כיסוי מלא של מחזור החיים של הסוכן** למתחילים ולמהנדסי AI ברחבי התיעוד:
  - `docs/chapter-01-foundation/azd-basics.md` — טבלת מחזור החיים (יצירת שלד → בדיקה → מדידה → שיפור → בדיקה → ניקוי) נוספה לסעיף ההרחבות ופקודות AI
  - `docs/chapter-08-production/production-ai-practices.md` — סעיף חדש בשם "ניהול מחזור החיים של הסוכן", הכולל `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, ו- `delete --force`
  - `resources/cheat-sheet.md` — הורחבו פקודות AI Agent עם `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, ו- `delete --force`
- **🧩 הרחבות תצוגה מקדימה חדשות** תועדו: `azure.ai.skills` (מיומנויות סוכן שניתנות לשימוש חוזר) ו- `azure.ai.connections` (חיבורי Foundry) נוספו לטבלת ההרחבות ולדף העזר
- **⏱️ הנחיות לתזמון תגובות** — `azd ai agent invoke` הדוגמאות מציינות כעת שהפקודה מציגה את ההשהיה הכוללת ואת הזמן עד לבייט הראשון
- **📌 כרזת גרסה** בקובץ README הראשי, שמפנה את הלומדים אל `azd version` ו- `azd upgrade`

#### שונה
- **✅ בסיס האימות עודכן** מ- `azd 1.23.12` (מרץ 2026) ל- `azd 1.25.6` (יוני 2026) בכל קובצי README של הפרקים ובמסמכי הסדנה
- **🤖 הערת ההרחבה בפרק 2** עודכנה מ- `azure.ai.agents` `0.1.18-preview` ל- `0.1.40-preview`
- **🧪 דוגמת האימות של הסדנה** (`azd version` הפלט) עודכן ל- `1.25.6`
- **🧭 הקטע "מה חדש ב-azd היום" בקובץ README"** רוענן כדי להציג את מחזור החיים המלא של הסוכן, הרחבות AI חדשות ותיקוני שימושיות אחרונים (`azd init` אידמפוטנטיות, `azd auth login` ניקוי אסימונים שפג תוקפם, `azd tool` הנחיה בהרצה הראשונה)
- **📖 קובץ agents.md של פרק 2 (אפשרות 4)** מפנה כעת את הלומדים לפקודות מחזור החיים שלאחר הפריסה, במקום לעצור ב- `azd up`

#### תוקן
- **🏷️ שמות מוצרים** — נוספה הערה על המיתוג מחדש של Aspire (".NET Aspire" נקרא כעת פשוט "Aspire"); התמיכה של azd ב-Aspire נותרה ללא שינוי
- **🔎 אימות גרסאות בזמן אמת** אושר מול ערוץ ההפצה של Azure Developer CLI: גרסת CLI יציבה `1.25.6` (2026-06-12) ו- `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### קבצים שעודכנו
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `resources/cheat-sheet.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

---

### [v3.19.1] - 2026-03-27

#### הבהרות לקליטת מתחילים, אימות הגדרות וניקוי סופי של פקודות AZD
**גרסה זו ממשיכה את סבב האימות של AZD 1.23 עם מעבר על התיעוד המתמקד במתחילים: היא מבהירה את ההנחיות לאימות באמצעות AZD תחילה, מוסיפה סקריפטים לאימות הגדרה מקומית, בודקת פקודות מרכזיות מול Azure CLI העדכני ומסירה את האזכורים האחרונים לפקודות מיושנות ממקור באנגלית מחוץ ליומן השינויים.**

#### נוסף
- **🧪 סקריפטים לאימות הגדרה למתחילים** עם `validate-setup.ps1` ו- `validate-setup.sh` כדי שהלומדים יוכלו לוודא את קיומם של הכלים הנדרשים לפני תחילת פרק 1
- **✅ שלבי אימות הגדרה מקדימים** בקובץ README הראשי ובקובץ README של פרק 1, כדי לזהות דרישות מקדימות חסרות לפני `azd up`

#### שונה
- **🔐 הנחיות אימות למתחילים** מתייחסות כעת בעקביות ל- `azd auth login` כמסלול העיקרי לתהליכי עבודה של AZD, כאשר `az login` מצוין כאפשרות בלבד, אלא אם משתמשים ישירות בפקודות Azure CLI
- **📚 תהליך הקליטה בפרק 1** מפנה כעת את הלומדים לאמת את ההגדרה המקומית שלהם לפני שלבי ההתקנה, האימות והפריסה הראשונה
- **🛠️ הודעות המאמת** מבדילות כעת בבירור בין דרישות חוסמות לאזהרות אופציונליות של Azure CLI במסלול למתחילים שמיועד ל-AZD בלבד
- **📖 מסמכי תצורה, פתרון בעיות ודוגמאות** מבחינים כעת בין אימות AZD נדרש לבין כניסה אופציונלית ל-Azure CLI, במקומות שבהם שניהם הוצגו בעבר ללא הקשר

#### תוקן
- **📋 אזכורי פקודות שנותרו במקור באנגלית** עודכנו לצורות העדכניות של AZD, כולל `azd config show` בדף העזר ו- `azd monitor --overview` במקומות שבהם נועדו להופיע הנחיות לסקירה כללית של Azure Portal
- **🧭 הטענות למתחילים בפרק 1** רוככו כדי להימנע מהבטחות יתר לגבי היעדר מוחלט של שגיאות או התנהגות שחזור לאחור בכל התבניות ומשאבי Azure
- **🔎 אימות CLI בזמן אמת** אישר תמיכה עדכנית ב- `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, וב- `azd down --force --purge`

#### קבצים שעודכנו
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `examples/container-app/README.md`
- `examples/database-app/README.md`
- `resources/cheat-sheet.md`
- `validate-setup.ps1`
- `validate-setup.sh`

---

### [v3.19.0] - 2026-03-26

#### אימות AZD 1.23.12, הרחבת סביבת הסדנה ורענון מודלי AI
**גרסה זו מבצעת סבב אימות תיעוד מול `azd` `1.23.12`, מעדכנת דוגמאות פקודות AZD מיושנות, מרעננת את הנחיות מודלי ה-AI כדי שישקפו את ברירות המחדל העדכניות ומרחיבה את הוראות הסדנה מעבר ל-GitHub Codespaces, כך שיתמכו גם ב-dev containers ובשיבוטים מקומיים.**

#### נוסף
- **✅ הערות אימות בפרקי הליבה ובמסמכי הסדנה** כדי לציין במפורש ללומדים המשתמשים בגרסאות CLI חדשות או ישנות יותר מהו קו הבסיס של AZD שנבדק
- **⏱️ הנחיות לגבי פסק זמן בפריסה** לפריסות של אפליקציות AI ממושכות באמצעות `azd deploy --timeout 1800`
- **🔎 שלבים לבדיקת הרחבות** עם `azd extension show azure.ai.agents` במסמכי תהליכי העבודה של AI
- **🌐 הנחיות מורחבות לסביבות הסדנה** הכוללות GitHub Codespaces, dev containers ושיבוטים מקומיים עם MkDocs

#### שונה
- **📚 קובצי README מבואיים של הפרקים** מציינים כעת בעקביות שהאימות בוצע מול `azd 1.23.12` בסעיפי היסודות, התצורה, התשתית, ריבוי הסוכנים, שלבי טרום-הפריסה, פתרון הבעיות והייצור
- **🛠️ אזכורים של פקודות AZD** עודכנו לצורות העדכניות ברחבי התיעוד:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` או `azd env get-value(s)` בהתאם להקשר
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` במקומות שבהם נועדה להופיע סקירה כללית של Application Insights
- **🧪 דוגמאות של Provision preview** פושטו לשימוש עדכני נתמך, כגון `azd provision --preview` ו- `azd provision --preview -e production`
- **🧭 תהליך הסדנה** עודכן כך שהלומדים יוכלו להשלים את המעבדות ב-Codespaces, ב-dev container או בשיבוט מקומי, במקום להניח שהן יבוצעו רק ב-Codespaces
- **🔐 הנחיות האימות** מעדיפות כעת את `azd auth login` לתהליכי עבודה של AZD, כאשר `az login` מוצג כאפשרות בלבד כשמשתמשים ישירות בפקודות Azure CLI

#### תוקן
- **🪟 פקודות התקנה ל-Windows** הותאמו לכתיב העדכני של החבילה `winget` במדריך ההתקנה
- **🐧 הנחיות התקנה ל-Linux** תוקנו כדי להימנע מהוראות לא נתמכות של מנהלי חבילות ספציפיים להפצות, ולהפנות במקום זאת לנכסי ההפצה היכן שמתאים `azd` הוראות מנהל חבילות
- **📦 דוגמאות למודלי AI** רועננו מערכי ברירת מחדל ישנים כגון `gpt-35-turbo` ו- `text-embedding-ada-002` לדוגמאות עדכניות כגון `gpt-4.1-mini`, `gpt-4.1`וגם `text-embedding-3-large`
- **📋 קטעי קוד לפריסה ולאבחון** תוקנו כדי להשתמש בפקודות עדכניות לסביבה ולסטטוס ביומנים, בסקריפטים ובשלבי פתרון בעיות
- **⚙הנחיות GitHub Actions** עודכנו מ- `Azure/setup-azd@v1.0.0` ל- `Azure/setup-azd@v2`
- **🤖 MCP/הנחיות להסכמה של Copilot** עודכנו מ- `azd mcp consent` ל- `azd copilot consent list`

#### שופרו
- **🧠 הנחיות פרק ה-AI** כעת מסבירות טוב יותר התנהגות הרגישה לתצוגה מקדימה `azd ai` התנהגות, התחברות ייחודית לדייר, שימוש עדכני בהרחבות והמלצות מעודכנות לפריסת מודלים
- **🧪 הנחיות לסדנה** כעת משתמשות בדוגמאות מציאותיות יותר של גרסאות ובניסוח ברור יותר להגדרת סביבה עבור מעבדות מעשיות
- **📈 מסמכי ייצור ופתרון בעיות** כעת מותאמים טוב יותר לדוגמאות עדכניות של ניטור, מודל חלופי ורמות עלות

#### קבצים שעודכנו
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-03-configuration/configuration.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-06-pre-deployment/preflight-checks.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `docs/chapter-07-troubleshooting/common-issues.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `workshop/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/1-Select-AI-Template.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`
- `workshop/docs/instructions/3-Deconstruct-AI-Template.md`
- `workshop/docs/instructions/5-Customize-AI-Template.md`

---

### [v3.18.0] - 2026-03-16

#### פקודות AZD AI CLI, אימות תוכן והרחבת תבניות
**גרסה זו מוסיפה `azd ai`, `azd extension`וגם `azd mcp` כיסוי פקודות בכל הפרקים הקשורים ל-AI, מתקנת קישורים שבורים וקוד שהוצא משימוש בקובץ agents.md, מעדכנת את דף העזר ומשדרגת מן היסוד את סעיף התבניות לדוגמה עם תיאורים מאומתים ותבניות Azure AI AZD חדשות.**

#### נוספו
- **🤖 כיסוי AZD AI CLI** בשבעה קבצים (שהופיע קודם רק בפרק 8):
  - `docs/chapter-01-foundation/azd-basics.md` — סעיף חדש בשם "הרחבות ופקודות AI" המציג את `azd extension`, `azd ai agent init`וגם `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — אפשרות 4: `azd ai agent init` עם טבלת השוואה (בין גישת התבנית לגישת המניפסט)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — סעיפי המשנה "הרחבות AZD עבור Foundry" ו"פריסה המתמקדת בסוכנים"
  - `docs/chapter-05-multi-agent/README.md` — מדריך ההתחלה המהירה מציג כעת גם מסלולי פריסה מבוססי תבנית וגם מסלולים מבוססי מניפסט
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — סעיף הפריסה כולל כעת את `azd ai agent init` האפשרות
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — סעיף המשנה "פקודות הרחבת AZD AI לאבחון"
  - `resources/cheat-sheet.md` — סעיף חדש בשם "פקודות AI והרחבות" עם `azd extension`, `azd ai agent init`, `azd mcp`וגם `azd infra generate`
- **📦 תבניות דוגמה חדשות של AZD AI** ב- `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — צ'אט RAG ב-.NET עם Blazor WebAssembly, ‏Semantic Kernel ותמיכה בצ'אט קולי
  - **azure-search-openai-demo-java** — צ'אט RAG ב-Java המשתמש ב-Langchain4J עם ACA/אפשרויות פריסה ב-AKS
  - **contoso-creative-writer** — אפליקציית כתיבה יצירתית מרובת סוכנים המשתמשת ב-Azure AI Agent Service, ‏Bing Grounding ו-Prompty
  - **serverless-chat-langchainjs** — RAG ללא שרתים באמצעות Azure Functions + LangChain.js + Cosmos DB, עם תמיכה בפיתוח מקומי באמצעות Ollama
  - **chat-with-your-data-solution-accelerator** — מאיץ RAG ארגוני עם פורטל ניהול, שילוב Teams ו-PostgreSQL/אפשרויות Cosmos DB
  - **azure-ai-travel-agents** — אפליקציית ייחוס לתזמור MCP מרובה סוכנים, עם שרתים ב-.NET, ‏Python, ‏Java ו-TypeScript
  - **azd-ai-starter** — תבנית התחלה מינימלית של תשתית Azure AI ב-Bicep
  - **🔗 קישור לגלריית Awesome AZD AI** — הפניה אל [גלריית awesome-azd AI](https://azure.github.io/awesome-azd/?tags=ai) (יותר מ-80 תבניות)

#### תוקן
- **🔗 ניווט agents.md**: קישורי הקודם/והבא תואמים כעת לסדר השיעורים בקובץ README של פרק 2 (שילוב Microsoft Foundry → סוכנים → פריסת מודל AI)
- **🔗 קישורים שבורים ב-agents.md**: `production-ai-practices.md` תוקנו ל- `../chapter-08-production/production-ai-practices.md` (שלושה מופעים)
- **📦 קוד שהוצא משימוש ב-agents.md**: הוחלף `opencensus` ב- `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 API לא תקין ב-agents.md**: הועבר `max_tokens` מ- `create_agent()` ל- `create_run()` בתור `max_completion_tokens`
- **🔢 ספירת אסימונים ב-agents.md**: הוחלף אומדן גס של `len//4` ב- `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: השירותים תוקנו מ-"Cognitive Search + App Service" ל-"Azure AI Search + Azure Container Apps" (מארח ברירת המחדל שונה באוקטובר 2024)
- **contoso-chat**: תיאור הפרויקט עודכן כך שיציין את Azure AI Foundry + Prompty, בהתאם לכותרת ולמחסנית הטכנולוגיות בפועל של המאגר

#### הוסר
- **ai-document-processing**: הוסרה הפניה לתבנית שאינה פעילה (המאגר אינו נגיש לציבור כתבנית AZD)

#### שופרו
- **📝 תרגילי agents.md**: תרגיל 1 מציג כעת את הפלט הצפוי ואת `azd monitor` השלב; תרגיל 2 כולל את קוד הרישום המלא; תרגיל 3 מחליף הנחיות מעורפלות בפקודות `FunctionTool` מוחשיות `prepdocs.py` פקודות
- **📚 משאבי agents.md**: קישורי התיעוד עודכנו למסמכים ולמדריך ההתחלה המהירה העדכניים של Azure AI Agent Service
- **📋 טבלת השלבים הבאים של agents.md**: נוסף קישור למעבדת הסדנה של AI, לכיסוי מלא של הפרק

#### קבצים שעודכנו
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### שיפור הניווט בקורס
**גרסה זו משפרת את הניווט בין פרקי README.md באמצעות טבלה משודרגת.**

#### שונה
- **טבלת מפת הקורס**: שופרה עם קישורים ישירים לשיעורים, הערכות משך ודירוגי מורכבות
- **ניקוי תיקיות**: תיקיות ישנות מיותרות הוסרו (פריסה/תחילת העבודה/קדם-פריסה/פתרון בעיות/)
- **אימות קישורים**: כל הקישורים הפנימיים, יותר מ-21, בטבלת מפת הקורס אומתו

### [v3.16.0] - 2026-02-05

#### עדכוני שמות מוצרים
**גרסה זו מעדכנת את אזכורי המוצרים למיתוג הנוכחי של Microsoft.**

#### שונה
- **Microsoft Foundry → Microsoft Foundry**: כל האזכורים עודכנו בקבצים שאינם קובצי תרגום
- **Azure AI Agent Service → Foundry Agents**: שם השירות עודכן כך שישקף את המיתוג הנוכחי

#### קבצים שעודכנו
- `README.md` - דף הנחיתה הראשי של הקורס
- `changelog.md` - היסטוריית גרסאות
- `course-outline.md` - מבנה הקורס
- `docs/chapter-02-ai-development/agents.md` - מדריך סוכני AI
- `examples/README.md` - תיעוד הדוגמאות
- `workshop/README.md` - דף הנחיתה של הסדנה
- `workshop/docs/index.md` - אינדקס הסדנה
- `workshop/docs/instructions/*.md` - כל קובצי ההנחיות לסדנה

---

### [v3.15.0] - 2026-02-05

#### ארגון מחדש של המאגר: שמות תיקיות לפי פרקים
**גרסה זו מארגנת מחדש את התיעוד לתיקיות ייעודיות לפי פרקים, לניווט ברור יותר.**

#### שינוי שמות תיקיות
התיקיות הישנות הוחלפו בתיקיות שמספרי הפרקים מופיעים בשמותיהן:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- נוסף: `docs/chapter-05-multi-agent/`

#### העברת קבצים
| קובץ | מאת | אל |
|------|------|---|
| azd-basics.md | getting-started/ | chapter-01-foundation/ |
| installation.md | getting-started/ | chapter-01-foundation/ |
| first-project.md | getting-started/ | chapter-01-foundation/ |
| configuration.md | getting-started/ | chapter-03-configuration/ |
| authsecurity.md | getting-started/ | chapter-03-configuration/ |
| microsoft-foundry-integration.md | microsoft-foundry/ | chapter-02-ai-development/ |
| agents.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-model-deployment.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-workshop-lab.md | microsoft-foundry/ | chapter-02-ai-development/ |
| production-ai-practices.md | microsoft-foundry/ | chapter-08-production/ |
| deployment-guide.md | deployment/ | chapter-04-infrastructure/ |
| provisioning.md | deployment/ | chapter-04-infrastructure/ |
| כל קובצי הקדם-פריסה | pre-deployment/ | chapter-06-pre-deployment/ |
| כל קובצי פתרון הבעיות | troubleshooting/ | chapter-07-troubleshooting/ |

#### נוספו
- **📚 קובצי README לפרקים**: נוצר קובץ README.md בכל תיקיית פרק, הכולל:
  - יעדי למידה ומשך
  - טבלת שיעורים עם תיאורים
  - פקודות התחלה מהירה
  - ניווט לפרקים אחרים

#### שונה
- **🔗 כל הקישורים הפנימיים עודכנו**: עודכנו יותר מ-78 נתיבים בכל קובצי התיעוד
- **🗺README.md הראשי**: מפת הקורס עודכנה בהתאם למבנה הפרקים החדש
- **📝 דוגמאות/README.md**: ההפניות ההדדיות עודכנו כך שיצביעו על תיקיות הפרקים

#### הוסר
- מבנה התיקיות הישן (getting-started/microsoft-foundry/deployment/pre-deployment/troubleshooting/ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### ארגון מחדש של המאגר: ניווט בין פרקים
**בגרסה זו נוספו קובצי README לניווט בין פרקים (הוחלפה בגרסה v3.15.0).**

---

### [v3.13.0] - 2026-02-05

#### מדריך חדש לסוכני AI
**גרסה זו מוסיפה מדריך מקיף לפריסת סוכני AI באמצעות Azure Developer CLI.**

#### נוספו
- **🤖 docs/microsoft-foundry/agents.md**: מדריך מקיף הכולל:
  - מהם סוכני AI ובמה הם שונים מצ'אטבוטים
  - שלוש תבניות לסוכנים להתחלה מהירה (Foundry Agents, ‏Prompty, ‏RAG)
  - תבניות ארכיטקטורה לסוכנים (סוכן יחיד, RAG, סוכנים מרובים)
  - הגדרת כלים והתאמה אישית
  - ניטור ומעקב אחר מדדים
  - שיקולי עלות ואופטימיזציה
  - תרחישים נפוצים לפתרון בעיות
  - שלושה תרגילים מעשיים עם קריטריונים להצלחה

#### מבנה התוכן
- **מבוא**: מושגי יסוד בסוכנים למתחילים
- **התחלה מהירה**: פריסת סוכנים באמצעות `azd init --template get-started-with-ai-agents`
- **תבניות ארכיטקטורה**: תרשימים חזותיים של תבניות לסוכנים
- **תצורה**: הגדרת כלים ומשתני סביבה
- **ניטור**: שילוב עם Application Insights
- **תרגילים**: למידה מעשית מדורגת (20–45 דקות לכל תרגיל)

---

### [v3.12.0] - 2026-02-05

#### עדכון סביבת DevContainer
**גרסה זו מעדכנת את תצורת מכל הפיתוח עם כלים מודרניים והגדרות ברירת מחדל משופרות לחוויית הלמידה של AZD.**

#### שונה
- **🐳 תמונת בסיס**: עודכנה מ- `python:3.12-bullseye` ל- `python:3.12-bookworm` (גרסת Debian היציבה העדכנית ביותר)
- **📛 שם המכל**: שונה מ-"Python 3" ל-"AZD for Beginners" לשם הבהירות

#### נוספו
- **🔧 יכולות חדשות ל-Dev Container**:
  - `azure-cli` עם תמיכה ב-Bicep מופעלת
  - `node:20` (גרסת LTS לתבניות AZD)
  - `github-cli` לניהול תבניות
  - `docker-in-docker` לפריסות של אפליקציות מכלים

- **🔌 העברת יציאות**: יציאות שהוגדרו מראש לצורכי פיתוח נפוצים:
  - 8000 (תצוגה מקדימה של MkDocs)
  - 3000 (אפליקציות אינטרנט)
  - 5000 (Python Flask)
  - 8080 (ממשקי API)

- **🧩 הרחבות VS Code חדשות**:
  - `ms-python.vscode-pylance` - השלמה אוטומטית משופרת של Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - תמיכה ב-Azure Functions
  - `ms-azuretools.vscode-docker` - תמיכה ב-Docker
  - `ms-azuretools.vscode-bicep` - תמיכה בשפת Bicep
  - `ms-azure-devtools.azure-resource-groups` - ניהול משאבי Azure
  - `yzhang.markdown-all-in-one` - עריכת Markdown
  - `DavidAnson.vscode-markdownlint` - בדיקת תקינות Markdown
  - `bierner.markdown-mermaid` - תמיכה בתרשימי Mermaid
  - `redhat.vscode-yaml` - תמיכה ב-YAML (עבור azure.yaml)
  - `eamodio.gitlens` - הצגה חזותית של Git
  - `mhutchie.git-graph` - היסטוריית Git

- **⚙️ הגדרות VS Code**: נוספו הגדרות ברירת מחדל למפרש Python, לעיצוב בעת שמירה ולהסרת רווחים מיותרים

- **📦 עודכן requirements-dev.txt**:
  - נוסף התוסף Minify של MkDocs
  - נוספה בדיקת pre-commit לאיכות הקוד
  - נוספו חבילות Azure SDK (azure-identity, azure-mgmt-resource)

#### תוקן
- **פקודה לאחר יצירת הסביבה**: כעת מתבצע אימות של התקנת AZD ו-Azure CLI בעת הפעלת המכולה

---

### [v3.11.0] - 2026-02-05

#### שדרוג מקיף של קובץ README למתחילים
**גרסה זו משפרת משמעותית את README.md כדי שיהיה נגיש יותר למתחילים, ומוסיפה משאבים חיוניים למפתחי AI.**

#### נוסף
- **🆚 השוואה בין Azure CLI ל-AZD**: הסבר ברור מתי להשתמש בכל כלי, עם דוגמאות מעשיות
- **🌟 קישורים מעולים ל-AZD**: קישורים ישירים לגלריית התבניות של הקהילה ולמשאבים לתרומה:
  - [גלריית Awesome AZD](https://azure.github.io/awesome-azd/) - יותר מ-200 תבניות מוכנות לפריסה
  - [שליחת תבנית](https://github.com/Azure/awesome-azd/issues) - תרומה לקהילה
- **🎯 מדריך להתחלה מהירה**: מקטע פשוט יותר להתחלת העבודה בשלושה שלבים (התקנה → התחברות → פריסה)
- **📊 טבלת ניווט לפי ניסיון**: הנחיות ברורות היכן להתחיל, בהתאם לניסיון של המפתח

#### שונה
- **מבנה README**: אורגן מחדש להצגת מידע הדרגתית — המידע החשוב מופיע תחילה
- **מקטע המבוא**: נכתב מחדש כדי להסביר את „הקסם של `azd up`” למתחילים גמורים
- **הוסרה כפילות בתוכן**: הוסר מקטע כפול לפתרון בעיות
- **פקודות לפתרון בעיות**: תוקנה `azd logs` הפניה לשימוש בפקודה תקינה `azd monitor --logs`

#### תוקנו
- **🔐 פקודות אימות**: נוספו `azd auth login` וגם `azd auth logout` אל cheat-sheet.md
- **הפניות לפקודות לא תקינות**: הוסרו ההפניות שנותרו אל `azd logs` ממקטע פתרון הבעיות ב-README

#### הערות
- **היקף**: השינויים הוחלו על README.md הראשי ועל המשאבים/cheat-sheet.md
- **קהל יעד**: השיפורים נועדו במיוחד למפתחים שחדשים ב-AZD

---

### [v3.10.0] - 2026-02-05

#### עדכון דיוק הפקודות של Azure Developer CLI
**גרסה זו מתקנת פקודות AZD שאינן קיימות לאורך התיעוד, ומבטיחה שכל דוגמאות הקוד משתמשות בתחביר תקין של Azure Developer CLI.**

#### תוקן
- **🔧 הוסרו פקודות AZD שאינן קיימות**: בדיקה ותיקון מקיפים של פקודות לא תקינות:
  - `azd logs` (אינו קיים) → הוחלף ב- `azd monitor --logs` או בחלופות של Azure CLI
  - `azd service` פקודות משנה (אינן קיימות) → הוחלפו ב- `azd show` ובפקודות Azure CLI
  - `azd infra import/export/validate` (אינן קיימות) → הוסרו או הוחלפו בחלופות תקינות
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` דגלים (אינם קיימים) → הוסרו
  - `azd provision --what-if/--rollback` דגלים (אינם קיימים) → עודכנו לשימוש ב- `--preview`
  - `azd config validate` (אינו קיים) → הוחלף ב- `azd config list`
  - `azd info`, `azd history`, `azd metrics` (אינם קיימים) → הוסרו

- **📚 קבצים שעודכנו עם תיקוני פקודות**:
  - `resources/cheat-sheet.md`: שכתוב מקיף של הפניות הפקודות
  - `docs/deployment/deployment-guide.md`: תוקנו אסטרטגיות שחזור ופריסה
  - `docs/troubleshooting/debugging.md`: תוקנו מקטעי ניתוח יומנים
  - `docs/troubleshooting/common-issues.md`: עודכנו פקודות לפתרון בעיות
  - `docs/troubleshooting/ai-troubleshooting.md`: תוקן מקטע ניפוי השגיאות של AZD
  - `docs/getting-started/azd-basics.md`: תוקנו פקודות הניטור
  - `docs/getting-started/first-project.md`: עודכנו דוגמאות לניטור ולניפוי שגיאות
  - `docs/getting-started/installation.md`: תוקנו דוגמאות העזרה והגרסה
  - `docs/pre-deployment/application-insights.md`: תוקנו פקודות לצפייה ביומנים
  - `docs/pre-deployment/coordination-patterns.md`: תוקנו פקודות לניפוי שגיאות של סוכנים

- **📝 עודכנה הפניה לגרסה**: 
  - `docs/getting-started/installation.md`: הערך המקובע `1.5.0` הוחלף בערך כללי `1.x.x` עם קישור לגרסאות שפורסמו

#### שונה
- **אסטרטגיות שחזור**: התיעוד עודכן לשימוש בשחזור מבוסס Git (ל-AZD אין יכולת שחזור מובנית)
- **צפייה ביומנים**: הפניות אל `azd logs` הוחלפו בהפניות אל `azd monitor --logs`, `azd monitor --live`, ובפקודות של Azure CLI
- **מקטע ביצועים**: הוסרו דגלי הפריסה המקבילית שאינם קיימים/והפריסה המצטברת; ניתנו חלופות תקינות

#### פרטים טכניים
- **פקודות AZD תקינות**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **דגלי azd monitor תקינים**: `--live`, `--logs`, `--overview`
- **תכונות שהוסרו**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### הערות
- **אימות**: הפקודות אומתו מול Azure Developer CLI v1.23.x

---

### [v3.9.0] - 2026-02-05

#### השלמת הסדנה ועדכון איכות התיעוד
**גרסה זו משלימה את מודולי הסדנה האינטראקטיבית, מתקנת את כל קישורי התיעוד השבורים ומשפרת את איכות התוכן הכוללת עבור מפתחי AI המשתמשים ב-Microsoft AZD.**

#### נוסף
- **📝 CONTRIBUTING.md**: מסמך הנחיות חדש לתרומה, הכולל:
  - הנחיות ברורות לדיווח על בעיות ולהצעת שינויים
  - תקני תיעוד לתוכן חדש
  - הנחיות לדוגמאות קוד ולמוסכמות של הודעות commit
  - מידע על מעורבות בקהילה

#### הושלם
- **🎯 מודול 7 בסדנה (סיכום)**: מודול הסיכום הושלם במלואו, וכולל:
  - סיכום מקיף של הישגי הסדנה
  - מקטע מושגי מפתח שנלמדו, העוסק ב-AZD, בתבניות וב-Microsoft Foundry
  - המלצות להמשך מסע הלמידה
  - תרגילי אתגר בסדנה עם דירוגי קושי
  - קישורים למשוב ולתמיכה בקהילה

- **📚 מודול 3 בסדנה (פירוק לגורמים)**: יעדי הלמידה עודכנו וכוללים:
  - הנחיות להפעלת GitHub Copilot עם שרתי MCP
  - הבנת מבנה התיקיות של תבניות AZD
  - תשתית כקוד (Bicep) דפוסי ארגון
  - הוראות למעבדה מעשית

- **🔧 מודול 6 בסדנה (הסרה)**: הושלם וכולל:
  - יעדים לניקוי משאבים ולניהול עלויות
  - `azd down` שימוש להסרה בטוחה של הקצאת תשתית
  - הנחיות לשחזור שירותים קוגניטיביים שנמחקו באופן רך
  - הצעות לחקירה נוספת של GitHub Copilot ושל Azure Portal

#### תוקן
- **🔗 תיקון קישורים שבורים**: תוקנו יותר מ-15 קישורים פנימיים שבורים בתיעוד:
  - `docs/ai-foundry/ai-model-deployment.md`: תוקנו נתיבים אל microsoft-foundry-integration.md
  - `docs/troubleshooting/ai-troubleshooting.md`: תוקנו הנתיבים אל ai-model-deployment.md ואל production-ai-practices.md
  - `docs/getting-started/first-project.md`: cicd-integration.md שאינו קיים הוחלף ב-deployment-guide.md
  - `examples/retail-scenario.md`: תוקנו נתיבים אל מדריך השאלות הנפוצות ואל מדריך פתרון הבעיות
  - `examples/container-app/microservices/README.md`: תוקנו הנתיבים אל דף הבית של הקורס ואל מדריך הפריסה
  - `resources/faq.md` וגם `resources/glossary.md`: עודכנו הפניות לפרקי AI
  - `course-outline.md`: תוקנו הפניות למדריך המדריכים ולמעבדת סדנת AI

- **📅 כרזה המציגה את מצב הסדנה**: עודכנה מ„בבנייה” למצב של סדנה פעילה, עם תאריך מפברואר 2026

- **🔗 ניווט בסדנה**: תוקנו קישורי ניווט שבורים ב-README.md של הסדנה, שהצביעו על התיקייה lab-1-azd-basics שאינה קיימת

#### שונה
- **הצגת הסדנה**: הוסרה אזהרת „בבנייה”; הסדנה הושלמה כעת ומוכנה לשימוש
- **עקביות בניווט**: הובטח שלכל מודולי הסדנה יש ניווט תקין בין המודולים
- **הפניות למסלול הלמידה**: הפניות בין פרקים עודכנו לשימוש בנתיבים הנכונים של microsoft-foundry

#### אומת
- ✅ לכל קובצי Markdown באנגלית יש קישורים פנימיים תקינים
- ✅ מודולי הסדנה 0–7 הושלמו וכוללים יעדי למידה
- ✅ הניווט בין הפרקים והמודולים פועל כראוי
- ✅ התוכן מתאים למפתחי AI המשתמשים ב-Microsoft AZD
- ✅ השפה והמבנה הידידותיים למתחילים נשמרו לאורך כל התוכן
- ✅ CONTRIBUTING.md מספק הנחיות ברורות לתורמים מהקהילה

#### מימוש טכני
- **אימות קישורים**: סקריפט PowerShell אוטומטי אימת את כל הקישורים הפנימיים לקובצי .md
- **סקירת תוכן**: סקירה ידנית של שלמות הסדנה ושל התאמתה למתחילים
- **מערכת ניווט**: יושמו דפוסי ניווט עקביים לפרקים ולמודולים

#### הערות
- **היקף**: השינויים הוחלו על התיעוד באנגלית בלבד
- **תרגומים**: תיקיות התרגום לא עודכנו בגרסה זו (התרגום האוטומטי יסונכרן מאוחר יותר)
- **משך הסדנה**: הסדנה המלאה מספקת כעת 3–4 שעות של למידה מעשית

---

### [v3.8.0] - 2025-11-19

#### תיעוד מתקדם: ניטור, אבטחה ודפוסי עבודה מרובי-סוכנים
**גרסה זו מוסיפה שיעורים מקיפים ברמת A על שילוב Application Insights, דפוסי אימות ותיאום בין סוכנים מרובים לפריסות ייצור.**

#### נוסף
- **📊 שיעור שילוב Application Insights**: ב- `docs/pre-deployment/application-insights.md`:
  - פריסה ממוקדת AZD עם הקצאה אוטומטית
  - תבניות Bicep מלאות עבור Application Insights ו-Log Analytics
  - יישומי Python פעילים עם טלמטריה מותאמת אישית (יותר מ-1,200 שורות)
  - AI/דפוסי ניטור של LLM (מעקב אחר אסימונים של מודלים ב-Microsoft Foundry/ומעקב אחר עלויות)
  - 6 תרשימי Mermaid (ארכיטקטורה, מעקב מבוזר וזרימת טלמטריה)
  - 3 תרגילים מעשיים (התראות, לוחות מחוונים וניטור AI)
  - דוגמאות לשאילתות Kusto ואסטרטגיות לאופטימיזציה של עלויות
  - הזרמת מדדים בזמן אמת וניפוי שגיאות בזמן אמת
  - זמן למידה של 40–50 דקות, עם דפוסים המוכנים לייצור

- **🔐 שיעור בנושא דפוסי אימות ואבטחה**: ב- `docs/getting-started/authsecurity.md`:
  - 3 דפוסי אימות (מחרוזות חיבור, Key Vault וזהות מנוהלת)
  - תבניות תשתית Bicep מלאות לפריסות מאובטחות
  - קוד יישום Node.js עם שילוב Azure SDK
  - 3 תרגילים מלאים (הפעלת זהות מנוהלת, זהות המוקצית למשתמש וסבב מפתחות של Key Vault)
  - שיטות עבודה מומלצות לאבטחה ותצורות RBAC
  - מדריך לפתרון בעיות וניתוח עלויות
  - דפוסי אימות ללא סיסמה, המוכנים לייצור

- **🤖 שיעור בנושא דפוסי תיאום בין סוכנים מרובים**: ב- `docs/pre-deployment/coordination-patterns.md`:
  - 5 דפוסי תיאום (רציף, מקבילי, היררכי, מונע-אירועים והסכמה)
  - מימוש מלא של שירות המתזמר (Python/Flask, יותר מ-1,500 שורות)
  - 3 מימושים של סוכנים ייעודיים (מחקר, כתיבה ועריכה)
  - שילוב Service Bus לתור הודעות
  - ניהול מצב ב-Cosmos DB למערכות מבוזרות
  - 6 תרשימי Mermaid המציגים את האינטראקציות בין הסוכנים
  - 3 תרגילים מתקדמים (טיפול בפסקי זמן, לוגיקת ניסיונות חוזרים ומפסק מעגל)
  - פירוט עלויות ($240-565/חודש) עם אסטרטגיות לאופטימיזציה
  - שילוב Application Insights לצורכי ניטור

#### שופר
- **פרק ההכנה לפריסה**: כולל כעת דפוסי ניטור ותיאום מקיפים
- **פרק תחילת העבודה**: שופר ונוספו בו דפוסי אימות מקצועיים
- **מוכנות לייצור**: כיסוי מלא, מאבטחה ועד נצפיות
- **מתווה הקורס**: עודכן כך שיפנה לשיעורים החדשים בפרקים 3 ו-6

#### שונה
- **התקדמות הלמידה**: שילוב טוב יותר של אבטחה וניטור לאורך הקורס
- **איכות התיעוד**: תקני A עקביים (95-97%) בשיעורים החדשים
- **דפוסי ייצור**: כיסוי מלא מקצה לקצה לפריסות ארגוניות

#### שופר
- **חוויית המפתח**: מסלול ברור מפיתוח ועד לניטור בסביבת ייצור
- **תקני אבטחה**: דפוסים מקצועיים לאימות ולניהול סודות
- **נצפיות**: שילוב מלא של Application Insights עם AZD
- **עומסי עבודה של AI**: ניטור ייעודי למודלים של Microsoft Foundry ולמערכות מרובות-סוכנים

#### אומת
- ✅ כל השיעורים כוללים קוד מלא ופעיל (ולא קטעי קוד חלקיים)
- ✅ תרשימי Mermaid ללמידה חזותית (19 בסך הכול בשלושה שיעורים)
- ✅ תרגילים מעשיים עם שלבי אימות (9 בסך הכול)
- ✅ תבניות Bicep המוכנות לייצור וניתנות לפריסה באמצעות `azd up`
- ✅ ניתוח עלויות ואסטרטגיות לאופטימיזציה
- ✅ מדריכים לפתרון בעיות ושיטות עבודה מומלצות
- ✅ נקודות לבדיקת ידע עם פקודות אימות

#### תוצאות דירוג התיעוד
- **docs/pre-deployment/application-insights.md**: - מדריך ניטור מקיף
- **docs/getting-started/authsecurity.md**: - דפוסי אבטחה מקצועיים
- **docs/pre-deployment/coordination-patterns.md**: - ארכיטקטורות מתקדמות מרובות-סוכנים
- **תוכן חדש כולל**: - תקני איכות גבוהים ועקביים

#### מימוש טכני
- **Application Insights**: ניתוח יומני רישום + טלמטריה מותאמת אישית + מעקב מבוזר
- **אימות**: זהות מנוהלת + Key Vault + דפוסי RBAC
- **ריבוי סוכנים**: Service Bus + Cosmos DB + Container Apps + תזמור
- **ניטור**: מדדים בזמן אמת + שאילתות Kusto + התראות + לוחות מחוונים
- **ניהול עלויות**: אסטרטגיות דגימה, מדיניות שמירה, בקרת תקציב

### [v3.7.0] - 2025-11-19

#### שיפורים באיכות התיעוד ודוגמה חדשה למודלים של Microsoft Foundry
**גרסה זו משפרת את איכות התיעוד בכל המאגר ומוסיפה דוגמת פריסה מלאה של Microsoft Foundry Models עם ממשק צ'אט של gpt-4.1.**

#### נוסף
- **🤖 דוגמת צ'אט של Microsoft Foundry Models**: פריסה מלאה של gpt-4.1 עם מימוש עובד ב- `examples/azure-openai-chat/`:
  - תשתית מלאה של Microsoft Foundry Models (פריסת מודל gpt-4.1)
  - ממשק צ'אט בשורת הפקודה של Python עם היסטוריית שיחות
  - שילוב Key Vault לאחסון מאובטח של מפתחות API
  - מעקב אחר שימוש באסימונים ואומדן עלויות
  - הגבלת קצב וטיפול בשגיאות
  - README מקיף עם מדריך פריסה שאורכו 35–45 דקות
  - 11 קבצים מוכנים לסביבת ייצור (תבניות Bicep, אפליקציית Python, תצורה)
- **📚 תרגילי תיעוד**: נוספו תרגילי התנסות מעשית למדריך התצורה:
  - תרגיל 1: תצורה למספר סביבות (15 דקות)
  - תרגיל 2: תרגול ניהול סודות (10 דקות)
  - קריטריוני הצלחה ברורים ושלבי אימות
- **✅ אימות פריסה**: נוסף למדריך הפריסה סעיף אימות:
  - נהלים לבדיקת תקינות
  - רשימת בדיקה של קריטריוני הצלחה
  - פלטים צפויים עבור כל פקודות הפריסה
  - מדריך מהיר לפתרון בעיות

#### שופר
- **דוגמאות/README.md**: עודכן לאיכות בדירוג A (93%):
  - נוסף azure-openai-chat לכל הסעיפים הרלוונטיים
  - מספר הדוגמאות המקומיות עודכן מ-3 ל-4
  - נוסף לטבלת דוגמאות יישומי AI
  - שולב במדריך ההתחלה המהירה למשתמשים ברמה בינונית
  - נוסף לסעיף תבניות Microsoft Foundry
  - עודכנו מטריצת ההשוואה וסעיפי איתור הטכנולוגיות
- **איכות התיעוד**: שופרה מ-B+ (87%) → A- (92%) בתיקיית docs:
  - נוספו פלטים צפויים לדוגמאות פקודות קריטיות
  - נוספו שלבי אימות לשינויי תצורה
  - הלמידה המעשית הועשרה בתרגילים שימושיים

#### שונה
- **התקדמות הלמידה**: שילוב טוב יותר של דוגמאות AI עבור לומדים ברמה בינונית
- **מבנה התיעוד**: תרגילים מעשיים יותר עם תוצאות ברורות
- **תהליך האימות**: נוספו קריטריוני הצלחה מפורשים לתהליכי העבודה המרכזיים

#### שופר
- **חוויית המפתחים**: פריסת Microsoft Foundry Models נמשכת כעת 35–45 דקות (לעומת 60–90 דקות בחלופות מורכבות)
- **שקיפות עלויות**: אומדני עלויות ברורים ($50-200/חודש) עבור דוגמת Microsoft Foundry Models
- **מסלול למידה**: למפתחי AI יש נקודת התחלה ברורה עם azure-openai-chat
- **תקני תיעוד**: פלטים צפויים ושלבי אימות עקביים

#### אומת
- ✅ דוגמת Microsoft Foundry Models פועלת במלואה עם `azd up`
- ✅ כל 11 קובצי המימוש תקינים מבחינה תחבירית
- ✅ הוראות ה-README תואמות לחוויית הפריסה בפועל
- ✅ קישורי התיעוד עודכנו ביותר מ-8 מקומות
- ✅ אינדקס הדוגמאות מציג במדויק 4 דוגמאות מקומיות
- ✅ אין קישורים חיצוניים כפולים בטבלאות
- ✅ כל ההפניות לניווט תקינות

#### מימוש טכני
- **ארכיטקטורת Microsoft Foundry Models**: תבנית gpt-4.1 + Key Vault + Container Apps
- **אבטחה**: מוכן לשימוש בזהות מנוהלת; הסודות מאוחסנים ב-Key Vault
- **ניטור**: שילוב עם Application Insights
- **ניהול עלויות**: מעקב אחר אסימונים ואופטימיזציה של השימוש
- **פריסה**: פקודה יחידה `azd up` להגדרה מלאה

### [v3.6.0] - 2025-11-19

#### עדכון משמעותי: דוגמאות לפריסת Container App
**גרסה זו מציגה דוגמאות מקיפות ומוכנות לסביבת ייצור לפריסת יישומי Container באמצעות Azure Developer CLI (AZD)עם תיעוד מלא ושילוב במסלול הלמידה.**

#### נוספו
- **🚀 דוגמאות ל-Container App**: דוגמאות מקומיות חדשות ב- `examples/container-app/`:
  - [המדריך הראשי](examples/container-app/README.md): סקירה מלאה של פריסות מבוססות קונטיינרים, התחלה מהירה, ייצור ודפוסים מתקדמים
  - [API פשוט של Flask](../../examples/container-app/simple-flask-api): REST API ידידותי למתחילים עם התאמה לאפס מופעים, בדיקות תקינות, ניטור ופתרון בעיות
  - [ארכיטקטורת מיקרו-שירותים](../../examples/container-app/microservices): פריסה של מספר שירותים המוכנה לסביבת ייצור (שער API, מוצר, הזמנה, משתמש, הודעה), העברת הודעות אסינכרונית, Service Bus, Cosmos DB, Azure SQL, מעקב מבוזר, פריסה כחולה-ירוקה/פריסת קנרית
- **שיטות מומלצות**: אבטחה, ניטור, אופטימיזציית עלויות ו-CI/הנחיות CD לעומסי עבודה מבוססי קונטיינרים
- **דוגמאות קוד**: מלאות `azure.yaml`, תבניות Bicep ומימושי שירותים במספר שפות (Python, Node.js, C#, Go)
- **בדיקות ופתרון בעיות**: תרחישי בדיקה מקצה לקצה, פקודות ניטור והנחיות לפתרון בעיות

#### שונה
- **README.md**: עודכן כדי להציג ולקשר לדוגמאות החדשות של אפליקציות Container תחת "דוגמאות מקומיות - יישומי Container"
- **דוגמאות/README.md**: עודכן כדי להבליט דוגמאות של אפליקציות Container, להוסיף רשומות למטריצת ההשוואה ולעדכן הפניות לטכנולוגיות/הפניות לארכיטקטורה
- **מתווה הקורס ומדריך הלימוד**: עודכן כדי להפנות לדוגמאות החדשות של אפליקציות Container ולדפוסי פריסה בפרקים הרלוונטיים

#### אומת
- ✅ ניתן לפרוס את כל הדוגמאות החדשות באמצעות `azd up` והן פועלות לפי השיטות המומלצות
- ✅ קישורים צולבים וניווט בתיעוד עודכנו
- ✅ הדוגמאות מכסות תרחישים ממתחילים ועד מתקדמים, לרבות מיקרו-שירותים בסביבת ייצור

#### הערות
- **היקף**: תיעוד ודוגמאות באנגלית בלבד
- **השלבים הבאים**: הרחבה באמצעות דפוסי Container מתקדמים נוספים ואוטומציית CI/CD במהדורות עתידיות

### [v3.5.0] - 2025-11-19

#### מיתוג מחדש של המוצר: Microsoft Foundry
**גרסה זו מחילה שינוי מקיף של שם המוצר מ-"Microsoft Foundry" ל-"Microsoft Foundry" בכל התיעוד באנגלית, בהתאם למיתוג הרשמי מחדש של Microsoft.**

#### שונה
- **🔄 עדכון שם המוצר**: מיתוג מחדש מלא מ-"Microsoft Foundry" ל-"Microsoft Foundry"
  - עודכנו כל ההפניות בתיעוד באנגלית שבתיקיית `docs/` תיקייה
  - שם התיקייה שונה ל: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - שם הקובץ שונה ל: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - בסך הכול עודכנו 23 הפניות לתוכן ב-7 קובצי תיעוד

- **📁 שינויים במבנה התיקיות**:
  - `docs/ai-foundry/` שונה ל- `docs/microsoft-foundry/`
  - כל ההפניות הצולבות עודכנו בהתאם למבנה התיקיות החדש
  - קישורי הניווט אומתו בכל התיעוד

- **📄 שינוי שמות קבצים**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - כל הקישורים הפנימיים עודכנו כך שיפנו לשם הקובץ החדש

#### קבצים שעודכנו
- **תיעוד פרקים** (7 קבצים):
  - `docs/microsoft-foundry/ai-model-deployment.md` - עודכנו 3 קישורי ניווט
  - `docs/microsoft-foundry/ai-workshop-lab.md` - עודכנו 4 הפניות לשם המוצר
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - כבר השתמשו בשם Microsoft Foundry (בעדכונים קודמים)
  - `docs/microsoft-foundry/production-ai-practices.md` - עודכנו 3 הפניות (סקירה כללית, משוב מהקהילה, תיעוד)
  - `docs/getting-started/azd-basics.md` - עודכנו 4 קישורים להפניות צולבות
  - `docs/getting-started/first-project.md` - עודכנו 2 קישורי ניווט בין פרקים
  - `docs/getting-started/installation.md` - עודכנו 2 קישורים לפרק הבא
  - `docs/troubleshooting/ai-troubleshooting.md` - עודכנו 3 הפניות (ניווט, קהילת Discord)
  - `docs/troubleshooting/common-issues.md` - עודכן קישור ניווט אחד
  - `docs/troubleshooting/debugging.md` - עודכן קישור ניווט אחד

- **קובצי מבנה הקורס** (2 קבצים):
  - `README.md` - עודכנו 17 הפניות (סקירת הקורס, כותרות פרקים, סעיף תבניות, תובנות מהקהילה)
  - `course-outline.md` - עודכנו 14 הפניות (סקירה כללית, יעדי למידה, משאבי פרקים)

#### אומת
- ✅ לא נותרו בתיעוד באנגלית הפניות לנתיבי תיקייה מסוג "ai-foundry"
- ✅ לא נותרו בתיעוד באנגלית הפניות לשם המוצר "Microsoft Foundry"
- ✅ כל קישורי הניווט פועלים במבנה התיקיות החדש
- ✅ שינוי שמות הקבצים והתיקיות הושלם בהצלחה
- ✅ אומתו ההפניות הצולבות בין הפרקים

#### הערות
- **היקף**: השינויים הוחלו רק על התיעוד באנגלית שבתיקיית `docs/` בלבד
- **תרגומים**: תיקיות התרגום (`translations/`) לא עודכנו בגרסה זו
- **סדנה**: חומרי הסדנה (`workshop/`) לא עודכנו בגרסה זו
- **דוגמאות**: ייתכן שקובצי הדוגמאות עדיין כוללים שמות ישנים (הנושא יטופל בעדכון עתידי)
- **קישורים חיצוניים**: כתובות URL חיצוניות והפניות למאגר GitHub נותרו ללא שינוי

#### מדריך הגירה לתורמים
אם יש לכם ענפים מקומיים או תיעוד שמפנים למבנה הישן:
1. עדכנו הפניות לתיקיות: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. עדכנו הפניות לקבצים: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. החליפו את שם המוצר: "Microsoft Foundry" → "Microsoft Foundry"
4. ודאו שכל הקישורים הפנימיים בתיעוד עדיין פועלים

---

### [v3.4.0] - 2025-10-24

#### שיפורים בתצוגה מקדימה של תשתיות ובאימותן
**גרסה זו מציגה תמיכה מקיפה בתכונת התצוגה המקדימה החדשה של Azure Developer CLI ומשפרת את חוויית המשתמש בסדנה.**

#### נוסף
- **🧪 תיעוד התכונה azd provision --preview**: כיסוי מקיף של יכולת התצוגה המקדימה החדשה לתשתיות
  - הפניה לפקודה ודוגמאות שימוש בדף העזר
  - שילוב מפורט במדריך הקצאת המשאבים, כולל מקרי שימוש ויתרונות
  - שילוב בדיקה מקדימה לאימות פריסה בטוח יותר
  - עדכונים במדריך לתחילת העבודה עם שיטות פריסה שמעדיפות בטיחות
- **🚧 כרזה המציגה את מצב הסדנה**: כרזה מקצועית ב-HTML המציינת את מצב הפיתוח של הסדנה
  - עיצוב מדורג עם סימני עבודות בנייה לתקשורת ברורה עם המשתמשים
  - חותמת זמן של העדכון האחרון לשם שקיפות
  - עיצוב רספונסיבי לנייד עבור כל סוגי המכשירים

#### שופר
- **בטיחות התשתית**: פונקציונליות התצוגה המקדימה שולבה לאורך כל תיעוד הפריסה
- **אימות לפני פריסה**: כעת סקריפטים אוטומטיים כוללים בדיקת תצוגה מקדימה של התשתית
- **תהליך העבודה של המפתחים**: רצפי הפקודות עודכנו כך שיכללו תצוגה מקדימה כשיטה מומלצת
- **חוויית הסדנה**: הוגדרו ציפיות ברורות למשתמשים בנוגע למצב הפיתוח של התוכן

#### שונה
- **שיטות מומלצות לפריסה**: תהליך עבודה שמתחיל בתצוגה מקדימה הוא כעת הגישה המומלצת
- **רצף התיעוד**: אימות התשתית הוקדם בתהליך הלמידה
- **הצגת הסדנה**: תקשורת מקצועית על מצב הפיתוח עם לוח זמנים ברור

#### שופר
- **גישה שמעמידה את הבטיחות בראש סדר העדיפויות**: כעת ניתן לאמת שינויי תשתית לפני הפריסה
- **שיתוף פעולה בצוות**: ניתן לשתף תוצאות של תצוגה מקדימה לצורך סקירה ואישור
- **מודעות לעלויות**: הבנה טובה יותר של עלויות המשאבים לפני הקצאתם
- **צמצום סיכונים**: צמצום כשלי פריסה באמצעות אימות מראש

#### מימוש טכני
- **שילוב במספר מסמכים**: תכונת התצוגה המקדימה מתועדת ב-4 קבצים מרכזיים
- **תבניות פקודות**: תחביר ודוגמאות עקביים לאורך התיעוד
- **שילוב שיטות מומלצות**: התצוגה המקדימה נכללה בתהליכי אימות ובסקריפטים
- **סממנים חזותיים**: סימוני תכונה חדשה ברורים שמקלים על איתורה

#### תשתית הסדנה
- **הצגת המצב**: כרזה מקצועית ב-HTML עם עיצוב מדורג
- **חוויית המשתמש**: הצגת מצב הפיתוח בבירור מונעת בלבול
- **הצגה מקצועית**: שומרת על אמינות המאגר ובו בזמן מתאמת ציפיות
- **שקיפות בנוגע ללוח הזמנים**: חותמת זמן של העדכון האחרון: אוקטובר 2025, לצורכי אחריותיות

### [v3.3.0] - 2025-09-24

#### חומרי סדנה משופרים וחוויית למידה אינטראקטיבית
**גרסה זו מציגה חומרי סדנה מקיפים הכוללים מדריכים אינטראקטיביים מבוססי דפדפן ומסלולי למידה מובנים.**

#### נוסף
- **🎥 מדריך סדנה אינטראקטיבי**: חוויית סדנה מבוססת דפדפן עם יכולת תצוגה מקדימה של MkDocs
- **📝 הוראות סדנה מובנות**: מסלול למידה מודרך בן 7 שלבים, מגילוי ועד התאמה אישית
  - 0-Introduction: סקירה כללית של הסדנה והגדרה ראשונית
  - 1-Select-AI-Template: איתור תבניות ובחירתן
  - 2-Validate-AI-Template: נהלי פריסה ואימות
  - 3-Deconstruct-AI-Template: הבנת ארכיטקטורת התבנית
  - 4-Configure-AI-Template: הגדרה ותצורה
  - 5-Customize-AI-Template: התאמות מתקדמות ואיטרציות
  - 6-Teardown-Infrastructure: ניקוי וניהול משאבים
  - 7-Wrap-up: סיכום והשלבים הבאים
- **🛠️ כלי הסדנה**: תצורת MkDocs עם ערכת העיצוב Material לחוויית למידה משופרת
- **🎯 מסלול למידה מעשי**: מתודולוגיה בת 3 שלבים (גילוי → פריסה → התאמה אישית)
- **📱 שילוב עם GitHub Codespaces**: הגדרה חלקה של סביבת הפיתוח

#### שופר
- **מעבדת סדנת AI**: הורחבה לחוויית למידה מובנית ומקיפה שאורכה 2–3 שעות
- **תיעוד הסדנה**: הצגה מקצועית עם ניווט ועזרים חזותיים
- **התקדמות הלמידה**: הנחיות ברורות, שלב אחר שלב, מבחירת תבנית ועד לפריסה בסביבת ייצור
- **חוויית המפתחים**: כלים משולבים לייעול תהליכי הפיתוח

#### שופר
- **נגישות**: ממשק מבוסס דפדפן עם חיפוש, פונקציית העתקה והחלפת ערכת עיצוב
- **למידה בקצב אישי**: מבנה סדנה גמיש שמתאים לקצבי למידה שונים
- **יישום מעשי**: תרחישים מהעולם האמיתי לפריסת תבניות AI
- **שילוב עם הקהילה**: שילוב עם Discord לקבלת תמיכה ושיתוף פעולה בסדנה

#### תכונות הסדנה
- **חיפוש מובנה**: איתור מהיר של מילות מפתח ושיעורים
- **העתקת בלוקי קוד**: אפשרות העתקה בריחוף עבור כל דוגמאות הקוד
- **החלפת ערכת נושא**: כהה/תמיכה במצב בהיר להעדפות שונות
- **נכסים חזותיים**: צילומי מסך ותרשימים להבנה טובה יותר
- **שילוב עזרה**: גישה ישירה ל-Discord לקבלת תמיכה מהקהילה

### [v3.2.0] - 2025-09-17

#### ארגון מחדש של הניווט ומערכת למידה המבוססת על פרקים
**גרסה זו מציגה מבנה למידה מקיף המבוסס על פרקים, עם ניווט משופר בכל המאגר.**

#### נוסף
- **📚 מערכת למידה המבוססת על פרקים**: הקורס כולו אורגן מחדש ל-8 פרקי למידה מדורגים
  - פרק 1: יסודות והתחלה מהירה (⭐ - 30–45 דקות)
  - פרק 2: פיתוח בגישת AI תחילה (⭐⭐ - שעה עד שעתיים)
  - פרק 3: תצורה ואימות (⭐⭐ - 45–60 דקות)
  - פרק 4: תשתית כקוד ופריסה (⭐⭐⭐ - שעה עד שעה וחצי)
  - פרק 5: פתרונות AI מרובי סוכנים (⭐⭐⭐⭐ - שעתיים עד שלוש)
  - פרק 6: אימות ותכנון לפני פריסה (⭐⭐ - שעה אחת)
  - פרק 7: פתרון בעיות וניפוי שגיאות (⭐⭐ - שעה עד שעה וחצי)
  - פרק 8: דפוסי ייצור וארגונים (⭐⭐⭐⭐ - שעתיים עד שלוש)
- **📚 מערכת ניווט מקיפה**: כותרות עליונות ותחתונות עקביות לניווט בכל התיעוד
- **🎯 מעקב אחר התקדמות**: רשימת בדיקה להשלמת הקורס ומערכת לאימות הלמידה
- **🗺️ הכוונה במסלול הלמידה**: נקודות התחלה ברורות לרמות ניסיון ולמטרות שונות
- **🔗 ניווט באמצעות הפניות צולבות**: פרקים קשורים ודרישות קדם המקושרים בבירור

#### שופר
- **מבנה README**: הפך לפלטפורמת למידה מובנית, המאורגנת לפי פרקים
- **ניווט בתיעוד**: כל עמוד כולל כעת הקשר לפרק והנחיות להתקדמות
- **ארגון תבניות**: דוגמאות ותבניות שויכו לפרקי הלמידה המתאימים
- **שילוב משאבים**: דפי עזר, שאלות נפוצות ומדריכי לימוד חוברו לפרקים הרלוונטיים
- **שילוב סדנאות**: מעבדות מעשיות שויכו למטרות הלמידה של כמה פרקים

#### שונה
- **התקדמות בלמידה**: מעבר מתיעוד ליניארי ללמידה גמישה המבוססת על פרקים
- **מיקום התצורה**: מדריך התצורה הועבר לפרק 3 כדי לשפר את רצף הלמידה
- **שילוב תוכן AI**: שילוב טוב יותר של תוכן ייעודי ל-AI לאורך מסלול הלמידה
- **תוכן ייצור**: דפוסים מתקדמים רוכזו בפרק 8 עבור לומדים ארגוניים

#### שופר
- **חוויית המשתמש**: פירורי ניווט ברורים ומחווני התקדמות בין פרקים
- **נגישות**: דפוסי ניווט עקביים המקלים על המעבר בין חלקי הקורס
- **הצגה מקצועית**: מבנה קורס בסגנון אוניברסיטאי, המתאים להכשרה אקדמית וארגונית
- **יעילות הלמידה**: צמצום הזמן הנדרש למציאת תוכן רלוונטי באמצעות ארגון משופר

#### מימוש טכני
- **כותרות ניווט**: ניווט אחיד בין פרקים ביותר מ-40 קובצי תיעוד
- **ניווט בכותרת התחתונה**: הנחיות התקדמות עקביות ומחווני השלמת פרקים
- **קישורים צולבים**: מערכת מקיפה של קישורים פנימיים המחברת בין מושגים קשורים
- **מיפוי פרקים**: תבניות ודוגמאות המשויכות בבירור למטרות הלמידה

#### שיפור מדריך הלימוד
- **📚 מטרות למידה מקיפות**: מדריך הלימוד אורגן מחדש כך שיתאים למערכת של 8 פרקים
- **🎯 הערכה מבוססת פרקים**: כל פרק כולל מטרות למידה מוגדרות ותרגילים מעשיים
- **📋 מעקב אחר התקדמות**: לוח למידה שבועי עם תוצאות מדידות ורשימות בדיקה להשלמה
- **❓ שאלות הערכה**: שאלות לאימות הידע בכל פרק, עם תוצאות מקצועיות
- **🛠️ תרגילים מעשיים**: פעילויות מעשיות עם תרחישי פריסה אמיתיים ופתרון בעיות
- **📊 התקדמות במיומנויות**: התקדמות ברורה ממושגי יסוד לדפוסים ארגוניים, בדגש על פיתוח קריירה
- **🎓 מסגרת הסמכה**: תוצאות להתפתחות מקצועית ומערכת להכרה קהילתית
- **⏱️ ניהול לוחות זמנים**: תוכנית למידה מובנית בת 10 שבועות עם אימות אבני דרך

### [v3.1.0] - 2025-09-17

#### פתרונות AI משופרים מרובי סוכנים
**גרסה זו משפרת את פתרון הקמעונאות מרובה הסוכנים באמצעות שמות ברורים יותר לסוכנים ותיעוד משופר.**

#### שונה
- **מינוח של מערכת מרובת סוכנים**: הכינוי "Cora agent" הוחלף ב-"Customer agent" בכל פתרון הקמעונאות מרובה הסוכנים, כדי להבהיר את הדברים
- **ארכיטקטורת הסוכנים**: כל התיעוד, תבניות ARM ודוגמאות הקוד עודכנו לשימוש עקבי בשם "Customer agent"
- **דוגמאות תצורה**: דפוסי תצורת הסוכנים עברו מודרניזציה בהתאם למוסכמות השמות המעודכנות
- **עקביות התיעוד**: הובטח שכל ההפניות ישתמשו בשמות מקצועיים ותיאוריים לסוכנים

#### שופר
- **חבילת תבניות ARM**: הופנו אל Customer agent בתבנית retail-multiagent-arm-template
- **תרשימי ארכיטקטורה**: תרשימי Mermaid עודכנו עם שמות הסוכנים החדשים
- **דוגמאות קוד**: מחלקות Python ודוגמאות המימוש משתמשות כעת בשם CustomerAgent
- **משתני סביבה**: כל סקריפטי הפריסה עודכנו לשימוש במוסכמות CUSTOMER_AGENT_NAME המתאימות

#### שופר
- **חוויית המפתחים**: תפקידים ואחריות ברורים יותר של הסוכנים בתיעוד
- **מוכנות לייצור**: התאמה טובה יותר למוסכמות שמות ארגוניות
- **חומרי למידה**: שמות אינטואיטיביים יותר לסוכנים למטרות לימוד
- **שימושיות התבניות**: הבנה פשוטה יותר של תפקידי הסוכנים ודפוסי הפריסה

#### פרטים טכניים
- תרשימי ארכיטקטורה של Mermaid עודכנו עם הפניות ל-CustomerAgent
- שמות המחלקות CoraAgent הוחלפו ב-CustomerAgent בדוגמאות Python
- תצורות JSON של תבניות ARM שונו לשימוש בסוג הסוכן "customer"
- משתני הסביבה עודכנו מ-CORA_AGENT_* ל-CUSTOMER_AGENT_* הדפוסים
- פקודות הפריסה ותצורות המכולות עודכנו

### [v3.0.0] - 2025-09-12

#### שינויים מרכזיים - התמקדות במפתחי AI ושילוב Microsoft Foundry
**גרסה זו הופכת את המאגר למשאב למידה מקיף המתמקד ב-AI ומשולב עם Microsoft Foundry.**

#### נוסף
- **🤖 מסלול למידה בגישת AI תחילה**: ארגון מחדש מלא, תוך מתן עדיפות למפתחי AI ולמהנדסי AI
- **מדריך לשילוב Microsoft Foundry**: תיעוד מקיף לחיבור AZD לשירותי Microsoft Foundry
- **דפוסי פריסת מודלים של AI**: מדריך מפורט הכולל בחירת מודלים, תצורה ואסטרטגיות לפריסה בסביבת ייצור
- **מעבדת סדנת AI**: סדנה מעשית בת 2–3 שעות להמרת יישומי AI לפתרונות שניתן לפרוס באמצעות AZD
- **שיטות עבודה מומלצות ל-AI בסביבת ייצור**: דפוסים מוכנים לשימוש ארגוני להרחבה, לניטור ולאבטחת עומסי עבודה של AI
- **מדריך ייעודי לפתרון בעיות AI**: מדריך מקיף לפתרון בעיות ב-Microsoft Foundry Models, ב-Cognitive Services ובפריסות AI
- **גלריית תבניות AI**: אוסף נבחר של תבניות Microsoft Foundry עם דירוגי מורכבות
- **חומרי הסדנה**: מבנה סדנה מלא עם מעבדות מעשיות וחומרי עזר

#### שופר
- **מבנה README**: התמקד במפתחי AI, עם נתוני עניין של 45% בקהילה מ-Discord של Microsoft Foundry
- **מסלולי למידה**: מסלול ייעודי למפתחי AI לצד המסלולים המסורתיים לסטודנטים ולמהנדסי DevOps
- **המלצות על תבניות**: תבניות AI נבחרות, ובהן azure-search-openai-demo, contoso-chat ו-openai-chat-app-quickstart
- **שילוב קהילתי**: תמיכה משופרת בקהילת Discord, עם ערוצים ודיונים ייעודיים ל-AI

#### דגש על אבטחה וייצור
- **דפוסי זהות מנוהלת**: תצורות אימות ואבטחה ייעודיות ל-AI
- **מיטוב עלויות**: מעקב אחר שימוש באסימונים ובקרות תקציב לעומסי עבודה של AI
- **פריסה במספר אזורים**: אסטרטגיות לפריסה גלובלית של יישומי AI
- **ניטור ביצועים**: מדדים ייעודיים ל-AI ושילוב עם Application Insights

#### איכות התיעוד
- **מבנה קורס ליניארי**: התקדמות הגיונית ממתחילים לדפוסי פריסת AI מתקדמים
- **כתובות URL מאומתות**: כל הקישורים למאגרים חיצוניים אומתו ונמצאו נגישים
- **אסמכתה מלאה**: כל הקישורים הפנימיים בתיעוד אומתו ונמצאו תקינים
- **מוכן לייצור**: דפוסי פריסה ארגוניים עם דוגמאות מהעולם האמיתי

### [v2.0.0] - 2025-09-09

#### שינויים מרכזיים - ארגון מחדש של המאגר ושיפור מקצועי
**גרסה זו מציגה שדרוג משמעותי של מבנה המאגר ושל הצגת התוכן.**

#### נוסף
- **מסגרת למידה מובנית**: כל עמודי התיעוד כוללים כעת סעיפים של מבוא, מטרות למידה ותוצאות למידה
- **מערכת ניווט**: נוספו קישורים לשיעור הקודם/ולשיעור הבא בכל התיעוד, כדי לאפשר התקדמות מודרכת בלמידה
- **מדריך לימוד**: קובץ study-guide.md מקיף עם מטרות למידה, תרגילים מעשיים וחומרי הערכה
- **הצגה מקצועית**: כל סמלי האימוג'י הוסרו לשיפור הנגישות והמראה המקצועי
- **מבנה תוכן משופר**: ארגון וזרימה משופרים של חומרי הלמידה

#### שונה
- **פורמט התיעוד**: כל התיעוד הותאם למבנה אחיד המתמקד בלמידה
- **זרימת הניווט**: הוטמעה התקדמות הגיונית בכל חומרי הלמידה
- **הצגת התוכן**: אלמנטים קישוטיים הוסרו לטובת עיצוב ברור ומקצועי
- **מבנה הקישורים**: כל הקישורים הפנימיים עודכנו לתמיכה במערכת הניווט החדשה

#### שופר
- **נגישות**: התלות באימוג'י הוסרה כדי לשפר את התאימות לקוראי מסך
- **מראה מקצועי**: הצגה נקייה בסגנון אקדמי, המתאימה ללמידה ארגונית
- **חוויית הלמידה**: גישה מובנית הכוללת מטרות ותוצאות ברורות לכל שיעור
- **ארגון התוכן**: זרימה הגיונית וקישור טובים יותר בין נושאים קשורים

### [v1.0.0] - 2025-09-09

#### הפצה ראשונית - מאגר למידה מקיף של AZD

#### נוסף
- **מבנה תיעוד מרכזי**
  - סדרה מלאה של מדריכים לתחילת העבודה
  - תיעוד מקיף של פריסה והקצאת משאבים
  - משאבים מפורטים לפתרון בעיות ומדריכים לניפוי שגיאות
  - כלים ונהלים לאימות לפני פריסה

- **מודול תחילת העבודה**
  - יסודות AZD: מושגי יסוד ומינוח
  - מדריך התקנה: הוראות התקנה ייעודיות לכל פלטפורמה
  - מדריך תצורה: הגדרת סביבה ואימות
  - מדריך לפרויקט הראשון: למידה מעשית שלב אחר שלב

- **מודול פריסה והקצאת משאבים**
  - מדריך פריסה: תיעוד מלא של תהליך העבודה
  - מדריך הקצאת משאבים: תשתית כקוד באמצעות Bicep
  - שיטות עבודה מומלצות לפריסות בסביבת ייצור
  - דפוסי ארכיטקטורה מרובת שירותים

- **מודול אימות לפני פריסה**
  - תכנון קיבולת: אימות זמינות של משאבי Azure
  - בחירת SKU: הנחיות מקיפות לבחירת רמות שירות
  - בדיקות מקדימות: סקריפטים אוטומטיים לאימות (PowerShell ו-Bash)
  - כלים לאומדן עלויות ולתכנון תקציב

- **מודול פתרון בעיות**
  - בעיות נפוצות: בעיות ופתרונות שנתקלים בהם לעיתים קרובות
  - מדריך ניפוי שגיאות: שיטות שיטתיות לפתרון בעיות
  - טכניקות וכלים מתקדמים לאבחון
  - ניטור ביצועים ומיטובם

- **משאבים ומקורות מידע**
  - דף עזר לפקודות: עיון מהיר בפקודות חיוניות
  - מילון מונחים: הגדרות מקיפות למונחים ולקיצורים
  - שאלות נפוצות: תשובות מפורטות לשאלות נפוצות
  - קישורים למשאבים חיצוניים וחיבורים לקהילה

- **דוגמאות ותבניות**
  - דוגמה ליישום אינטרנט פשוט
  - תבנית לפריסת אתר סטטי
  - תצורת יישום מכולה
  - דפוסים לשילוב מסדי נתונים
  - דוגמאות לארכיטקטורת מיקרו-שירותים
  - מימושים של פונקציות ללא שרת

#### תכונות
- **תמיכה במספר פלטפורמות**: מדריכי התקנה ותצורה ל-Windows, ל-macOS ול-Linux
- **רמות מיומנות שונות**: תוכן המיועד לכולם, מסטודנטים ועד מפתחי תוכנה מקצועיים
- **דגש על יישום מעשי**: דוגמאות מעשיות ותרחישים מהעולם האמיתי
- **כיסוי מקיף**: ממושגי יסוד ועד דפוסים ארגוניים מתקדמים
- **גישה המעמידה את האבטחה בראש סדר העדיפויות**: שיטות עבודה מומלצות בתחום האבטחה משולבות לאורך כל הדרך
- **מיטוב עלויות**: הנחיות לפריסות חסכוניות ולניהול משאבים

#### איכות התיעוד
- **דוגמאות קוד מפורטות**: דוגמאות קוד מעשיות שנבדקו
- **הוראות שלב אחר שלב**: הנחיות ברורות שאפשר לפעול לפיהן
- **טיפול מקיף בשגיאות**: פתרון בעיות נפוצות
- **שילוב שיטות עבודה מומלצות**: תקנים והמלצות של התעשייה
- **תאימות לגרסאות**: מעודכן לשירותי Azure ולתכונות azd העדכניים ביותר

## שיפורים עתידיים מתוכננים

### גרסה 3.1.0 (מתוכנן)
#### הרחבת פלטפורמת AI
- **תמיכה במספר מודלים**: דפוסי שילוב עבור Hugging Face, Azure Machine Learning ומודלים מותאמים אישית
- **מסגרות עבודה לסוכני AI**: תבניות לפריסות LangChain, Semantic Kernel ו-AutoGen
- **דפוסי RAG מתקדמים**: אפשרויות למסדי נתונים וקטוריים מעבר ל-Azure AI Search (Pinecone, Weaviate וכו׳)
- **יכולת תצפית ב-AI**: ניטור משופר של ביצועי מודלים, שימוש באסימונים ואיכות התשובות

#### חוויית המפתחים
- **הרחבה ל-VS Code**: חוויית פיתוח משולבת של AZD ו-Microsoft Foundry
- **שילוב GitHub Copilot**: יצירת תבניות AZD בסיוע AI
- **מדריכים אינטראקטיביים**: תרגילי קידוד מעשיים עם אימות אוטומטי לתרחישי AI
- **תוכן וידאו**: מדריכי וידאו משלימים ללומדים חזותיים, המתמקדים בפריסות AI

### גרסה 4.0.0 (מתוכנן)
#### דפוסי AI ארגוניים
- **מסגרת ממשל**: ממשל מודלים של AI, תאימות ורישומי ביקורת
- **AI מרובה דיירים**: דפוסים לאספקת שירותי AI מבודדים למספר לקוחות
- **פריסת Edge AI**: שילוב עם Azure IoT Edge ומופעי מכולות
- **AI בענן היברידי**: דפוסי פריסה מרובת עננים והיברידיים לעומסי עבודה של AI

#### תכונות מתקדמות
- **אוטומציה של צינורות AI**: שילוב MLOps עם צינורות Azure Machine Learning
- **אבטחה מתקדמת**: דפוסי אפס אמון, נקודות קצה פרטיות והגנה מתקדמת מפני איומים
- **מיטוב ביצועים**: אסטרטגיות מתקדמות לכוונון ולהרחבה של יישומי AI בעלי תפוקה גבוהה
- **הפצה גלובלית**: דפוסים להעברת תוכן ולשמירת מטמון בקצה עבור יישומי AI

### גרסה 3.0.0 (מתוכנן) - הוחלף בגרסה הנוכחית
#### תוספות מוצעות - יושמו כעת ב-v3.0.0
- ✅ **תוכן המתמקד ב-AI**: שילוב מקיף עם Microsoft Foundry (הושלם)
- ✅ **מדריכים אינטראקטיביים**: מעבדת סדנת AI מעשית (הושלם)
- ✅ **מודול אבטחה מתקדם**: דפוסי אבטחה ייעודיים ל-AI (הושלם)
- ✅ **מיטוב ביצועים**: אסטרטגיות לכוונון עומסי עבודה של AI (הושלם)

### גרסה 2.1.0 (מתוכנן) - יושם חלקית בגרסה 3.0.0
#### שיפורים קטנים — חלקם הושלמו במהדורה הנוכחית
- ✅ **דוגמאות נוספות**: תרחישי פריסה המתמקדים ב-AI (הושלם)
- ✅ **שאלות נפוצות מורחבות**: שאלות ופתרון בעיות ספציפיים ל-AI (הושלם)
- **שילוב כלים**: מדריכים משופרים לשילוב עם IDE ועורכים
- ✅ **הרחבת הניטור**: דפוסי ניטור והתראות ספציפיים ל-AI (הושלם)

#### עדיין מתוכנן למהדורה עתידית
- **תיעוד מותאם לנייד**: עיצוב רספונסיבי ללמידה בנייד
- **גישה לא מקוונת**: חבילות תיעוד להורדה
- **שילוב IDE משופר**: הרחבת VS Code לתהליכי עבודה של AZD ו-AI
- **לוח מחוונים לקהילה**: מדדי קהילה בזמן אמת ומעקב אחר תרומות

## תרומה ליומן השינויים

### דיווח על שינויים
בעת תרומה למאגר הזה, יש לוודא שרשומות יומן השינויים כוללות:

1. **מספר גרסה**: לפי ניהול גרסאות סמנטי (major.minor.patch)
2. **תאריך**: תאריך ההפצה או העדכון בפורמט YYYY-MM-DD
3. **קטגוריה**: נוסף, שונה, הוצא משימוש, הוסר, תוקן, אבטחה
4. **תיאור ברור**: תיאור תמציתי של השינוי
5. **הערכת השפעה**: כיצד השינויים משפיעים על משתמשים קיימים

### קטגוריות שינויים

#### נוסף
- תכונות חדשות, חלקי תיעוד או יכולות חדשות
- דוגמאות, תבניות או משאבי למידה חדשים
- כלים, סקריפטים או כלי עזר נוספים

#### שונה
- שינויים בפונקציונליות או בתיעוד הקיימים
- עדכונים לשיפור הבהירות או הדיוק
- ארגון מחדש של התוכן או המבנה

#### הוצא משימוש
- תכונות או גישות שהשימוש בהן מופסק בהדרגה
- חלקי תיעוד המתוכננים להסרה
- שיטות שעבורן קיימות חלופות טובות יותר

#### הוסר
- תכונות, תיעוד או דוגמאות שאינם רלוונטיים עוד
- מידע מיושן או גישות שהוצאו משימוש
- תוכן כפול או תוכן שאוחד

#### תוקן
- תיקונים לשגיאות בתיעוד או בקוד
- פתרון של בעיות או תקלות שדווחו
- שיפורים בדיוק או בפונקציונליות

#### אבטחה
- שיפורים או תיקונים הקשורים לאבטחה
- עדכונים לשיטות עבודה מומלצות בתחום האבטחה
- תיקון פרצות אבטחה

### הנחיות לניהול גרסאות סמנטי

#### גרסה ראשית (X.0.0)
- שינויים שאינם תואמים לאחור ומחייבים פעולה מצד המשתמש
- ארגון מחדש משמעותי של התוכן או המבנה
- שינויים המשנים את הגישה או המתודולוגיה הבסיסית

#### גרסה משנית (X.Y.0)
- תכונות חדשות או תוספות תוכן
- שיפורים השומרים על תאימות לאחור
- דוגמאות, כלים או משאבים נוספים

#### גרסת תיקון (X.Y.Z)
- תיקוני באגים ותיקונים אחרים
- שיפורים קטנים בתוכן הקיים
- הבהרות ושיפורים קטנים

## משוב והצעות מהקהילה

אנו מעודדים באופן פעיל משוב מהקהילה כדי לשפר את משאב הלמידה הזה:

### איך לשלוח משוב
- **בעיות ב-GitHub**: דיווח על בעיות או הצעת שיפורים (נשמח לקבל דיווחים על בעיות ספציפיות ל-AI)
- **דיונים ב-Discord**: שתפו רעיונות והשתתפו בשיח עם קהילת Microsoft Foundry
- **בקשות משיכה**: תרמו שיפורים ישירות לתוכן, במיוחד לתבניות ולמדריכים של AI
- **Discord של Microsoft Foundry**: השתתפו בערוץ #Azure לדיונים על AZD ו-AI
- **פורומים קהילתיים**: השתתפו בדיונים רחבים יותר של מפתחי Azure

### קטגוריות משוב
- **דיוק התוכן בנושא AI**: תיקונים למידע על שילוב שירותי AI ופריסתם
- **חוויית הלמידה**: הצעות לשיפור מסלול הלמידה למפתחי AI
- **תוכן חסר בנושא AI**: בקשות לתבניות, דפוסים או דוגמאות נוספות של AI
- **נגישות**: שיפורים שיתנו מענה לצורכי למידה מגוונים
- **שילוב כלי AI**: הצעות לשילוב טוב יותר בתהליכי פיתוח AI
- **דפוסי AI לסביבת ייצור**: בקשות לדפוסי פריסה של AI בארגונים

### מחויבות למענה
- **מענה לבעיות**: בתוך 48 שעות לגבי בעיות שדווחו
- **בקשות לתכונות**: הערכה בתוך שבוע
- **תרומות מהקהילה**: בדיקה בתוך שבוע
- **בעיות אבטחה**: עדיפות מיידית עם מענה מזורז

## לוח זמנים לתחזוקה

### עדכונים שוטפים
- **סקירות חודשיות**: דיוק התוכן ואימות קישורים
- **עדכונים רבעוניים**: תוספות תוכן ושיפורים משמעותיים
- **סקירות חצי-שנתיות**: ארגון מחדש ושיפור מקיפים
- **מהדורות שנתיות**: עדכוני גרסה ראשית עם שיפורים משמעותיים

### ניטור ובקרת איכות
- **בדיקות אוטומטיות**: אימות שוטף של דוגמאות קוד וקישורים
- **שילוב משוב מהקהילה**: שילוב שוטף של הצעות משתמשים
- **עדכוני טכנולוגיה**: התאמה לשירותי Azure ולמהדורות azd העדכניים ביותר
- **בדיקות נגישות**: בדיקה שוטפת של עקרונות עיצוב מכליל

## מדיניות תמיכה בגרסאות

### תמיכה בגרסה הנוכחית
- **הגרסה הראשית האחרונה**: תמיכה מלאה עם עדכונים שוטפים
- **הגרסה הראשית הקודמת**: עדכוני אבטחה ותיקונים קריטיים למשך 12 חודשים
- **גרסאות מדור קודם**: תמיכה קהילתית בלבד, ללא עדכונים רשמיים

### הנחיות להעברה
עם פרסום גרסאות ראשיות, אנו מספקים:
- **מדריכי העברה**: הוראות מעבר שלב אחר שלב
- **הערות תאימות**: פרטים על שינויים שאינם תואמים לאחור
- **תמיכה בכלים**: סקריפטים או כלי עזר לסיוע בהעברה
- **תמיכה קהילתית**: פורומים ייעודיים לשאלות בנושא העברה

---

**ניווט**
- **השיעור הקודם**: [מדריך לימוד](resources/study-guide.md)
- **השיעור הבא**: חזרה אל [README ראשי](README.md)

**הישארו מעודכנים**: עקבו אחר המאגר הזה כדי לקבל התראות על מהדורות חדשות ועל עדכונים חשובים לחומרי הלמידה.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->