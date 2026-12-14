# פרק 5: פתרונות בינה מלאכותית מרובי-סוכנים

**📚 קורס**: [AZD For Beginners](../../README.md) | **⏱משך**: 2–3 שעות | **⭐ מורכבות**: מתקדם

---

## סקירה כללית

הפרק הזה עוסק בדפוסי ארכיטקטורה מתקדמים מרובי-סוכנים, בתזמור סוכנים ובעבודת התכנון הנדרשת לפריסות בסביבת ייצור.

> **היקף הסקירה:** הנחיות הפקודות של הפרק נבדקו מול `azd 1.37.2`
> בנובמבר. ה [אימות הדוגמה של דצמבר](../../examples/VALIDATION.md)
> משתמש ב `azd 1.40.2`; קריאות למודל הקמעונאי אינן מאשרות שקיימת אפליקציה עובדת מרובת-סוכנים.

## יעדי למידה

בהשלמת הפרק הזה תוכלו:
- להבין דפוסי ארכיטקטורה מרובי-סוכנים
- לפרוס מערכות מתואמות של סוכני בינה מלאכותית
- לממש תקשורת בין סוכנים
- לזהות דרישות מימוש ותפעול לפני המעבר לייצור

---

## שיעורים

| # | שיעור | תיאור | זמן |
|---|--------|-------------|------|
| 1 | [יסודות של מערכות מרובות-סוכנים](multi-agent-basics.md) | תרגול מעשי: פריסת אפליקציה עובדת מרובת-סוכנים באמצעות `azd up` | 45 דקות |
| 2 | [דפוסי תיאום](../chapter-06-pre-deployment/coordination-patterns.md) | אסטרטגיות לתזמור סוכנים (נמשך בפרק 6) | 30 דקות |
| 3 | [פריסת תבנית ARM](../../examples/retail-multiagent-arm-template/README.md) | שלד תשתית ובדיקות מודל סינתטיות; ללא אפליקציית סוכן | תלוי בתוכנית |

> **התחילו בשיעור 1.** זהו השיעור היחיד בפרק הזה שהוא מעשי לחלוטין וניתן לפריסה. שיעור 2 נמצא בפרק 6 (הוא משותף לתכנון שלפני הפריסה), ו [Retail Multi-Agent Solution](../../examples/retail-scenario.md) הוא שרטוט ארכיטקטורה — אסמכתת תכנון, לא תבנית להפעלה בפקודה אחת.

---

## התחלה מהירה

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **איזו גישה?** השתמשו ב `azd init --template` כדי להתחיל מדוגמה עובדת. השתמשו ב `azd ai agent init` באופן אינטראקטיבי, או `azd ai agent init --template <path-to-azure.yaml>` כדי לאמץ פרויקט סוכנים עדכני. עיינו ב [אסמכתת AZD AI CLI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) לדרישות גרסה ולהעברת ההערכה.

הפעילו את החלופות האלה בתיקיות ריקות ונפרדות. תהליך העבודה של Foundry GA מחייב `azd >= 1.37.0`; הזרימה האינטראקטיבית שלו אינה יוצרת את צינור Service Bus המותאם אישית שבשיעור התיאום. לבדיקות מקומיות, לפריסת קוד ולניקוי פרויקטים חדשים לעומת פרויקטים בשימוש חוזר, פעלו לפי [המדריך לסוכן המתארח](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## ארכיטקטורה מרובת-סוכנים

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## פתרון נבחר: Retail Multi-Agent

ה [Retail Multi-Agent Solution](../../examples/retail-scenario.md) מציע
את הארכיטקטורה הבאה; הסוכנים האלה אינם ממומשים באמצעות מכולות
מציינות-מקום:

- **סוכן הלקוחות**: מטפל באינטראקציות ובהעדפות של משתמשים
- **סוכן המלאי**: מנהל מלאי ועיבוד הזמנות
- **מתזמר**: מתאם בין סוכנים
- **זיכרון משותף**: ניהול הקשר בין סוכנים

### שירותים בשימוש

| שירות | מטרה |
|---------|---------|
| מודלים של Microsoft Foundry | הבנת שפה |
| Azure AI Search | קטלוג מוצרים |
| Cosmos DB | מצב וזיכרון של הסוכן |
| Container Apps | אירוח סוכנים |
| Application Insights | ניטור |

---

## ניווט

| כיוון | פרק |
|-----------|---------|
| **הקודם** | [פרק 4: תשתית](../chapter-04-infrastructure/README.md) |
| **הבא** | [פרק 6: לפני הפריסה](../chapter-06-pre-deployment/README.md) |

---

## משאבים קשורים

- [מדריך סוכני בינה מלאכותית](../chapter-02-ai-development/agents.md)
- [שיטות עבודה לבינה מלאכותית בסביבת ייצור](../chapter-08-production/production-ai-practices.md)
- [פתרון בעיות בבינה מלאכותית](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->