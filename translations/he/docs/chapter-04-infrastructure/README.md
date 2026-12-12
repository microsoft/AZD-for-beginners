# פרק 4: תשתית כקוד ופריסה

**📚 קורס**: [AZD למתחילים](../../README.md) | **⏱משך**: שעתיים עד שלוש שעות קריאה; יש להקצות זמן נוסף לתרגילי פריסה | **⭐ רמת מורכבות**: בינונית

---

## סקירה כללית

פרק זה עוסק בתשתית כקוד (IaC) בדפוסי עבודה עם תבניות Bicep, הקצאת משאבים ואסטרטגיות פריסה באמצעות Azure Developer CLI.

> **היקף הסקירה:** פקודות הפרק נבדקו מול `azd 1.37.2` בנובמבר.
> הבדיקה הנפרדת של [אימות הדוגמה בדצמבר](../../examples/VALIDATION.md) משתמשת ב-
> `azd 1.40.2` וכוללת בדיקות נבחרות ועדכניות של Azure, ולא כל קטעי השיעורים.

## יעדי למידה

בסיום פרק זה תוכלו:
- להבין את המבנה ואת התחביר של תבניות Bicep
- להקצות משאבי Azure באמצעות `azd provision`
- לפרוס יישומים באמצעות `azd deploy`
- ליישם אסטרטגיות פריסה כחולה-ירוקה ופריסה מדורגת

---

## 📚 שיעורים

| # | שיעור | תיאור | זמן |
|---|--------|-------------|------|
| 1 | [הקצאת משאבים](provisioning.md) | ניהול משאבי Azure באמצעות AZD | 45 דקות |
| 2 | [מדריך פריסה](deployment-guide.md) | אסטרטגיות לפריסת יישומים | 45 דקות |
| 3 | [כתיבת תבנית משלכם](custom-templates.md) | בניית תבניות azd לשימוש חוזר ופרסומן | 30 דקות |

---

## 🚀 התחלה מהירה

משורש המאגר, השתמשו בדוגמת Flask המתוחזקת כאשר Docker פועל.
תחילה הציגו תצוגה מקדימה, ולאחר מכן הקצו משאבים ופרסו רק בסביבת הלמידה שבחרתם.

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new infrastructure-practice

# Preview what will be created
azd provision --preview

# Provision infrastructure only
azd provision

# Deploy code only
azd deploy

# Verify the application, not just provisioning
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

לחלופין, `azd up` משלב הקצאת משאבים ופריסה; אל תריצו אותו כשלב נוסף שנדרש.
לאחר האימות, בדקו את `azd down` וודאו את
הסרת המשאבים של הסביבה שנבחרה.

---

## 📁 מבנה פרויקט AZD

```
my-project/
├── azure.yaml            # ← Project definition
├── infra/                # ← Infrastructure as Code
│   ├── main.bicep        # Entry point
│   ├── main.parameters.json
│   └── modules/          # Reusable components
│       ├── web.bicep
│       └── database.bicep
└── src/                  # Application code
    └── api/
```

---

## 🔧 פקודות חיוניות

| פקודה | תיאור |
|---------|-------------|
| `azd init` | אתחול פרויקט |
| `azd provision` | יצירת משאבי Azure |
| `azd deploy` | פריסת קוד היישום |
| `azd up` | הקצאה ופריסה |
| `azd down` | בדיקה ומחיקה של המשאבים המנוהלים של הסביבה שנבחרה |

---

## 🔗 ניווט

| כיוון | פרק |
|-----------|---------|
| **הקודם** | [פרק 3: תצורה](../chapter-03-configuration/README.md) |
| **הבא** | [פרק 5: פתרונות מרובי-סוכנים](../chapter-05-multi-agent/README.md) |

---

## 📖 משאבים קשורים

- [בדיקות לפני פריסה](../chapter-06-pre-deployment/README.md)
- [דוגמאות ל-Container App](../../examples/container-app/README.md)
- [דוגמה ליישום מסד נתונים](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->