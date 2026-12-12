# Dev Containers ו-GitHub Codespaces עבור azd

**ניווט בפרקים:**
- **📚 דף הבית של הקורס**: [AZD למתחילים](../../README.md)
- **📖 הפרק הנוכחי**: פרק 1 - יסודות והתחלה מהירה
- **⬅️ הקודם**: [הביאו אפליקציה משלכם](bring-your-own-app.md)
- **🚀 הפרק הבא**: [פרק 2: פיתוח בגישת AI-first](../chapter-02-ai-development/README.md)

> יעד סקירת הפקודות והתצורה: `azd 1.37.2` (נובמבר 2026). בניית תמונות קונטיינר ופריסות ל-Azure לא בוצעו במסגרת הסקירה הזו.

## מבוא

התקנת azd, סביבת הריצה המתאימה לשפה, Docker ו-Azure CLI בכל מחשב היא מטלה מייגעת — וזו הסיבה מספר אחת לכך שמדריך ש״עובד אצלי במחשב״ נכשל אצל אחרים. סביבת **פיתוח במכולה** פותרת זאת באמצעות תיאור של כל שרשרת הכלים בקובץ אחד. כל מי שפותח את הפרויקט ב-VS Code או ב-GitHub Codespaces מקבל בדיוק את אותה סביבה, כאשר azd כבר מותקן. בשיעור הזה נראה כיצד להוסיף אחת.

## יעדי למידה

בסוף השיעור תוכלו:
- להבין מהי סביבת פיתוח במכולה ולמה היא מועילה לעבודה עם azd
- להוסיף קובץ `.devcontainer/devcontainer.json` מינימלי לפרויקט
- לכלול את azd, את Azure CLI ואת Docker באמצעות תכונות Dev Container *תכונות*
- לפתוח את הפרויקט ב-GitHub Codespaces או ב-VS Code

## תוצרי למידה

לאחר השלמת השיעור תוכלו:
- ליצור קובץ `devcontainer.json` עבור פרויקט azd
- להוסיף את azd ואת כלי Azure ללא התקנות ידניות
- להריץ `azd up` מתוך מכולה או Codespace

---

## מהי סביבת פיתוח במכולה?

סביבת פיתוח במכולה היא סביבת פיתוח המבוססת על Docker ומוגדרת באמצעות קובץ `.devcontainer/devcontainer.json` במאגר שלכם. כשפותחים את הפרויקט:

- **VS Code** (עם התוסף Dev Containers) בונה את המכולה ומתחבר אליה.
- **GitHub Codespaces** בונה את אותה מכולה בענן ומספק עורך מבוסס דפדפן.

כך או כך, כל התורמים מקבלים כלים זהים — בלי לפתור תקלות בסגנון ״התקנתם את azd?״.

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## שלב 1: יצירת קובץ devcontainer

צרו את `.devcontainer/devcontainer.json` בתיקיית הבסיס של הפרויקט:

```json
{
  "name": "azd-project",
  "image": "mcr.microsoft.com/devcontainers/base:bookworm",
  "features": {
    "ghcr.io/devcontainers/features/azure-cli:1": {},
    "ghcr.io/azure/azure-dev/azd:0": { "version": "1.40.2" },
    "ghcr.io/devcontainers/features/docker-in-docker:2": {},
    "ghcr.io/devcontainers/features/node:1": {}
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-azuretools.azure-dev",
        "ms-azuretools.vscode-bicep"
      ]
    }
  },
  "forwardPorts": [3000],
  "postCreateCommand": "azd version"
}
```

תפקידו של כל חלק:

| מפתח | מטרה |
|-----|---------|
| `image` | מערכת ההפעלה הבסיסית של המכולה |
| `features` | מתקינים מוכנים מראש — במקרה הזה: Azure CLI, **azd**, Docker ו-Node.js |
| `customizations.vscode.extensions` | מתקין אוטומטית את התוספים azd ו-Bicep עבור VS Code |
| `forwardPorts` | חושף את היציאה של האפליקציה לדפדפן |
| `postCreateCommand` | מופעל פעם אחת לאחר בניית המכולה (במקרה הזה, בדיקת תקינות) |

> גרסת התכונה (`azd:0`) וגרסאת ה-CLI המותקנת שונות זו מזו. הגדירו את האפשרות `version` של התכונה לערך `"1.40.2"` כדי לנעול את גרסת ה-CLI; אל תשתמשו בגרסת CLI כתווית של התכונה. הנעילה הזו עודכנה ב-10 בדצמבר 2026; הסקירה מנובמבר שלעיל נותרת היסטורית.

