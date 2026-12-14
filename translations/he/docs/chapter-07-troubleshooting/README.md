# פרק 7: פתרון בעיות וניפוי באגים

**📚 קורס**: [AZD למתחילים](../../README.md) | **⏱משך**: 1–1.5 שעות | **⭐ רמת מורכבות**: בינוני

---

## סקירה כללית

פרק זה יעזור לכם לאבחן ולפתור בעיות נפוצות בעבודה עם Azure Developer CLI, החל מכשלים בפריסה ועד לבעיות ייחודיות ל-AI.

> **היקף הסקירה:** ההנחיות בפרק בנוגע לפקודות נבדקו מול `azd 1.37.2`
> בנובמבר. האימות הנפרד של הדוגמאות בדצמבר [אימות דוגמאות בדצמבר](../../examples/VALIDATION.md)
> משתמש ב `azd 1.40.2` ומתעד כשלים ומגבלות בפועל של השירות.
> החליפו שמות ומשאבים לדוגמה ומזהים; לעולם אל תפרסמו נתוני אבחון פרטיים גולמיים.

## יעדי הלמידה

לאחר השלמת פרק זה תוכלו:
- לאבחן כשלים נפוצים בפריסה באמצעות AZD
- לנפות באגים בבעיות אימות והרשאות
- לפתור בעיות קישוריות לשירותי AI
- להשתמש בפורטל Azure וב-CLI לצורך פתרון בעיות

---

## 📚 שיעורים

| # | שיעור | תיאור | זמן |
|---|--------|-------------|------|
| 1 | [בעיות נפוצות](common-issues.md) | בעיות נפוצות שנתקלים בהן לעיתים קרובות | 30 דקות |
| 2 | [מדריך לניפוי באגים](debugging.md) | אסטרטגיות שלב אחר שלב לניפוי באגים | 45 דקות |
| 3 | [פתרון בעיות ב-AI](ai-troubleshooting.md) | בעיות ייחודיות ל-AI | 30 דקות |

---

## 🚨 תיקונים מהירים

### בעיות אימות
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### כשלים בהקצאת משאבים
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### התנגשויות בין משאבים
בדקו תחילה את המשאב הקיים ואת שגיאות הפריסה. אל תמחקו סביבה משותפת או סביבת ייצור כדי לפתור התנגשות בשמות. עבור **סביבה חדשה וזמנית שאפשר למחוק**, השתמשו בשם ייחודי:

```bash
azd env new different-name
azd up
```

### חריגה מהמכסה
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

שינוי של `AZURE_LOCATION` אינו מעביר משאבים קיימים ועלול לגרום להתנגשויות מיקום בפריסה מחדש.

---

## 📋 הפניה לקודי שגיאה

| שגיאה | סיבה | פתרון |
|-------|-------|----------|
| `AuthenticationError` | לא מחובר | `azd auth login` |
| `ResourceNotFound` | חסר משאב | בדקו את שמות המשאבים |
| `QuotaExceeded` | מגבלות מינוי | בקשו הגדלת מכסה |
| `InvalidTemplate` | שגיאת תחביר ב-Bicep | `az bicep build` |
| `Conflict` | המשאב קיים | השתמשו בשם חדש או מחקו אותו |
| `Forbidden` | אין הרשאות מספיקות | בדקו את תפקידי RBAC |

---

## 🔄 איפוס ושחזור

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

איפוס מלא מוחק נתונים ועשוי לשנות נקודות קצה. גבו את הנתונים תחילה ועיינו בהנחיות האינטראקטיביות למחיקה. `--force --purge` מתאים רק לסביבות זמניות המיועדות למחיקה, כאשר הכוונה היא למחיקה בלתי הפיכה.

---

## 🔗 ניווט

| כיוון | פרק |
|-----------|---------|
| **הקודם** | [פרק 6: הכנה לפריסה](../chapter-06-pre-deployment/README.md) |
| **הבא** | [פרק 8: ייצור](../chapter-08-production/README.md) |

---

## 📖 משאבים קשורים

- [בדיקות לפני פריסה](../chapter-06-pre-deployment/preflight-checks.md)
- [מדריך תצורה](../chapter-03-configuration/configuration.md)
- [בעיות ב-AZD ב-GitHub](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->