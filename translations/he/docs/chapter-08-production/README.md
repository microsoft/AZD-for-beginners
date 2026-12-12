# פרק 8: דפוסי ייצור וארגונים

**📚 קורס**: [AZD למתחילים](../../README.md) | **⏱משך**: 2–3 שעות | **⭐ מורכבות**: מתקדם

---

## סקירה כללית

פרק זה עוסק בדפוסי פריסה המותאמים לארגונים, בחיזוק האבטחה, בניטור ובאופטימיזציית עלויות עבור עומסי עבודה של בינה מלאכותית בסביבת ייצור.

זהו מסמך עזר ארכיטקטוני, ולא תבנית ייצור מלאה שאפשר לפרוס. בדוגמאות חסרים פרטי אינטגרציה שעליכם לספק ולבדוק באפליקציה שלכם; עיון ברשימת הבדיקה אינו מעיד שהמערכת מוכנה לייצור.

> **עדכון Foundry GA (2026-11-09):** השתמשו ב־ `azd >= 1.37.0` ובחבילת `microsoft.foundry` 1.0 הזמינה באופן כללי עבור תהליך העבודה של Foundry; את ההערכות מתקינים בנפרד. ראו [היקף הגרסה והעברה](production-ai-practices.md#recent-release-changes-and-fixes) ואת [דוגמת צינור העיבוד המאומת](production-ai-practices.md#cicd-pipeline-configuration). זוהי סקירת תיעוד, ולא אימות של פריסה פעילה או הצהרה גורפת על זמינות כללית של תכונות אופציונליות בתצוגה מקדימה.

> **ראיות לדוגמה (2026-12-10):** עיינו ב־ [רישום האימות של azd 1.40.2](../../examples/VALIDATION.md)
> לבדיקות ספציפיות של אפליקציה פעילה ולפערים שנותרו. בדיקות אלה אינן
> מעידות על מוכנות לייצור, על עמידות או על פריסה של הדפוסים המוצגים כאן.

## יעדי הלמידה

בסיום פרק זה תוכלו:
- לפרוס אפליקציות עמידות הפועלות במספר אזורים
- ליישם דפוסי אבטחה ארגוניים
- להגדיר ניטור מקיף
- לייעל עלויות בקנה מידה גדול
- להגדיר צינורות CI/ו־CD באמצעות AZD

---

## 📚 שיעורים

| # | שיעור | תיאור | זמן |
|---|--------|-------------|------|
| 1 | [שיטות עבודה מומלצות לבינה מלאכותית בסביבת ייצור](production-ai-practices.md) | דפוסי פריסה ארגוניים | 90 דקות |

---

## 🚀 רשימת בדיקה לייצור

- [ ] פריסה במספר אזורים לצורך עמידות
- [ ] זהות מנוהלת לצורך אימות (ללא מפתחות)
- [ ] Application Insights לניטור
- [ ] הגדרת תקציבי עלות והתראות
- [ ] הפעלת סריקת אבטחה
- [ ] שילוב צינור/עיבוד CD
- [ ] תוכנית התאוששות מאסון

---

## 🏗️ דפוסים ארכיטקטוניים

### דפוס 1: בינה מלאכותית במיקרו־שירותים

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### דפוס 2: בינה מלאכותית מונעת אירועים

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 שיטות עבודה מומלצות לאבטחה

```bicep
// Illustrative properties from different resources, NOT a standalone Bicep file.
// Attach identity to the application host:
identity: {
  type: 'SystemAssigned'
}

// AI account properties (also require private endpoints, DNS and app connectivity):
properties: {
  publicNetworkAccess: 'Disabled'
  networkAcls: {
    defaultAction: 'Deny'
  }
}
```

---

## 💰 אופטימיזציית עלויות

| אסטרטגיה | האילוץ העיקרי |
|----------|---------|
| הקטנה לאפס (Container Apps) | נדרש גורם מפעיל מתאים; שירותים אחרים עדיין כרוכים בעלויות |
| השתמשו במסלולי צריכה עבור פיתוח | השוו את התמחור של השירותים שנבחרו ואת עומס העבודה |
| שינוי קנה מידה מתוזמן | שינוי קנה מידה באמצעות תשתית נתמכת/אוטומציה |
| התחייבויות שמורות/קיבולת מוקצית מראש | רק כאשר הדבר נתמך; התחייבויות עלולות להגדיל את עלויות המשאבים שאינם בשימוש |

השתמשו ב־ [דפוס משאבי התקציב המלא](production-ai-practices.md#2-cost-monitoring-and-budgets) עם תאריך התחלה תקף, היקף חיוב, נמענים והרשאות. תקציב שולח התראות; הוא אינו מגביל את ההוצאות. החיסכון תלוי בניצולת שנמדדה, ואחוזי חיסכון אינם מובטחים.

---

## 📊 הגדרת ניטור

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 ניווט

| כיוון | פרק |
|-----------|---------|
| **הקודם** | [פרק 7: פתרון בעיות](../chapter-07-troubleshooting/README.md) |
| **הקורס הושלם** | [דף הבית של הקורס](../../README.md) |

---

## 📖 משאבים קשורים

- [מדריך סוכני בינה מלאכותית](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [פתרונות מרובי סוכנים](../chapter-05-multi-agent/README.md)
- [דוגמה למיקרו־שירותים](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->