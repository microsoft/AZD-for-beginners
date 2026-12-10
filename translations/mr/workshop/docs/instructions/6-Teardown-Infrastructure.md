# 6. पायाभूत सुविधा हटवणे

> [!TIP]
> **या मॉड्यूलच्या शेवटी तुम्ही हे करू शकाल:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## बोनस सराव

प्रकल्प हटवण्यापूर्वी, मुक्तपणे शोध घेण्यासाठी काही मिनिटे द्या.

> [!NOTE]
> **हे शोधपर प्रश्न वापरून पाहा**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## पायाभूत सुविधांचे डिप्रोव्हिजन करा

> [!WARNING]
> **तुम्ही GA होस्टेड-एजंटचा सरावही पूर्ण केला असल्यास**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. पायाभूत सुविधा हटवणे इतके सोपे आहे:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. निवडलेल्या वातावरणाची पुष्टी करा आणि हटवल्या जाणाऱ्या संसाधनांचे पुनरावलोकन करा. यामुळे Azure संसाधने हटवली जातात आणि डेटा नष्ट होऊ शकतो. या शिकण्याच्या कार्यप्रवाहासाठी पुष्टीकरणाची सूचना तशीच ठेवा. प्रक्रिया पूर्ण झाल्यावर तुम्हाला यासारखे आउटपुट दिसेल:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. पोर्टलमध्ये हटवल्याची खात्री करा आणि डिप्लॉयमेंटच्या व्याप्तीबाहेरील संसाधने आहेत का ते तपासा. खर्चाच्या अहवालांना आणि कोटा अद्यतनांना विलंब होऊ शकतो. तुम्ही स्पष्टपणे हटवले नाहीत, तर स्थानिक `.azure` कॉन्फिगरेशन कायम राहते.

1. `azd down --purge` समर्थित सॉफ्ट-डिलीट केलेली संसाधने कायमची हटवण्याची विनंतीही करते. पुनर्प्राप्ती आवश्यक नसल्यास आणि तुम्हाला डेटा-धारण/पर्ज-संरक्षण धोरणांची समज असल्यासच याचा वापर करा. यामुळे कोटा त्वरित मोकळा होईल याची हमी मिळत नाही.

1. साफसफाईची खात्री करण्यासाठी पुन्हा डिप्लॉय करू नका. नंतरचा हेतुपुरस्सर `azd up` उरलेल्या स्थानिक इनपुटचा वापर करून संसाधने पुन्हा तयार करू शकतो आणि पुन्हा शुल्क आकारले जाईल. मॉडेल अद्यतने सामान्यतः समर्थित प्रोव्हिजनिंग बदलांद्वारे केली जातात, पायाभूत सुविधा हटवून नाही.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->