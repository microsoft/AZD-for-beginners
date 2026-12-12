# פרק 3: תצורה ואימות

**📚 קורס**: [AZD למתחילים](../../README.md) | **⏱משך**: 90–150 דקות, כולל תרגול אינטגרציה | **⭐ רמת מורכבות**: בינונית

---

## סקירה כללית

בפרק זה נעסוק בהגדרת סביבות, בדפוסי אימות ובשיטות אבטחה מומלצות לפריסות באמצעות Azure Developer CLI.

> **היקף הסקירה:** פקודות הפרק נבדקו מול `azd 1.37.2` בנובמבר.
> האימות הנפרד של [אימות הדוגמאות בדצמבר](../../examples/VALIDATION.md) משתמש ב־
> `azd 1.40.2` וכולל בדיקות Azure חיות נבחרות, ולא את כל קטעי השיעורים.

## יעדי הלמידה

לאחר השלמת הפרק תוכלו:
- לשלוט בהיררכיית התצורה של AZD
- לנהל סביבות מרובות (פיתוח, הכנה, ייצור)
- ליישם אימות מאובטח באמצעות זהויות מנוהלות
- להגדיר הגדרות ייחודיות לכל סביבה

---

## 📚 שיעורים

| # | שיעור | תיאור | זמן |
|---|--------|-------------|------|
| 1 | [מדריך התצורה](configuration.md) | הגדרה וניהול של סביבות | 30 דקות |
| 2 | [אימות ואבטחה](authsecurity.md) | דפוסים של זהויות מנוהלות ו-RBAC | 30 דקות |

---

## 🚀 התחלה מהירה

הריצו מתיקיית השורש של יישום **azd שכבר אותחל**, ולא ממאגר הקורס. השתמשו בשמות סביבה פנויים אם שמות הסביבה האלה כבר קיימים.

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` הוא להמחשה: הוא משפיע על התשתית רק אם התבנית שלכם צורכת אותו במפורש. ערכי `azd env set` רגילים נשמרים מקומית בטקסט פשוט; הם אינם מאוחסנים בצורה מאובטחת כסודות.

---

## 🔧 היררכיית התצורה

הקפידו להבחין בין שלושה משטחי תצורה שונים: העדפות גלובליות (`azd config`), מבנה הפרויקט (`azure.yaml`), וערכים לכל סביבה (`azd env`). דגלים משנים רק את ההגדרות שבהן הם תומכים בפועל; אין שכבת־על אחידה שמעבירה משתני סביבה שרירותיים אל `azure.yaml` או אל Bicep.

---

## 🔐 שיטות אבטחה מומלצות

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## 🔗 ניווט

| כיוון | פרק |
|-----------|---------|
| **הקודם** | [פרק 2: פיתוח בעזרת AI](../chapter-02-ai-development/README.md) |
| **הבא** | [פרק 4: תשתית](../chapter-04-infrastructure/README.md) |

---

## 📖 משאבים קשורים

- [בדיקות לפני פריסה](../chapter-06-pre-deployment/README.md)
- [פתרון בעיות](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->