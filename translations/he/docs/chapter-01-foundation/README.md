# פרק 1: יסודות והתחלה מהירה

**📚 קורס**: [AZD למתחילים](../../README.md) | **⏱משך**: 75–120 דקות, כולל הפריסה הראשונה; התרגילים הנוספים אורכים יותר | **⭐ רמת קושי**: מתחילים

---

## סקירה כללית

בפרק זה נכיר את Azure Developer CLI (azd) ואת יסודותיו. נלמד מושגי יסוד, נתקין את הכלים ונפרוס את היישום הראשון שלנו ב-Azure.

> **היקף הבדיקה:** פקודות הפרק נבדקו מול `azd 1.37.2` בנובמבר.
> האימות הנפרד של [דוגמאות מדצמבר](../../examples/VALIDATION.md) משתמש ב-
> `azd 1.40.2` וכולל בדיקות Azure חיות נבחרות, ולא את כל מקטעי השיעורים.

## יעדי הלמידה

בסיום הפרק תוכלו:
- להבין מהו Azure Developer CLI ובמה הוא שונה מ-Azure CLI
- להתקין ולהגדיר את AZD בפלטפורמה שלכם
- לפרוס את היישום הראשון שלכם ב-Azure באמצעות `azd up`
- לנקות את המשאבים באמצעות `azd down`

---

## 📚 שיעורים

| # | שיעור | תיאור | זמן |
|---|--------|-------------|------|
| 1 | [יסודות AZD](azd-basics.md) | מושגי יסוד, מונחים ומבנה הפרויקט | 15 דקות |
| 2 | [התקנה והגדרה](installation.md) | מדריכי התקנה ייעודיים לכל פלטפורמה | 10 דקות |
| 3 | [הפרויקט הראשון שלכם](first-project.md) | התנסות מעשית: פריסת אפליקציית אינטרנט ב-Azure | 20 דקות |
| 4 | [הביאו אפליקציה משלכם](bring-your-own-app.md) | הוספת azd לפרויקט קיים שלכם | 15 דקות |
| 5 | [מכולות פיתוח ו-Codespaces](dev-containers.md) | סביבות azd שניתן לשחזר באמצעות מכולות פיתוח | 15 דקות |

---

## ✅ התחילו כאן: אימות ההגדרה

לפני שמתחילים, ודאו שהמחשב המקומי שלכם מוכן לתבנית של פרק 1:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

אם הסקריפט מדווח על כלים חסרים, התקינו אותם תחילה ורק אז המשיכו בפרק.

---

## 🚀 התחלה מהירה

הריצו את פקודות Bash האלה משורש המאגר, כאשר Docker פועל. השתמשו ב-
דוגמת Flask המקומית המתוחזקת; תבניות todo הישנות הועברו לארכיון.

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

תגובה צפויה לבדיקת תקינות: HTTP 200 עם `"status": "healthy"`. היעזרו ב-
[מדריך הדוגמה](../../../../examples/container-app/simple-flask-api) לבדיקות CRUD.
ודאו שהמשאבים הוסרו ב-Azure; אל תשתמשו באפשרויות force או purge כברירת מחדל.

---

## ✅ קריטריוני הצלחה

בסיום הפרק תוכלו:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 ניווט

| כיוון | פרק |
|-----------|---------|
| **הבא** | [פרק 2: פיתוח בגישת AI תחילה](../chapter-02-ai-development/README.md) |
| **דילוג אל** | [פרק 3: הגדרות](../chapter-03-configuration/README.md) |

---

## 📖 משאבים קשורים

- [דף עזר לפקודות](../../resources/cheat-sheet.md)
- [שאלות נפוצות](../../resources/faq.md)
- [מילון מונחים](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->