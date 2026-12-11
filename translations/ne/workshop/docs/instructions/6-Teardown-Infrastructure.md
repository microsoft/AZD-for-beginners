# 6. पूर्वाधार हटाउने

> [!TIP]
> **यो मोड्युलको अन्त्यसम्ममा तपाईंले यी काम गर्न सक्नुहुनेछ:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## अतिरिक्त अभ्यासहरू

परियोजना हटाउनुअघि, केही मिनेट खुला अन्वेषण गर्न बिताउनुहोस्।

> [!NOTE]
> **यी अन्वेषणका प्रश्नहरू प्रयास गर्नुहोस्**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## पूर्वाधार हटाउनुहोस्

> [!WARNING]
> **यदि तपाईंले GA होस्टेड-एजेन्ट अभ्यास पनि पूरा गर्नुभएको छ भने**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. पूर्वाधार हटाउन यति गरे पुग्छ:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. चयन गरिएको वातावरण पुष्टि गर्नुहोस् र मेटाइने स्रोतहरूको समीक्षा गर्नुहोस्। यसले Azure स्रोतहरू हटाउँछ र डेटा नष्ट गर्न सक्छ। यो सिकाइ कार्यप्रवाहका लागि पुष्टि गर्ने अनुरोधलाई यथावत् राख्नुहोस्। पूरा भएपछि तपाईंले यससँग मिल्दोजुल्दो आउटपुट देख्नुहुनेछ:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. पोर्टलमा मेटिएको पुष्टि गर्नुहोस् र डिप्लोयमेन्टको दायराबाहिरका स्रोतहरू जाँच गर्नुहोस्। लागतको रिपोर्टिङ र कोटा अद्यावधिक हुन ढिलो हुन सक्छ। तपाईंले स्पष्ट रूपमा नहटाएसम्म स्थानीय `.azure` कन्फिगरेसन बाँकी रहन्छ।

1. `azd down --purge` ले समर्थित सफ्ट-डिलिट गरिएका स्रोतहरू स्थायी रूपमा मेटाउन पनि अनुरोध गर्छ। पुनःप्राप्ति आवश्यक नहुँदा र तपाईंले अवधारण/पर्ज-सुरक्षा नीतिहरू बुझेको अवस्थामा मात्र यसको प्रयोग गर्नुहोस्। यसले कोटा तुरुन्तै उपलब्ध हुने ग्यारेन्टी गर्दैन।

1. सफाइ पुष्टि गर्न मात्र पुनः डिप्लोय नगर्नुहोस्। पछि जानाजानी गरिने `azd up` ले बाँकी स्थानीय इनपुटहरू प्रयोग गरेर स्रोतहरू पुनः सिर्जना गर्न सक्छ र फेरि शुल्क लाग्न सक्छ। मोडेल अद्यावधिकहरूमा सामान्यतया पूर्वाधार हटाउनुको सट्टा समर्थित प्रावधान परिवर्तनहरू प्रयोग गरिन्छ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->