מאגר הקורס משתמש בתמונת הפיתוח שפורסמה עבור Python 3.15,/מבוססת Debian Bookworm,
וב-Node.js 26 LTS. תמונות האפליקציה נבדקו בנפרד;
אין בכך אישור לבנייה מלאה של Codespaces או של תכונות Dev Containers.

---

## שלב 2: התאמת התכונה לשפת האפליקציה

החליפו את התכונה `node` בתכונה המתאימה לשפה שבה האפליקציה שלכם משתמשת:

```jsonc
// Python project
"ghcr.io/devcontainers/features/python:1": {},

// .NET project
"ghcr.io/devcontainers/features/dotnet:2": {},

// Java project
"ghcr.io/devcontainers/features/java:1": {},

// Go project
"ghcr.io/devcontainers/features/go:1": {}
```

השאירו את `docker-in-docker` בעת בניית תמונות באופן מקומי. בנייה מוגדרת מרוחקת ב-ACR (`docker.remoteBuild: true`) היא חלופה; סוג המארח לבדו לא תמיד מחייב שימוש ב-Docker מקומי.

---

## שלב 3: פתיחה

**ב-VS Code:**
1. התקינו את התוסף **Dev Containers** .
2. פתחו את תיקיית הפרויקט.
3. לחצו על **פתיחה מחדש במכולה** כשתופיע ההנחיה (או הפעילו את *Dev Containers: Reopen in Container*).

**ב-GitHub Codespaces:**
1. דחפו את המאגר ל-GitHub.
2. לחצו על **Code → Codespaces → Create codespace on main**.
3. המתינו לבניית המכולה — azd יהיה מוכן בטרמינל.

אם פקודת post-create של המאגר אינה יכולה להוריד חבילות Python
עקב כשל בלחיצת יד TLS, בדקו תחילה את הרשת ואת ההנחיות של הארגון שלכם.
אם אתם סומכים על מראת PyPI הציבורית של Tsinghua ומורשים להשתמש בה, תוכלו
לנסות שוב את הפקודה פעם אחת בטרמינל של המכולה, מבלי לשנות את תצורת
המכולה:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

הפעולה הזו שולחת בקשות לחבילות אל מראה של צד שלישי ומשאירה את אימות
TLS מופעל. זהו פתרון עוקף אופציונלי, לא דרישה.

---

## שלב 4: פריסה מתוך המכולה

azd מותקן מראש במכולה, ולכן תהליך העבודה הרגיל פשוט עובד:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **למה `--use-device-code`?** במכולה מרוחקת או ב-Codespace אין דפדפן מקומי שאליו אפשר להפנות, ולכן התחברות באמצעות קוד מכשיר היא הדרך האמינה. מדביקים קוד בכרטיסיית דפדפן כדי להשלים את הכניסה.

---

## מלכודות נפוצות

| בעיה | פתרון |
|---------|-----|
| `azd up` לא מצליח לבנות תמונה | הוסיפו את התכונה `docker-in-docker` של |
| ההתחברות בדפדפן נתקעת ב-Codespaces | השתמשו ב- `azd auth login --use-device-code` |
| הכלים שונים בין חברי הצוות | נעלו את גרסת ה-CLI באמצעות האפשרות `version` של תכונת azd, ונעלו גם את גרסאות סביבת הריצה של השפות |
| לא ניתן לגשת לאפליקציה בדפדפן | הוסיפו את היציאה אל `forwardPorts` |

---

## סיכום

- סביבת פיתוח במכולה הופכת את שרשרת הכלים של azd לניתנת לשחזור עבור כולם.
- הוסיפו את azd, את Azure CLI ואת Docker באמצעות תכונות *Dev Container*.
- התאימו את תכונת השפה לאפליקציה שלכם והשאירו את `docker-in-docker` עבור מארחי מכולות.
- השתמשו בהתחברות באמצעות קוד מכשיר בעת עבודה בתוך Codespaces.

---

## 🔗 ניווט

| כיוון | משאב |
|-----------|----------|
| **הקודם** | [הביאו אפליקציה משלכם](bring-your-own-app.md) |
| **דף הבית של הפרק** | [פרק 1: יסודות והתחלה מהירה](README.md) |
| **הפרק הבא** | [פרק 2: פיתוח בגישת AI-first](../chapter-02-ai-development/README.md) |

## 📖 משאבים קשורים

- [התקנה והגדרה](installation.md)
- [דף עזר לפקודות](../../resources/cheat-sheet.md)
- [המפרט הרשמי של Dev Containers](https://containers.dev/)
- [תכונת Dev Container של azd](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->