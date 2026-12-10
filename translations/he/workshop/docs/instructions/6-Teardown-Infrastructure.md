# 6. פירוק התשתית

> [!TIP]
> **בסוף המודול הזה תוכלו:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## תרגילי בונוס

לפני שנפרק את הפרויקט, הקדישו כמה דקות לחקירה פתוחה.

> [!NOTE]
> **נסו את ההצעות הבאות לחקירה**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## הסרת הקצאת התשתית

> [!WARNING]
> **אם השלמתם גם את התרגיל של סוכן האירוח GA**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. פירוק התשתית פשוט כמו:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. אשרו שהסביבה שנבחרה נכונה ועיינו במשאבים שיימחקו. פעולה זו מסירה משאבי Azure ועלולה להשמיד נתונים. השאירו את בקשת האישור עבור תהליך הלמידה הזה. בסיום תראו פלט דומה לזה:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. אמתו את המחיקה בפורטל ובדקו אם נותרו משאבים מחוץ להיקף הפריסה. דיווחי עלויות ועדכוני מכסות עשויים להתעכב. התצורה המקומית של `.azure` נשארת אלא אם תסירו אותה במפורש.

1. `azd down --purge` מבקש גם מחיקה לצמיתות של משאבים נתמכים שנמחקו באופן רך. השתמשו בו רק כשאין צורך בשחזור וכשאתם מבינים את מדיניות השמירה/ומדיניות ההגנה מפני טיהור. הדבר אינו מבטיח שחרור מיידי של מכסה.

1. אל תפרסו מחדש רק כדי לוודא שהניקוי הושלם. הפעלה מכוונת מאוחרת יותר של `azd up` יכולה ליצור מחדש משאבים באמצעות הקלטים המקומיים שנותרו, ולגרום שוב לחיובים. עדכוני מודל משתמשים בדרך כלל בשינויי הקצאה נתמכים, ולא בפירוק.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->