# 7. סיכום והצעדים הבאים

> [!TIP]
> **המסרים העיקריים שכדאי לזכור הם**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. מה השגתם

כל הכבוד! בסדנה זו הצלחתם:

| מודול | הישג |
|:---|:---|
| **מודול 1** | לגלות את Azure Developer CLI ולבחור תבנית AI |
| **מודול 2** | לפרוס ולאמת פתרון מלא של סוכני AI |
| **מודול 3** | לפרק את התבנית כדי להבין את הארכיטקטורה שלה |
| **מודול 4** | לחקור את `azure.yaml` הגדרות התצורה וה-hooks של מחזור החיים |
| **מודול 5** | להתאים אישית את התבנית לתרחיש שלכם |
| **מודול 6** | להסיר בבטחה את התשתית ולנהל משאבים |

---

## 2. מושגי מפתח שלמדתם

### Azure Developer CLI (azd)
- `azd init` - אתחול פרויקטים מתבניות
- `azd up` - הקצאה ופריסה בפקודה אחת
- `azd env` - ניהול משתני סביבה
- `azd down` - ניקוי משאבים בבטחה

### מבנה תבנית AZD
- `azure.yaml` - הגדרות תצורה ו-hooks לפריסה
- `infra/` - תשתית כקוד באמצעות Bicep
- `src/` - קוד המקור של היישום
- `scripts/` - סקריפטים לאוטומציה ולהגדרה

### יכולות Microsoft Foundry
- שירות סוכני AI לעוזרים חכמים
- חיפוש קבצים ו-Azure AI Search לאחזור ידע
- מעקב, ניטור והערכה מובנים
- צוות אדום לאימות בטיחות AI

---

## 3. המשיכו במסע הלמידה שלכם

### הצעדים הבאים המומלצים

| מסלול | משאב | זמן |
|:---|:---|:---|
| **השלמת הקורס** | [תוכנית הלימודים AZD for Beginners](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | בקצב שלכם |
| **נסו תבנית אחרת** | [תבניות Microsoft Foundry](https://ai.azure.com/templates) | 1–2 שעות |
| **העמקה** | [התיעוד של Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | מתמשך |
| **קהילה** | [Azure Discord](https://aka.ms/foundry/discord) | הצטרפו עוד היום! |

### תבניות מומלצות לנסות בהמשך

1. **[התחילו עם צ'אט AI](https://github.com/Azure-Samples/get-started-with-ai-chat)** - צ'אט בסיסי עם הנתונים שלכם
2. **[הדגמת Azure Search OpenAI](https://github.com/Azure-Samples/azure-search-openai-demo)** - דפוסי RAG מתקדמים
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - תרחישים קמעונאיים לארגונים

---

## 4. אתגר הסדנה

מוכנים לבחון את הכישורים שלכם? נסו את האתגרים הבאים:

| אתגר | תיאור | קושי |
|:---|:---|:---|
| **1. תרחיש של כמה סוכנים** | פרסו והתאימו לתעשייה אחרת (לדוגמה, בריאות או פיננסים) | ⭐⭐ |
| **2. מאגר ידע מותאם אישית** | הוסיפו קובצי נתונים משלכם וצרו אינדקס חיפוש מותאם אישית | ⭐⭐⭐ |
| **3. פריסה לסביבת ייצור** | הגדירו CI/ו-CD באמצעות GitHub Actions עם `azd pipeline config` | ⭐⭐⭐⭐ |

---

## 5. שתפו את המשוב שלכם

המשוב שלכם עוזר לנו לשפר את הסדנה!

- **בעיות ב-GitHub**: [פרסמו משוב](https://github.com/microsoft/azd-for-beginners/issues) - תייגו באמצעות `Workshop`
- **Discord**: הצטרפו ל [Microsoft Foundry Discord](https://aka.ms/foundry/discord) - פרסמו ב `#get-help`
- **תרומות**: עזרו לשפר את הסדנה על ידי שליחת בקשות משיכה!

---

## תודה! 🎉

תודה שהשלמתם את סדנת AZD למפתחי AI. אנו מקווים שהחוויה הזו הקנתה לכם את הכישורים ואת הביטחון הדרושים לבנייה ולפריסה של יישומי AI ב-Azure.

**המשיכו לבנות, המשיכו ללמוד, וברוכים הבאים לקהילת מפתחי Azure AI!**

---

| | |
|:---|:---|
| **📚 דף הבית של הקורס** | [AZD למתחילים](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 תיעוד** | [מסמכי Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ תבניות AI** | [תבניות Microsoft Foundry](https://ai.azure.com/templates) |
| **💬 קהילה** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->