# פרק 2: פיתוח בגישת AI תחילה

**📚 קורס**: [AZD למתחילים](../../README.md) | **⏱️ משך**: 4–5 שעות, כולל הסדנה | **⭐ רמת מורכבות**: בינונית

---

## סקירה כללית

בפרק זה נתמקד בפריסת יישומים מבוססי AI באמצעות Azure Developer CLI ושירותי Microsoft Foundry. החל מיישומי צ'אט פשוטים של AI ועד לסוכנים חכמים עם כלים.

> **עדכון זמינות כללית של Foundry (2026-11-09):** חבילת `microsoft.foundry` 1.0 זמינה [לכלל המשתמשים](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). השתמשו ב- `azd >= 1.37.0`; הערכות עדיין מותקנות בנפרד. [המדריך לסוכן המתארח](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) כולל בדיקה מקומית באמצעות Agent Inspector ופריסת קוד מרוחקת. זו סקירת תיעוד, ולא אימות של פריסה פעילה; תכונות תצוגה מקדימה אופציונליות שומרות על סטטוס משלהן.

> **ראיות לדוגמה (2026-12-10):** רשומת האימות של [azd 1.40.2](../../examples/VALIDATION.md)
> כוללת הסקת מסקנות מקומית ללא סיסמה באמצעות CLI של צ'אט. היא אינה מאמתת את
> המדריך לסוכן המתארח, ההערכות או RAG חיצוני מלא/ליישומי סוכנים.

## יעדי למידה

בסיום הפרק תוכלו:
- לפרוס יישומי AI באמצעות תבניות AZD מוכנות מראש
- להבין את האינטגרציה בין Microsoft Foundry ל-AZD
- להתקין את חבילת הזמינות הכללית ולבדוק סוכן מתארח באופן מקומי לפני פריסת קוד המקור שלו ל-Foundry
- לסקור את `azure.yaml`, נכסי ההערכה ואת הניקוי הנדרש בפרויקטים חדשים לעומת פרויקטים שנעשה בהם שימוש חוזר
- להגדיר ולבצע התאמה אישית של סוכני AI עם כלים
- לפרוס יישומי RAG (יצירה מוגברת באמצעות אחזור) יישומים

---

## 📚 שיעורים

| # | שיעור | תיאור | משך |
|---|--------|-------------|------|
| 1 | [אינטגרציה עם Microsoft Foundry](microsoft-foundry-integration.md) | חבילת זמינות כללית, תהליך עבודה של סוכן מתארח מקומי לענן והערכות | 60 דקות |
| 2 | [מדריך לסוכני AI](agents.md) | פריסת סוכנים חכמים עם כלים | 45 דקות |
| 3 | [פריסת מודלי AI](ai-model-deployment.md) | פריסה והגדרה של מודלי AI | 30 דקות |
| 4 | [מעבדת סדנת AI](ai-workshop-lab.md) | התנסות מעשית: בחינת תבנית ותכנון ההמרה שלה | 2–3 שעות |

---

## 🚀 התחלה מהירה

בחרו אפשרות אחת בספרייה חדשה וריקה. הסיומת `.` מאתחלת את הספרייה הנוכחית; אחרת AZD יכולה ליצור ספריית משנה בלי לשנות את ספריית העבודה של המעטפת שלכם.

עבור **מסלול פריסת הקוד של סוכן מתארח בזמינות כללית**, התחילו ב [מדריך המפורט](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). נדרשים AZD 1.37.0 ומעלה, uv עדכני, Python 3.13 ומעלה, הרשאות Foundry ומכסת מודלים. תבניות היישומים המלאות שלהלן הן חלופות, ולא תנאי מוקדם למדריך הזה.

```bash
# Option 1: RAG Chat Application
azd init --template azure-search-openai-demo .
azd up

# Option 2: AI Agents
azd init --template get-started-with-ai-agents .
azd up

# Option 3: Quick Chat App
azd init --template openai-chat-app-quickstart .
azd up
```

---

## 🤖 תבניות AI מומלצות

| תבנית | תיאור | שירותים |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | צ'אט RAG עם הפניות | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | סוכן AI עם כלים | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | צ'אט AI בסיסי | OpenAI + Container Apps |

---

## 💰 מודעות לעלויות

אלה טווחים להמחשה, לא הצעות מחיר או תקרות; תעבורת מודלים, מק/טי מחשוב של Search, אזור ותכונות אופציונליות עלולים לחרוג מהם. לפני הקצאת משאבים, בדקו את הנחיות התמחור העדכניות של הדוגמה שבחרתם.

| סביבה | עלות חודשית משוערת |
|-------------|----------------------|
| פיתוח | $80-150 |
| סביבת בדיקות | $150-300 |
| ייצור | $300-3,500+ |

**ניקוי:** בדקו את `azd down` לפני האישור: עבור פרויקט Foundry שנוצר לאחרונה, הפעולה מוחקת את קבוצת המשאבים ואת כל מה שנמצא בה. עבור פרויקט Foundry שנעשה בו שימוש חוזר, הפרויקט ומשאבי הסוכן נשארים במקומם; פעלו לפי ההנחיות שב [מדריך הניקוי](microsoft-foundry-integration.md#7-clean-up-deliberately) כדי להסיר בנפרד משאבים לא רצויים.

---

## 🔗 ניווט

| כיוון | פרק |
|-----------|---------|
| **הקודם** | [פרק 1: יסודות](../chapter-01-foundation/README.md) |
| **הבא** | [פרק 3: תצורה](../chapter-03-configuration/README.md) |
| **דילוג אל** | [פרק 8: דפוסי ייצור](../chapter-08-production/README.md) |

---

## 📖 משאבים קשורים

- [פתרון בעיות ב-AI](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [שיטות עבודה מומלצות ל-AI בסביבת ייצור](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->