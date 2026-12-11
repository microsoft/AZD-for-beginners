# ३. टेम्प्लेटको संरचना बुझ्नुहोस्

> [!TIP]
> **यो मोड्युलको अन्त्यसम्ममा, तपाईंले यी काम गर्न सक्नुहुनेछ:**

    - [ ] Use GitHub Copilot and optional MCP tools for Azure documentation and read-only exploration
    - [ ] Identify the template's application, infrastructure, configuration, and test entry points
    - [ ] Verify generated explanations against actual repository files
    - [ ] **Lab 3:** Trace one request and one configuration input through the project

---

## १. GitHub Copilot सक्रिय गर्नुहोस्

VS Code मा प्रारम्भिक सेटअप गरिएको AI नमुना खोल्नुहोस् र [GitHub Copilot](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) सक्षम गर्नुहोस्। योग्य योजना भएको खाताबाट साइन इन गर्नुहोस्; प्रयोगको सीमा फरक हुन सक्छ। परिवर्तनहरू अधिकृत गर्नुअघि Copilot लाई रिपोजिटरीबारे व्याख्या गर्न भन्नुहोस्।

### वैकल्पिक MCP सर्भरहरू

यी सेवाहरूले थप उपकरणहरू उपलब्ध गराउन सक्छन्:

