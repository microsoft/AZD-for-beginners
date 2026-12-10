# 6. మౌలిక సదుపాయాల తొలగింపు

> [!TIP]
> **ఈ మాడ్యూల్ ముగిసే సమయానికి మీరు చేయగలిగేది:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## అదనపు అభ్యాసాలు

ప్రాజెక్ట్‌ను తొలగించే ముందు, స్వేచ్ఛగా అన్వేషించడానికి కొన్ని నిమిషాలు కేటాయించండి.

> [!NOTE]
> **ఈ అన్వేషణ ప్రశ్నలను ప్రయత్నించండి**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## మౌలిక సదుపాయాలను తొలగించండి

> [!WARNING]
> **మీరు GA హోస్ట్ చేసిన ఏజెంట్ అభ్యాసాన్ని కూడా పూర్తి చేసి ఉంటే**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. మౌలిక సదుపాయాలను తొలగించడం చాలా సులభం:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. ఎంచుకున్న ఎన్విరాన్‌మెంట్‌ను నిర్ధారించి, తొలగించాల్సిన వనరులను పరిశీలించండి. ఇది Azure వనరులను తొలగించడంతో పాటు డేటాను నాశనం చేయవచ్చు. ఈ అభ్యాస ప్రక్రియ కోసం నిర్ధారణ ప్రాంప్ట్‌ను అలాగే ఉంచండి. పూర్తయిన తర్వాత, మీకు ఇలాంటి అవుట్‌పుట్ కనిపిస్తుంది:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. పోర్టల్‌లో తొలగింపును నిర్ధారించి, డిప్లాయ్‌మెంట్ పరిధికి వెలుపల ఉన్న వనరుల కోసం తనిఖీ చేయండి. ఖర్చు నివేదికలు, కోటా నవీకరణలు ఆలస్యంగా రావచ్చు. స్థానిక `.azure` కాన్ఫిగరేషన్‌ను మీరు స్పష్టంగా తొలగించకపోతే అది అలాగే ఉంటుంది.

1. `azd down --purge` మద్దతు ఉన్న సాఫ్ట్-డిలీట్ చేయబడిన వనరులను శాశ్వతంగా తొలగించమని అదనంగా అభ్యర్థిస్తుంది. రికవరీ అవసరం లేనప్పుడు, నిల్వ వ్యవధి మరియు/పర్జ్-ప్రొటెక్షన్ విధానాలను అర్థం చేసుకున్నప్పుడు మాత్రమే దీన్ని ఉపయోగించండి. కోటా వెంటనే విడుదలవుతుందని ఇది హామీ ఇవ్వదు.

1. శుభ్రపరిచినట్లు నిర్ధారించుకోవడం కోసమే మళ్లీ డిప్లాయ్ చేయవద్దు. తర్వాత ఉద్దేశపూర్వకంగా `azd up` మిగిలిన స్థానిక ఇన్‌పుట్‌లను ఉపయోగించి వనరులను మళ్లీ సృష్టించవచ్చు, దాంతో మళ్లీ ఖర్చులు వస్తాయి. మోడల్ నవీకరణలు సాధారణంగా తొలగింపుతో కాకుండా, మద్దతు ఉన్న ప్రొవిజనింగ్ మార్పులతో చేయాలి.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->