# 6. تفكيك البنية التحتية

> [!TIP]
> **بنهاية هذه الوحدة، ستتمكن من:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## تمارين إضافية

قبل تفكيك المشروع، خصص بضع دقائق للاستكشاف المفتوح.

> [!NOTE]
> **جرّب أفكار الاستكشاف هذه**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## إلغاء توفير البنية التحتية

> [!WARNING]
> **إذا أكملت أيضًا تمرين الوكيل المستضاف في GA**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. تفكيك البنية التحتية سهل بقدر:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. أكّد البيئة المحددة وراجع الموارد التي ستُحذف. يؤدي ذلك إلى إزالة موارد Azure وقد يتسبب في إتلاف البيانات. أبقِ على مطالبة التأكيد في سير عمل التعلّم هذا. عند اكتمال العملية، سيظهر لك ناتج مشابه لما يلي:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. تحقّق من الحذف في المدخل وابحث عن الموارد الموجودة خارج نطاق النشر. قد يتأخر تحديث تقارير التكلفة والحصص. يظل تكوين `.azure` المحلي موجودًا ما لم تزلْه صراحةً.

1. يطلب `azd down --purge` أيضًا حذفًا نهائيًا للموارد المدعومة المحذوفة حذفًا مبدئيًا. استخدمه فقط عندما لا تكون الاستعادة مطلوبة وتكون على دراية بسياسات الاحتفاظ/الحماية من المسح. لا يضمن ذلك تحرير الحصة فورًا.

1. لا تُعِد النشر لمجرد التحقق من التنظيف. يمكن لـ `azd up` لاحق ومقصود إعادة إنشاء الموارد باستخدام المدخلات المحلية المتبقية، وسيؤدي ذلك إلى تكبد رسوم مجددًا. عادةً ما تستخدم تحديثات النماذج تغييرات التوفير المدعومة، لا التفكيك.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->