- [Azure MCP Server](https://learn.microsoft.com/azure/developer/azure-mcp-server/overview)
- [Microsoft Learn MCP Server](https://learn.microsoft.com/training/support/mcp)

VS Code मा, [MCP configuration guidance](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) समीक्षा गर्नुहोस् र आवश्यक परे `.vscode/mcp.json` सिर्जना गर्नुहोस्:

```json
{
  "servers": {
    "Azure MCP Server": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@azure/mcp@latest", "server", "start"]
    },
    "microsoft.docs.mcp": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

`npx` कमान्डका लागि समर्थित Node.js/npm स्थापना आवश्यक हुन्छ र यसले कार्यान्वयनयोग्य कोड डाउनलोड गर्छ। प्याकेज समीक्षा गर्नुहोस् र पुनरुत्पादनयोग्य टोली सेटअपका लागि स्वीकृत संस्करण पिन गर्नुहोस्। VS Code का MCP नियन्त्रणहरू प्रयोग गरेर सर्भरहरू सुरु गर्नुहोस् र तिनमा उपलब्ध उपकरणहरू जाँच्नुहोस्; संस्करणअनुसार नामहरू परिवर्तन हुन सक्छन्।

**प्रमाणीकरण छुट्टै हुन्छ।** AZD का लागि `azd auth login` प्रयोग गर्नुहोस्। Azure MCP का उपकरणहरूका लागि यसको दस्तावेजीकृत प्रमाणीकरण प्रक्रिया पालना गर्नुहोस्; AZD मा लगइन गरेकै भरमा MCP सत्र स्थापना हुँदैन। कुनै अभ्यास वा हुकले Azure CLI चलाउँदा `az login` छुट्टै प्रयोग गर्नुहोस्।

पढ्ने-मात्रका प्रम्प्टहरू प्रयास गर्नुहोस्:

1. “Azure Developer CLI को कन्फिगरेसनसम्बन्धी दस्तावेज खोज्न Microsoft Learn MCP प्रयोग गर्नुहोस्।”
2. “यस रिपोजिटरीको `azure.yaml` व्याख्या गर्नुहोस्; प्रत्येक हुक लागू गर्ने फाइलहरूको सन्दर्भ दिनुहोस्।”
3. “उपलब्ध Azure MCP उपकरणहरू प्रयोग गरेर, कुनै कुरा परिवर्तन नगरी मेरा डिप्लोय गरिएका स्रोतहरू सूचीबद्ध गर्नुहोस्।”

चयन गरिएको टेनेन्ट/सब्स्क्रिप्सन र प्रस्तावित प्रत्येक उपकरण आह्वान जाँच्नुहोस्। संरचना बुझ्नकै लागि स्रोतहरू सिर्जना गर्ने, मेटाउने वा पहुँच परिवर्तन गर्ने काम स्वीकृत नगर्नुहोस्।

## २. संरचना बुझ्नुहोस्

यो नमुनाले Azure Container Apps मा Python FastAPI ब्याकएन्ड र React/TypeScript फ्रन्टएन्ड होस्ट गर्छ। ब्याकएन्डले Microsoft Foundry परियोजनामा रहेको एजेन्टसँग सञ्चार गर्छ। पुनःप्राप्ति र अवलोकनीयता सक्षम गरिएका टेम्प्लेट सुविधाहरू र सफल सेटअपमा निर्भर हुन्छन्; अनुप्रयोग डिप्लोय भयो भन्दैमा यी उपलब्ध हुन्छन् भन्ने ग्यारेन्टी हुँदैन।

![उदाहरणात्मक संरचना](../../../../../translated_images/ne/architecture.8cec470ec15c65c7.webp)

यो रेखाचित्रलाई [हालको upstream डिप्लोयमेन्ट मार्गदर्शिका](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deployment.md) र तपाईंका वास्तविक स्रोतहरूसँग तुलना गर्नुहोस्। कन्फिगर गरिएको मोडेल डिप्लोयमेन्ट, एजेन्टका उपकरणहरू, व्यवस्थित पहिचान, भूमिका असाइनमेन्टहरू, र वैकल्पिक AI Search/Application Insights स्रोतहरू जाँच्नुहोस्।

**अभ्यास:** Copilot लाई फाइल र फङ्सनका सन्दर्भसहित, फ्रन्टएन्डबाट API हुँदै Foundry सम्म च्याट अनुरोधको प्रवाह पत्ता लगाउन भन्नुहोस्। ती सन्दर्भहरू खोल्नुहोस् र व्याख्या सही छ कि जाँच्नुहोस्। रेखाचित्रका आधारमा मात्र लागू गरिएको प्रमाणीकरण, रुटिङ वा प्राधिकरण छ भन्ने निष्कर्ष ननिकाल्नुहोस्।

## ३. रिपोजिटरीको संरचना

तलका चयन गरिएका पथहरू २०२६ नोभेम्बर ४ मा नमुनासँग मिलाएर जाँचिएका थिए। तपाईंको प्रारम्भिक रूपमा सेटअप गरिएको संशोधन नै आधिकारिक स्रोत हो:

```text
get-started-with-ai-agents/
  azure.yaml
  docker-compose.yaml
  requirements-dev.txt
  .devcontainer/
  infra/
    main.bicep
    main.parameters.json
    api.bicep
    core/
  src/
    Dockerfile
    pyproject.toml
    requirements.txt
    api/
      main.py
      routes.py
      search_index_manager.py
    frontend/
      package.json
      src/
    files/
  scripts/
    validate_env_vars.sh
    validate_env_vars.ps1
    postdeploy.sh
    postdeploy.ps1
  tests/
    test_evaluation.py
    test_red_teaming.py
  docs/
    deployment.md
    deploy_customization.md
    ai_search.md
    observability.md
    local_development.md
    troubleshooting.md
```

### पूर्वाधार र कन्फिगरेसन

`infra/main.bicep` ले स्रोतहरूको सञ्चालन संयोजन गर्छ; `main.parameters.json` ले टेम्प्लेट इनपुटहरूलाई AZD वातावरणका मानहरूसँग जोड्छ। `azure.yaml` ले अनुप्रयोग सेवा र जीवनचक्र हुकहरू चयन गर्छ। `USE_AZURE_AI_SEARCH_SERVICE` जस्तो इनपुटलाई यी फाइलहरूमा पछ्याएर वास्तवमा के परिवर्तन हुन्छ पत्ता लगाउनुहोस्।

### अनुप्रयोग र पहिचान

`src/api/` र `src/frontend/` सँगसँगै पढ्नुहोस्। एजेन्ट कहाँ सिर्जना वा प्राप्त गरिन्छ, निर्देशन/उपकरणहरू कहाँ कन्फिगर गरिन्छन्, र प्रत्येक Azure कलले कुन पहिचान प्रयोग गर्छ पत्ता लगाउनुहोस्। `src/files/` अन्तर्गतका नमुना फाइलहरू प्रदर्शनका लागि दिइएका डेटा हुन्, उत्पादन सूची वा प्राधिकरण मोडेल होइनन्।

### परीक्षण र अवलोकनीयता

हालका मूल्याङ्कन र रेड-टिमिङका प्रवेश बिन्दुहरू `tests/` अन्तर्गत छन्; पुराना `evals/` र `airedteaming/` डाइरेक्टरी सन्दर्भहरू यो नमुनाका लागि अप्रचलित छन्। क्लाउड परीक्षण चलाउनुअघि आवश्यक पूर्वसर्त र लागतबारे `docs/observability.md` पढ्नुहोस्। यी Python परीक्षणहरू वैकल्पिक `azure.ai.evaluations` AZD एक्स्टेन्सनभन्दा अलग छन्।

## ४. आफ्ना निष्कर्षहरू प्रमाणित गर्नुहोस्

- एउटा नमुना प्रश्नका लागि API रुट, एजेन्टसँगको अन्तर्क्रिया र पुनःप्राप्ति कोड पहिचान गर्नुहोस्।
- Foundry मा कुन पहिचानले पहुँच गर्छ र यसको एन्डपोइन्ट कुन कन्फिगरेसनले चयन गर्छ व्याख्या गर्नुहोस्।
- वास्तविक pre-up र post-deploy स्क्रिप्टहरू र तिनको त्रुटि-ह्यान्डलिङ व्यवहार पत्ता लगाउनुहोस्।
- तपाईंको डिप्लोयमेन्टमा नभएका कुनै पनि निर्भरता वा वैकल्पिक सुविधाहरू सूचीबद्ध गर्नुहोस्।

[टेम्प्लेट कन्फिगर गर्नुहोस्](4-Configure-AI-Template.md) मा जानुहोस्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->