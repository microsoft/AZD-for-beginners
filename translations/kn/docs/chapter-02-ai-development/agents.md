# Azure Developer CLI ಜೊತೆಗಿನ AI ಏಜೆಂಟ್‌ಗಳು

**ಅಧ್ಯಾಯ ಸಂಚರಣೆ:**
- **📚 ಕೋರ್ಸ್ ಮುಖಪುಟ**: [ಆರಂಭಿಕರಿಗಾಗಿ AZD](../../README.md)
- **📖 ಪ್ರಸ್ತುತ ಅಧ್ಯಾಯ**: ಅಧ್ಯಾಯ 2 - AI-ಮೊದಲ ಅಭಿವೃದ್ಧಿ
- **⬅️ ಹಿಂದಿನದು**: [Microsoft Foundry ಏಕೀಕರಣ](microsoft-foundry-integration.md)
- **➡️ ಮುಂದಿನದು**: [AI ಮಾದರಿ ನಿಯೋಜನೆ](ai-model-deployment.md)
- **🚀 ಮುಂದುವರಿದ**: [ಬಹು-ಏಜೆಂಟ್ ಪರಿಹಾರಗಳು](../../examples/retail-scenario.md)

---

## ಪರಿಚಯ

AI ಏಜೆಂಟ್‌ಗಳು ತಮ್ಮ ಪರಿಸರವನ್ನು ಗ್ರಹಿಸಿ, ನಿರ್ಧಾರಗಳನ್ನು ತೆಗೆದುಕೊಂಡು, ನಿರ್ದಿಷ್ಟ ಗುರಿಗಳನ್ನು ಸಾಧಿಸಲು ಕ್ರಮ ಕೈಗೊಳ್ಳಬಲ್ಲ ಸ್ವಾಯತ್ತ ಪ್ರೋಗ್ರಾಂಗಳಾಗಿವೆ. ಪ್ರಾಂಪ್ಟ್‌ಗಳಿಗೆ ಪ್ರತಿಕ್ರಿಯಿಸುವ ಸರಳ ಚಾಟ್‌ಬಾಟ್‌ಗಳಿಗಿಂತ ಭಿನ್ನವಾಗಿ, ಏಜೆಂಟ್‌ಗಳು:

- **ಪರಿಕರಗಳನ್ನು ಬಳಸಬಹುದು** - APIಗಳನ್ನು ಕರೆಯಬಹುದು, ಡೇಟಾಬೇಸ್‌ಗಳಲ್ಲಿ ಹುಡುಕಬಹುದು, ಕೋಡ್ ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದು
- **ಯೋಜಿಸಬಹುದು ಮತ್ತು ತರ್ಕಿಸಬಹುದು** - ಸಂಕೀರ್ಣ ಕಾರ್ಯಗಳನ್ನು ಹಂತಗಳಾಗಿ ವಿಭಜಿಸಬಹುದು
- **ಸಂದರ್ಭದಿಂದ ಕಲಿಯಬಹುದು** - ಸ್ಮರಣೆಯನ್ನು ಉಳಿಸಿಕೊಳ್ಳಬಹುದು ಮತ್ತು ನಡವಳಿಕೆಯನ್ನು ಹೊಂದಿಸಿಕೊಳ್ಳಬಹುದು
- **ಸಹಕರಿಸಬಹುದು** - ಇತರ ಏಜೆಂಟ್‌ಗಳೊಂದಿಗೆ ಕೆಲಸ ಮಾಡಬಹುದು (ಬಹು-ಏಜೆಂಟ್ ವ್ಯವಸ್ಥೆಗಳು)

Azure Developer CLI ಬಳಸಿ AI ಏಜೆಂಟ್‌ಗಳನ್ನು Azureಗೆ ನಿಯೋಜಿಸುವ ವಿಧಾನವನ್ನು ಈ ಮಾರ್ಗದರ್ಶಿ ತೋರಿಸುತ್ತದೆ (azd).

ಸಂಭಾಷಣೆಯ ಸಂದರ್ಭವನ್ನು ಬಳಸುವುದು ಮಾದರಿ ತರಬೇತಿಯಲ್ಲ: ನಿರಂತರ ಸ್ಮರಣೆ, ಪ್ರವೇಶ ನಿಯಂತ್ರಣ ಮತ್ತು ಡೇಟಾ ಉಳಿಕೆ ಅವಧಿಯನ್ನು/ಅಪ್ಲಿಕೇಶನ್ ಕಾನ್ಫಿಗರ್ ಮಾಡಬೇಕು.

> **Foundry GA ನವೀಕರಣ (2026-11-09):** ಸಾಮಾನ್ಯ ಲಭ್ಯತೆಯಲ್ಲಿರುವ `microsoft.foundry` 1.0 ಬಂಡಲ್ ಅನ್ನು `azd >= 1.37.0`ನೊಂದಿಗೆ ಸ್ಥಾಪಿಸಿ. ಮೌಲ್ಯಮಾಪನಗಳನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಸ್ಥಾಪಿಸಲಾಗುತ್ತದೆ; ಐಚ್ಛಿಕ ಪೂರ್ವವೀಕ್ಷಣೆ ವೈಶಿಷ್ಟ್ಯಗಳು ಮತ್ತು ಕೆಳಗಿನ ಕ್ಲಾಸಿಕ್ SDK ಭಾಗವನ್ನು ಬಂಡಲ್ ಪ್ರಕಟಣೆಯು GAಗೆ ಉತ್ತೇಜಿಸುವುದಿಲ್ಲ. ಈ ಮಾರ್ಗದರ್ಶನವು [GA ಪ್ರಕಟಣೆ](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/) ಮತ್ತು ದಸ್ತಾವೇಜನ್ನು ಆಧರಿಸಿದೆ; ನೇರ Azure ನಿಯೋಜನೆಯನ್ನು ಆಧರಿಸಿಲ್ಲ.

## ಕಲಿಕೆಯ ಗುರಿಗಳು

ಈ ಮಾರ್ಗದರ್ಶಿಯನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನೀವು:
- AI ಏಜೆಂಟ್‌ಗಳೇನು ಮತ್ತು ಅವು ಚಾಟ್‌ಬಾಟ್‌ಗಳಿಂದ ಹೇಗೆ ಭಿನ್ನವಾಗಿವೆ ಎಂಬುದನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವಿರಿ
- AZD ಬಳಸಿ ಪೂರ್ವನಿರ್ಮಿತ AI ಏಜೆಂಟ್ ಟೆಂಪ್ಲೇಟ್‌ಗಳನ್ನು ನಿಯೋಜಿಸುವಿರಿ
- ಕಸ್ಟಮ್ ಏಜೆಂಟ್‌ಗಳಿಗಾಗಿ Foundry Agents ಅನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡುವಿರಿ
- ಮೂಲಭೂತ ಏಜೆಂಟ್ ವಿನ್ಯಾಸಗಳನ್ನು ಅಳವಡಿಸುವಿರಿ (ಪರಿಕರಗಳ ಬಳಕೆ, RAG, ಬಹು-ಏಜೆಂಟ್)
- ನಿಯೋಜಿತ ಏಜೆಂಟ್‌ಗಳನ್ನು ಮೇಲ್ವಿಚಾರಣೆ ಮಾಡಿ ಡೀಬಗ್ ಮಾಡುವಿರಿ

## ಕಲಿಕೆಯ ಫಲಿತಾಂಶಗಳು

ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನೀವು ಇವುಗಳನ್ನು ಮಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ:
- ಒಂದೇ ಆಜ್ಞೆಯೊಂದಿಗೆ AI ಏಜೆಂಟ್ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು Azureಗೆ ನಿಯೋಜಿಸುವುದು
- ಏಜೆಂಟ್ ಪರಿಕರಗಳು ಮತ್ತು ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡುವುದು
- ಪುನಃಪ್ರಾಪ್ತಿ-ವರ್ಧಿತ ಉತ್ಪಾದನೆಯನ್ನು ಅಳವಡಿಸುವುದು (RAG) ಏಜೆಂಟ್‌ಗಳೊಂದಿಗೆ
- ಸಂಕೀರ್ಣ ಕಾರ್ಯಪ್ರವಾಹಗಳಿಗಾಗಿ ಬಹು-ಏಜೆಂಟ್ ವಾಸ್ತುಶಿಲ್ಪಗಳನ್ನು ವಿನ್ಯಾಸಗೊಳಿಸುವುದು
- ಸಾಮಾನ್ಯ ಏಜೆಂಟ್ ನಿಯೋಜನೆ ಸಮಸ್ಯೆಗಳನ್ನು ಪರಿಹರಿಸುವುದು

---

## 🤖 ಚಾಟ್‌ಬಾಟ್‌ಗಿಂತ ಏಜೆಂಟ್ ಹೇಗೆ ಭಿನ್ನ?

| ವೈಶಿಷ್ಟ್ಯ | ಚಾಟ್‌ಬಾಟ್ | AI ಏಜೆಂಟ್ |
|---------|---------|----------|
| **ನಡವಳಿಕೆ** | ಪ್ರಾಂಪ್ಟ್‌ಗಳಿಗೆ ಪ್ರತಿಕ್ರಿಯಿಸುತ್ತದೆ | ಸ್ವಾಯತ್ತವಾಗಿ ಕ್ರಮಗಳನ್ನು ಕೈಗೊಳ್ಳುತ್ತದೆ |
| **ಪರಿಕರಗಳು** | ಪುನಃಪ್ರಾಪ್ತಿ ಅಥವಾ ಪರಿಕರಗಳನ್ನು ಬಳಸಬಹುದು | ಸಾಮಾನ್ಯವಾಗಿ ಗುರಿ-ಆಧಾರಿತ ಚಕ್ರದಲ್ಲಿ ಪರಿಕರಗಳನ್ನು ಬಳಸುತ್ತದೆ |
| **ಸ್ಮರಣೆ** | ಅಪ್ಲಿಕೇಶನ್‌ನ ಮೇಲೆ ಅವಲಂಬಿತ | ಸ್ಪಷ್ಟವಾಗಿ ಅಳವಡಿಸಿದಾಗ ಮಾತ್ರ ನಿರಂತರ ಸ್ಮರಣೆ |
| **ಯೋಜನೆ** | ಒಂದೇ ಪ್ರತಿಕ್ರಿಯೆ | ಬಹು-ಹಂತದ ತರ್ಕ |
| **ಸಹಯೋಗ** | ಒಂದೇ ಘಟಕ | ಇತರ ಏಜೆಂಟ್‌ಗಳೊಂದಿಗೆ ಕೆಲಸ ಮಾಡಬಹುದು |

### ಸರಳ ಹೋಲಿಕೆ

- **ಚಾಟ್‌ಬಾಟ್** = ಮಾಹಿತಿ ಮೇಜಿನಲ್ಲಿ ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಿಸುವ ಸಹಾಯಕ ವ್ಯಕ್ತಿ
- **AI ಏಜೆಂಟ್** = ನಿಮಗಾಗಿ ಕರೆಗಳನ್ನು ಮಾಡಿ, ಸಮಯ ನಿಗದಿಪಡಿಸಿ, ಕಾರ್ಯಗಳನ್ನು ಪೂರ್ಣಗೊಳಿಸಬಲ್ಲ ವೈಯಕ್ತಿಕ ಸಹಾಯಕ

---

## 🚀 ತ್ವರಿತ ಪ್ರಾರಂಭ: ನಿಮ್ಮ ಮೊದಲ ಏಜೆಂಟ್ ಅನ್ನು ನಿಯೋಜಿಸಿ

ಒಂದು ಆಯ್ಕೆಯನ್ನು **ಹೊಸ ಖಾಲಿ ಕಾರ್ಯನಿರ್ವಹಣಾ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ**. ಕೊನೆಯಲ್ಲಿರುವ `.` ಅಲ್ಲಿ ಆರಂಭಿಸುತ್ತದೆ; ಸ್ಪಷ್ಟ ಗಮ್ಯಸ್ಥಾನ ನೀಡದಿದ್ದರೆ, ಪ್ರಸ್ತುತ AZD ಟೆಂಪ್ಲೇಟ್ ಹೆಸರಿನ ಉಪಡೈರೆಕ್ಟರಿಯನ್ನು ರಚಿಸಬಹುದು, ಮತ್ತು ನಿಮ್ಮ ಶೆಲ್‌ನ ಡೈರೆಕ್ಟರಿಯನ್ನು ಬದಲಿಸುವುದಿಲ್ಲ. ಪ್ರತ್ಯೇಕ ಟೆಂಪ್ಲೇಟ್‌ಗಳ/ಪರಿಸರಗಳನ್ನು ಪ್ರತ್ಯೇಕ ಡೈರೆಕ್ಟರಿಗಳಲ್ಲಿ ಇರಿಸಿ.

ಕೆಳಗಿನ ಸಮಯದ/ವೆಚ್ಚದ ಶ್ರೇಣಿಗಳು ಕೇವಲ ಉದಾಹರಣೆಗೆ; ಪರಿಶೀಲಿಸಲಾದ ದರಗಳಲ್ಲ. ನಿಯೋಜನೆಗೂ ಮೊದಲು ಪ್ರತಿ ಮಾದರಿಯ ಪ್ರಸ್ತುತ ಪೂರ್ವಾಪೇಕ್ಷೆಗಳು, ಬೆಲೆ, ಮಾದರಿ ಕೋಟಾ ಮತ್ತು ಐಚ್ಛಿಕ ಸೇವೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.

### ಆಯ್ಕೆ 1: Foundry Agents ಟೆಂಪ್ಲೇಟ್ (ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ)

```bash
# Initialize the AI agents template
azd init --template get-started-with-ai-agents .

# Deploy to Azure
azd up
```

**ಏನು ನಿಯೋಜನೆಯಾಗುತ್ತದೆ:** ಮಾದರಿಯ ಪ್ರಸ್ತುತ ಮೂಲಸೌಕರ್ಯ ಮತ್ತು ಆಯ್ಕೆ ಮಾಡಿದ ಆಯ್ಕೆಗಳು ಮಾದರಿ, ಪರಿಕರಗಳು, ಹೋಸ್ಟಿಂಗ್ ಹಾಗೂ ಮೇಲ್ವಿಚಾರಣಾ ಸಂಪನ್ಮೂಲಗಳನ್ನು ನಿರ್ಧರಿಸುತ್ತವೆ. ಒದಗಿಸುವ ಮೊದಲು ಅದರ README ಮತ್ತು `infra/` ಪರಿಶೀಲಿಸಿ; ಪ್ರತಿಯೊಂದು ಏಜೆಂಟ್ ಟೆಂಪ್ಲೇಟ್‌ನಲ್ಲೂ Search ಅಥವಾ ವೆಬ್ ಇಂಟರ್‌ಫೇಸ್ ಇರುತ್ತದೆಂದು ಊಹಿಸಬೇಡಿ.

**ಸಮಯ:** ~15-20 ನಿಮಿಷಗಳು
**ವೆಚ್ಚ:** ~$100-150/ತಿಂಗಳು (ಅಭಿವೃದ್ಧಿ)

### ಆಯ್ಕೆ 2: Prompty ಜೊತೆಗಿನ ಸೃಜನಾತ್ಮಕ ಬರವಣಿಗೆ ಏಜೆಂಟ್‌ಗಳು

```bash
# Initialize the Prompty-based agent template
azd init --template https://github.com/Azure-Samples/contoso-creative-writer .

# Deploy to Azure
azd up
```

**ಏನು ನಿಯೋಜನೆಯಾಗುತ್ತದೆ:** FastAPI/Azure OpenAI, Bing Grounding ಮತ್ತು Azure AI Search ಬಳಸುವ Prompty ಬಹು-ಏಜೆಂಟ್ ಬರವಣಿಗೆ ಮಾದರಿ. ಹಿಂದಿನ `agent-openai-python-prompty` ರೆಪೊಸಿಟರಿ ಈಗ ಇಲ್ಲಿಗೆ ಮರುನಿರ್ದೇಶಿಸುತ್ತದೆ; ಇದು ಕನಿಷ್ಠ Azure Functions ಹವಾಮಾನ-ಏಜೆಂಟ್ ಟೆಂಪ್ಲೇಟ್ ಅಲ್ಲ. ಹೋಸ್ಟಿಂಗ್, ಮಾದರಿ ಕೋಟಾ ಮತ್ತು Bing Grounding ಪೂರ್ವಾಪೇಕ್ಷೆಗಳಿಗಾಗಿ ಅದರ ಪ್ರಸ್ತುತ README ಅನುಸರಿಸಿ.

**ಸಮಯ:** ~10-15 ನಿಮಿಷಗಳು
**ವೆಚ್ಚ:** ~$50-100/ತಿಂಗಳು (ಅಭಿವೃದ್ಧಿ)

### ಆಯ್ಕೆ 3: RAG ಚಾಟ್ ಏಜೆಂಟ್

```bash
# Initialize RAG chat template
azd init --template azure-search-openai-demo .

# Deploy to Azure
azd up
```

**ಏನು ನಿಯೋಜನೆಯಾಗುತ್ತದೆ:**
- ✅ Microsoft Foundry Models
- ✅ ಮಾದರಿ ಡೇಟಾದೊಂದಿಗೆ Azure AI Search
- ✅ ಡಾಕ್ಯುಮೆಂಟ್ ಸಂಸ್ಕರಣಾ ಪೈಪ್‌ಲೈನ್
- ✅ ಉಲ್ಲೇಖಗಳಿರುವ ಚಾಟ್ ಇಂಟರ್‌ಫೇಸ್

**ಸಮಯ:** ~15-25 ನಿಮಿಷಗಳು
**ವೆಚ್ಚ:** ~$80-150/ತಿಂಗಳು (ಅಭಿವೃದ್ಧಿ)

### ಆಯ್ಕೆ 4: GA Foundry ಬಂಡಲ್‌ನೊಂದಿಗೆ ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್

ಮೂಲಭೂತ Python Agent Framework Responses API ಮಾದರಿಗಾಗಿ [ಸಂಪೂರ್ಣ ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಮಾರ್ಗದರ್ಶಿ](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) ಬಳಸಿ. ಈ ಕೋಡ್-ನಿಯೋಜನಾ ಮಾರ್ಗಕ್ಕೆ Python 3.13+, ಪ್ರಸ್ತುತ uv, Foundry ಅನುಮತಿಗಳು ಮತ್ತು ಪ್ರಾದೇಶಿಕ ಮಾದರಿ ಕೋಟಾ ಅಗತ್ಯ. Azure CLI ರುಜುವಾತುಗಳನ್ನು ಬಳಸುವಾಗ ಸ್ಥಳೀಯ SDK ಕರೆಗಳಿಗೆ ಪ್ರತ್ಯೇಕವಾಗಿ ದೃಢೀಕರಿಸಿ.

```bash
azd auth login
azd ext install microsoft.foundry
```

ಖಾಲಿ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ ಮಾದರಿಯನ್ನು ಆರಂಭಿಸಿ:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

ಹೊಸ ಅಥವಾ ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಪ್ರಾಜೆಕ್ಟ್ ಆಯ್ಕೆಮಾಡಿ, `azure.yaml`ಅನ್ನು ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಚಲಾಯಿಸಿ `azd provision`. Agent Inspector ತೆರೆಯಲು `azd ai agent run` ಬಳಸಿ; ಅದೇ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿರುವ ಮತ್ತೊಂದು ಟರ್ಮಿನಲ್‌ನಿಂದ `azd ai agent invoke --local "Explain how this agent is hosted."`ಚಲಾಯಿಸಿ. ಸ್ಥಳೀಯವಾಗಿ ಪರಿಶೀಲಿಸಿದ ನಂತರ, ನಿಯೋಜಿತ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಹೋಲಿಸಲು `azd deploy` ಮತ್ತು `azd ai agent invoke "Explain how this agent is hosted."` ಬಳಸಿ. Foundry ಅಪ್‌ಲೋಡ್ ಮಾಡಿದ ಮೂಲವನ್ನು ದೂರದಿಂದಲೇ ನಿರ್ಮಿಸುತ್ತದೆ; ಸ್ಥಳೀಯ ಕಂಟೇನರ್ ನಿರ್ಮಾಣ ಅಗತ್ಯವಿಲ್ಲ.

**ಯಾವಾಗ ಬಳಸಬೇಕು `azd ai agent init` ಇದನ್ನು; `azd init --template`:**

| ವಿಧಾನ | ಅತ್ಯುತ್ತಮ ಬಳಕೆ | ಇದು ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ |
|----------|----------|------|
| `azd init --template` | ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಮಾದರಿ ಅಪ್ಲಿಕೇಶನ್‌ನಿಂದ ಪ್ರಾರಂಭಿಸುವುದು | ಕೋಡ್ + ಮೂಲಸೌಕರ್ಯವಿರುವ ಸಂಪೂರ್ಣ ಟೆಂಪ್ಲೇಟ್ ರೆಪೊವನ್ನು ಕ್ಲೋನ್ ಮಾಡುತ್ತದೆ |
| `azd ai agent init --template` | ಪ್ರಸ್ತುತ Foundry ಏಜೆಂಟ್ ಪ್ರಾಜೆಕ್ಟ್ ಅಳವಡಿಸಿಕೊಳ್ಳುವುದು | ಒಂದು `azure.yaml` ಪ್ರಾಜೆಕ್ಟ್ ಡಾಕ್ಯುಮೆಂಟ್ ಮತ್ತು ಅದರ ವ್ಯಾಖ್ಯಾನಗಳನ್ನು ಬಳಸುತ್ತದೆ |

> **ಸಲಹೆ:** ಆಯ್ಕೆಗಳು 1-3 ಸಂಪೂರ್ಣ ಅಪ್ಲಿಕೇಶನ್ ಟೆಂಪ್ಲೇಟ್‌ಗಳಿಂದ ಆರಂಭವಾಗುತ್ತವೆ; ಆಯ್ಕೆ 4 GA ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಕಾರ್ಯಪ್ರವಾಹವನ್ನು ಕಲಿಸುತ್ತದೆ. ಈ ಆರಂಭಿಕ ಆಜ್ಞೆಗಳಲ್ಲಿ ಯಾವುದೂ ಹಳೆಯ ಏಜೆಂಟ್ ಮ್ಯಾನಿಫೆಸ್ಟ್‌ಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಸ್ಥಳಾಂತರಿಸುವುದಿಲ್ಲ. ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಪ್ರಾಜೆಕ್ಟ್‌ಗೆ ನೇರ ಏಜೆಂಟ್ ವ್ಯಾಖ್ಯಾನವನ್ನು ಸೇರಿಸಲು, ನೋಡಿ [ಆರಂಭಿಕರಣ ಮತ್ತು ಸ್ಥಳಾಂತರ ಮಾರ್ಗದರ್ಶನ](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

ಸ್ಥಾಪಿಸಿ `azure.ai.evaluations` ಪರೀಕ್ಷಾ ಡೇಟಾವನ್ನು ರಚಿಸಿ ಪರಿಶೀಲಿಸಲು ಪ್ರತ್ಯೇಕವಾಗಿ/ರೂಬ್ರಿಕ್‌ಗಳನ್ನು ರಚಿಸಿ, ಮೌಲ್ಯಮಾಪನವನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ ಮತ್ತು ಅದನ್ನು ಬಳಸಿ ಚಲಾಯಿಸಿ `azd ai eval`. ಹೊಂದಾಣಿಕೆಯ ಮೌಲ್ಯಮಾಪನವನ್ನು ಆಪ್ಟಿಮೈಸೇಶನ್ ಮರುಬಳಕೆ ಮಾಡಬಹುದು; ಅಭ್ಯರ್ಥಿಯನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ನಿಯೋಜಿಸುವ ಮೊದಲು ಪರಿಶೀಲಿಸಿ. ಅನುಸರಿಸಿ [ಮೌಲ್ಯಮಾಪನ ಕಾರ್ಯಪ್ರವಾಹ](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) ಮತ್ತು [ಆಪ್ಟಿಮೈಸೇಶನ್ ಸ್ಥಳಾಂತರ](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration) ಹಳೆಯ ಉದಾಹರಣೆಗಳನ್ನು ಮರುಬಳಕೆ ಮಾಡುವ ಮೊದಲು. ಸ್ವಚ್ಛಗೊಳಿಸಲು, ಮರುಬಳಸಿದ Foundry ಪ್ರಾಜೆಕ್ಟ್‌ನ ಸಂಪನ್ಮೂಲಗಳು `azd down`ನಂತರವೂ ಉಳಿಯುತ್ತವೆ; ಹೊಸದಾಗಿ ರಚಿಸಿದ ಪ್ರಾಜೆಕ್ಟ್‌ನ ಸಂಪನ್ಮೂಲ ಗುಂಪು ಅಳಿಸಲ್ಪಡುತ್ತದೆ. ನೋಡಿ [ಮಾರ್ಗದರ್ಶಿಯ ಸ್ವಚ್ಛಗೊಳಿಸುವ ಸೂಚನೆಗಳು](microsoft-foundry-integration.md#7-clean-up-deliberately).

---

## 🏗️ ಏಜೆಂಟ್ ವಾಸ್ತುಶಿಲ್ಪ ಮಾದರಿಗಳು

### ಮಾದರಿ 1: ಪರಿಕರಗಳಿರುವ ಏಕೈಕ ಏಜೆಂಟ್

ಅತ್ಯಂತ ಸರಳ ಏಜೆಂಟ್ ಮಾದರಿ - ಹಲವು ಪರಿಕರಗಳನ್ನು ಬಳಸಬಲ್ಲ ಒಂದು ಏಜೆಂಟ್.

```mermaid
graph TD
    UI[User Interface] --> Agent[AI Agent<br/>gpt-4.1]
    Agent --> Search[Search Tool]
    Agent --> Database[Database Tool]
    Agent --> API[API Tool]
```

**ಇದಕ್ಕೆ ಸೂಕ್ತ:**
- ಗ್ರಾಹಕ ಬೆಂಬಲ ಬಾಟ್‌ಗಳು
- ಸಂಶೋಧನಾ ಸಹಾಯಕರು
- ಡೇಟಾ ವಿಶ್ಲೇಷಣಾ ಏಜೆಂಟ್‌ಗಳು

**ಸಂಬಂಧಿತ ಅಪ್ಲಿಕೇಶನ್ ಮಾದರಿ:** `azure-search-openai-demo` RAG ಅನ್ನು ತೋರಿಸುತ್ತದೆ; ಸಾಮಾನ್ಯ ಅನಿಯಂತ್ರಿತ-ಪರಿಕರ ಏಜೆಂಟ್ ಚಕ್ರವನ್ನಲ್ಲ.

### ಮಾದರಿ 2: RAG ಏಜೆಂಟ್ (ಪುನಃಪ್ರಾಪ್ತಿ-ವರ್ಧಿತ ಉತ್ಪಾದನೆ)

ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ರಚಿಸುವ ಮೊದಲು ಸಂಬಂಧಿತ ಡಾಕ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಮರಳಿ ಪಡೆಯುವ ಏಜೆಂಟ್.

```mermaid
graph TD
    Query[User Query] --> RAG[RAG Agent]
    RAG --> Vector[Vector Search]
    RAG --> LLM[LLM<br/>gpt-4.1]
    Vector -- Documents --> LLM
    LLM --> Response[Response with Citations]
```

**ಇದಕ್ಕೆ ಸೂಕ್ತ:**
- ಉದ್ಯಮ ಜ್ಞಾನ ಆಧಾರಗಳು
- ಡಾಕ್ಯುಮೆಂಟ್ ಪ್ರಶ್ನೋತ್ತರ ವ್ಯವಸ್ಥೆಗಳು
- ಅನುಸರಣೆ ಮತ್ತು ಕಾನೂನು ಸಂಶೋಧನೆ

**AZD ಟೆಂಪ್ಲೇಟ್:** `azure-search-openai-demo`

### ಮಾದರಿ 3: ಬಹು-ಏಜೆಂಟ್ ವ್ಯವಸ್ಥೆ

ಸಂಕೀರ್ಣ ಕಾರ್ಯಗಳಿಗಾಗಿ ಒಟ್ಟಿಗೆ ಕೆಲಸ ಮಾಡುವ ಹಲವು ವಿಶೇಷ ಪರಿಣತಿಯ ಏಜೆಂಟ್‌ಗಳು.

```mermaid
graph TD
    Orchestrator[Orchestrator Agent] --> Research[Research Agent<br/>gpt-4.1]
    Orchestrator --> Writer[Writer Agent<br/>gpt-4.1-mini]
    Orchestrator --> Reviewer[Reviewer Agent<br/>gpt-4.1]
```

**ಇದಕ್ಕೆ ಸೂಕ್ತ:**
- ಸಂಕೀರ್ಣ ವಿಷಯ ರಚನೆ
- ಬಹು-ಹಂತದ ಕಾರ್ಯಪ್ರವಾಹಗಳು
- ವಿಭಿನ್ನ ಪರಿಣತಿ ಅಗತ್ಯವಿರುವ ಕಾರ್ಯಗಳು

**ಇನ್ನಷ್ಟು ತಿಳಿಯಿರಿ:** [ಬಹು-ಏಜೆಂಟ್ ಸಮನ್ವಯ ಮಾದರಿಗಳು](../chapter-06-pre-deployment/coordination-patterns.md)

---

## ⚙️ ಏಜೆಂಟ್ ಪರಿಕರಗಳನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡುವುದು

ಪರಿಕರಗಳನ್ನು ಬಳಸಬಲ್ಲಾಗ ಏಜೆಂಟ್‌ಗಳು ಹೆಚ್ಚು ಶಕ್ತಿಶಾಲಿಯಾಗುತ್ತವೆ. ಸಾಮಾನ್ಯ ಪರಿಕರಗಳನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡುವ ವಿಧಾನ ಇಲ್ಲಿದೆ:

### Foundry Agents ನಲ್ಲಿ ಪರಿಕರ ಕಾನ್ಫಿಗರೇಶನ್

ಈ **ಕ್ಲಾಸಿಕ್ Agent Service SDK ಭಾಗ** ಇವುಗಳನ್ನು ಗುರಿಯಾಗಿರಿಸಿಕೊಂಡಿದೆ: `azure-ai-projects==1.0.0` ಮತ್ತು `azure-ai-agents==1.1.0` ಜೊತೆಗೆ `azure-identity`. ಇದು ಹೊಸ ಆವೃತ್ತಿ-ನಿರ್ದಿಷ್ಟ ಏಜೆಂಟ್‌ನ/Responses API ಅಲ್ಲ; ಪ್ರಸ್ತುತ ಕೆಲವು Foundry ಟೆಂಪ್ಲೇಟ್‌ಗಳು ಇದನ್ನು ಬಳಸುತ್ತವೆ. ಹಾಗೆಯೇ, ಇದು `azure.ai.agents` AZD ವಿಸ್ತರಣೆ (ಬೇರೆ ಪ್ಯಾಕೇಜ್)ಯನ್ನೂ ಅಲ್ಲ. ಹೊಂದಿಸಿ `PROJECT_ENDPOINT` ಕ್ಲಾಸಿಕ್ Foundry ಪ್ರಾಜೆಕ್ಟ್ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ಮತ್ತು `MODEL_DEPLOYMENT_NAME` ಅನ್ನು ಈಗಾಗಲೇ ಇರುವ ಬೆಂಬಲಿತ ಮಾದರಿ ನಿಯೋಜನೆಗೆ; ಸ್ಥಳೀಯವಾಗಿ `az login` ಬಳಸಿ ದೃಢೀಕರಿಸಿ ಮತ್ತು ಅಗತ್ಯ ಪ್ರಾಜೆಕ್ಟ್ ಅನುಮತಿಗಳನ್ನು ನೀಡಿ.

```python
# agent_config.py
import os
from azure.ai.projects import AIProjectClient
from azure.ai.agents.models import FunctionTool
from azure.identity import DefaultAzureCredential

def search_knowledge_base(query: str) -> str:
    """Search the demonstration knowledge base.

    :param query: Search text.
    :return: Matching demonstration information.
    """
    # Local fixture only, not a production search implementation.
    return "Demo policy: returns are accepted within 30 days."

project_client = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
search_tool = FunctionTool(functions={search_knowledge_base})
project_client.agents.enable_auto_function_calls(search_tool)
agent = project_client.agents.create_agent(
    model=os.environ["MODEL_DEPLOYMENT_NAME"],
    name="Support Agent",
    instructions="Use search_knowledge_base for policy questions. Label results as demo data.",
    tools=search_tool.definitions,
)
```

ಫಂಕ್ಷನ್ ಸ್ಕೀಮಾವನ್ನು ನೋಂದಾಯಿಸುವುದರಿಂದ ಸೇವೆಯಲ್ಲಿ Python ಕಾರ್ಯಗತಗೊಳ್ಳುವುದಿಲ್ಲ. ಈ SDKಯಲ್ಲಿ, `enable_auto_function_calls` ಜೊತೆಗೆ `agents.runs.create_and_process(...)` ನೋಂದಾಯಿತ ಕಾಲ್‌ಬ್ಯಾಕ್‌ಗಳನ್ನು ನಿಮ್ಮ ಕ್ಲೈಂಟ್ ಪ್ರಕ್ರಿಯೆಯಲ್ಲಿ ಚಲಾಯಿಸುತ್ತದೆ. ನೋಡಿ [ಬಿಡುಗಡೆಯಾದ SDK ಉದಾಹರಣೆ](https://github.com/Azure/azure-sdk-for-python/blob/azure-ai-agents_1.1.0/sdk/ai/azure-ai-agents/samples/agents_tools/sample_agents_auto_function_call.py). ಕೆಲಸ ಮುಗಿದಾಗ ಕ್ಲೈಂಟ್ ಅನ್ನು ಮುಚ್ಚಿ ಮತ್ತು ಪ್ರದರ್ಶನ ಏಜೆಂಟ್‌ಗಳು ಹಾಗೂ/ಥ್ರೆಡ್‌ಗಳನ್ನು ಅಳಿಸಿ.

### ಪರಿಸರ ಕಾನ್ಫಿಗರೇಶನ್

ಕೆಳಗಿನ ಹೆಸರುಗಳು **ಉದಾಹರಣೆಯ ಕಸ್ಟಮ್-ಟೆಂಪ್ಲೇಟ್ ಇನ್‌ಪುಟ್‌ಗಳಾಗಿವೆ**, ಅಂತರ್ನಿರ್ಮಿತ AZD ಸ್ವಿಚ್‌ಗಳಲ್ಲ. ಮೊದಲು ಪ್ರತಿಯೊಂದು ಮೌಲ್ಯವನ್ನೂ ಇವುಗಳ ಮೂಲಕ ಸಂಪರ್ಕಿಸಿ `infra/main.parameters.json`, ಮೂಲಸೌಕರ್ಯ ಮತ್ತು ಅಪ್ಲಿಕೇಶನ್ ಕೋಡ್. `azd env set` ಇದೊಂದರಿಂದ ಮಾತ್ರ ಏಜೆಂಟ್‌ನ ಪರಿಕರಗಳು ಅಥವಾ ಸೂಚನೆಗಳು ಬದಲಾಗುವುದಿಲ್ಲ.

```bash
# Set up agent-specific environment variables
azd env set AZURE_OPENAI_MODEL "gpt-4.1"
azd env set AGENT_INSTRUCTIONS "You are a helpful assistant..."
azd env set ENABLE_CODE_INTERPRETER "true"
azd env set ENABLE_FILE_SEARCH "true"

# Apply wired infrastructure and application changes
azd up
```

---

## 📊 ಏಜೆಂಟ್‌ಗಳ ಮೇಲ್ವಿಚಾರಣೆ

### Application Insights ಏಕೀಕರಣ

ನೀವು ಆಯ್ಕೆ ಮಾಡಿದ ಟೆಂಪ್ಲೇಟ್ Application Insights ಅನ್ನು ಒದಗಿಸಿ, ಇನ್‌ಸ್ಟ್ರುಮೆಂಟೇಶನ್ ಕಾನ್ಫಿಗರ್ ಮಾಡಿದರೆ:

```bash
# Open monitoring dashboard
azd monitor --overview

# Open the Application Insights logs view (not a streaming log tail)
azd monitor --logs

# View live metrics
azd monitor --live
```

### ಮೇಲ್ವಿಚಾರಣೆ ಮಾಡಬೇಕಾದ ಪ್ರಮುಖ ಮೆಟ್ರಿಕ್‌ಗಳು

| ಮೆಟ್ರಿಕ್ | ವಿವರಣೆ | ಗುರಿ |
|--------|-------------|--------|
| ಪ್ರತಿಕ್ರಿಯೆ ವಿಳಂಬ | ಪ್ರತಿಕ್ರಿಯೆ ರಚಿಸಲು ಬೇಕಾಗುವ ಸಮಯ | < 5 ಸೆಕೆಂಡುಗಳು |
| ಟೋಕನ್ ಬಳಕೆ | ಪ್ರತಿ ವಿನಂತಿಗೆ ಟೋಕನ್‌ಗಳು | ವೆಚ್ಚದ ಮೇಲೆ ನಿಗಾ ಇರಿಸಿ |
| ಪರಿಕರ ಕರೆ ಯಶಸ್ಸಿನ ಪ್ರಮಾಣ | ಯಶಸ್ವಿಯಾಗಿ ಕಾರ್ಯಗತಗೊಂಡ ಪರಿಕರಗಳ ಶೇಕಡಾವಾರು | > 95% |
| ದೋಷದ ಪ್ರಮಾಣ | ವಿಫಲವಾದ ಏಜೆಂಟ್ ವಿನಂತಿಗಳು | < 1% |
| ಬಳಕೆದಾರರ ತೃಪ್ತಿ | ಪ್ರತಿಕ್ರಿಯೆ ಅಂಕಗಳು | > 4.0/5.0 |

### ಏಜೆಂಟ್‌ಗಳಿಗಾಗಿ ಕಸ್ಟಮ್ ಲಾಗಿಂಗ್

```python
import os
from azure.monitor.opentelemetry import configure_azure_monitor
from opentelemetry import trace

# Configure Azure Monitor with OpenTelemetry
configure_azure_monitor(
    connection_string=os.environ["APPLICATIONINSIGHTS_CONNECTION_STRING"]
)

tracer = trace.get_tracer(__name__)

def log_agent_interaction(user_query, agent_response, tools_used, latency_ms):
    with tracer.start_as_current_span("agent_interaction") as span:
        span.set_attributes({
            "query_length": len(user_query),  # Do not log raw prompts or personal data
            "response_length": len(agent_response),
            "tools_used": tools_used,
            "latency_ms": latency_ms
        })
```

> **ಗಮನಿಸಿ:** ಅಗತ್ಯ ಪ್ಯಾಕೇಜ್ ಅನ್ನು ಸ್ಥಾಪಿಸಿ: `pip install azure-monitor-opentelemetry`. ಇದು OpenTelemetry ಅವಲಂಬನೆಗಳನ್ನು ಒಳಗೊಂಡಿದೆ; ಆಮದು ನೇಮ್‌ಸ್ಪೇಸ್‌ನ ಹೆಸರಿನ ಪ್ಯಾಕೇಜ್ ಅನ್ನು ಸ್ಥಾಪಿಸುವ ಅಗತ್ಯವಿಲ್ಲ `opentelemetry`.

---

## 💰 ವೆಚ್ಚದ ಪರಿಗಣನೆಗಳು

### ಮಾದರಿಯ ಪ್ರಕಾರ ಅಂದಾಜು ಮಾಸಿಕ ವೆಚ್ಚಗಳು

ಇವು ಯೋಜನೆಗಾಗಿ ನೀಡಿದ ಅಂದಾಜು ಶ್ರೇಣಿಗಳು ಮಾತ್ರ; ದರ ಉಲ್ಲೇಖಗಳಾಗಲಿ ಖರ್ಚಿನ ಮಿತಿಗಳಾಗಲಿ ಅಲ್ಲ. ಪ್ರದೇಶ, ಮಾದರಿ ಟೋಕನ್‌ಗಳು, Search/ಕಂಪ್ಯೂಟ್ SKUಗಳು, ಪರಿಕರ ಸೆಷನ್‌ಗಳು, ಸಂಗ್ರಹಣೆ ಮತ್ತು ಟ್ರಾಫಿಕ್ ಇವುಗಳನ್ನು ಮೀರಿಸಬಹುದು. ನಿಯೋಜಿಸುವ ಮೊದಲು ಮಾದರಿಯ ವೆಚ್ಚ ಮಾರ್ಗದರ್ಶನ ಮತ್ತು Azure ಬೆಲೆಯನ್ನು ಪರಿಶೀಲಿಸಿ `azd up`.

| ಮಾದರಿ | ಅಭಿವೃದ್ಧಿ ಪರಿಸರ | ಉತ್ಪಾದನೆ |
|---------|-----------------|------------|
| ಏಕೈಕ ಏಜೆಂಟ್ | $50-100 | $200-500 |
| RAG ಏಜೆಂಟ್ | $80-150 | $300-800 |
| ಬಹು-ಏಜೆಂಟ್ (2-3 ಏಜೆಂಟ್‌ಗಳು) | $150-300 | $500-1,500 |
| ಉದ್ಯಮ-ಮಟ್ಟದ ಬಹು-ಏಜೆಂಟ್ | $300-500 | $1,500-5,000+ |

### ವೆಚ್ಚ ಆಪ್ಟಿಮೈಸೇಶನ್ ಸಲಹೆಗಳು

1. **ಸರಳ ಕಾರ್ಯಗಳಿಗಾಗಿ gpt-4.1-mini ಬಳಸಿ** (ನಿಮ್ಮ ಟೆಂಪ್ಲೇಟ್ ಈ ಇನ್‌ಪುಟ್ ಅನ್ನು ಬಳಸಿದರೆ ಮಾತ್ರ)
   ```bash
   azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
   ```

2. **ಸುರಕ್ಷಿತ, ಪುನರಾವರ್ತಿತ ಪ್ರಶ್ನೆಗಳಿಗೆ ವ್ಯಾಪ್ತಿಗೊಳಿಸಿದ ಕ್ಯಾಶಿಂಗ್ ಅಳವಡಿಸಿ.** ಕ್ಯಾಶ್ ಕೀಗೆ ಟೆನಂಟ್/ಬಳಕೆದಾರರ ದೃಢೀಕರಣ, ಮಾದರಿ ನಿಯೋಜನೆ, ಸೂಚನೆಗಳು ಮತ್ತು ಪುನಃಪ್ರಾಪ್ತಿ ಆವೃತ್ತಿಯನ್ನು ಸೇರಿಸಿ; ಅವಧಿ ಮುಕ್ತಾಯವನ್ನು ಹೊಂದಿಸಿ. ಪ್ರಕ್ರಿಯೆ-ವ್ಯಾಪಿ, ಪ್ರಶ್ನೆ-ಮಾತ್ರದ ಕ್ಯಾಶ್ ಮೂಲಕ ಖಾಸಗಿ ಸಂಭಾಷಣೆಯ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಹಂಚಬೇಡಿ. SDK ಏಜೆಂಟ್ ಆಬ್ಜೆಕ್ಟ್‌ನಲ್ಲಿ ಸಾಮಾನ್ಯ `agent.run()` ಮೆಥಡ್ ಇಲ್ಲ.

3. **ಪ್ರತಿ ರನ್‌ಗೆ ಟೋಕನ್ ಮಿತಿಗಳನ್ನು ಹೊಂದಿಸಿ**
   ```python
   # Set max_completion_tokens when running the agent, not during creation
   run = project_client.agents.runs.create_and_process(
       thread_id=thread.id,
       agent_id=agent.id,
       max_completion_tokens=1000  # Budget across the run; may finish as incomplete
   )
   ```

4. **ಬಳಕೆಯಲ್ಲಿಲ್ಲದಾಗ ಅರ್ಹ Container Apps ಅನ್ನು ಶೂನ್ಯಕ್ಕೆ ಸ್ಕೇಲ್ ಮಾಡಿ**
   ```bash
   # Custom-template input: must map to template.scale.minReplicas
   azd env set MIN_REPLICAS "0"
   ```
   ಮೂಲಸೌಕರ್ಯ ಬದಲಾವಣೆಯನ್ನು ಇದರೊಂದಿಗೆ ಅನ್ವಯಿಸಿ `azd provision` ಅಥವಾ `azd up`. ಶೂನ್ಯಕ್ಕೆ ಸ್ಕೇಲ್ ಮಾಡಲು ಸೂಕ್ತ ಟ್ರಿಗರ್ ಅಗತ್ಯ; ಇದರಿಂದ Search, ಸಂಗ್ರಹಣೆ ಅಥವಾ ಮಾದರಿ/ಪರಿಕರಗಳ ಶುಲ್ಕಗಳು ನಿಲ್ಲುವುದಿಲ್ಲ.

---

## 🔧 ಏಜೆಂಟ್ ಸಮಸ್ಯೆ ಪರಿಹಾರ

### ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳು ಮತ್ತು ಪರಿಹಾರಗಳು

<details>
<summary><strong>❌ ಪರಿಕರ ಕರೆಗಳಿಗೆ ಏಜೆಂಟ್ ಪ್ರತಿಕ್ರಿಯಿಸುತ್ತಿಲ್ಲ</strong></summary>

```bash
# Inspect the application deployment (not the agent's registered tools)
azd show

# Verify OpenAI deployment
az cognitiveservices account deployment list \
  --name $AZURE_OPENAI_NAME \
  --resource-group $RG_NAME

# Check agent logs
azd monitor --logs
```

**ಸಾಮಾನ್ಯ ಕಾರಣಗಳು:**
- ಪರಿಕರ ಫಂಕ್ಷನ್ ಸಹಿಯ ಹೊಂದಾಣಿಕೆಯಿಲ್ಲದಿರುವುದು
- ಅಗತ್ಯ ಅನುಮತಿಗಳು ಇಲ್ಲದಿರುವುದು
- API ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ಪ್ರವೇಶಿಸಲಾಗದಿರುವುದು
</details>

<details>
<summary><strong>❌ ಏಜೆಂಟ್ ಪ್ರತಿಕ್ರಿಯೆಗಳಲ್ಲಿ ಹೆಚ್ಚಿನ ವಿಳಂಬ</strong></summary>

```bash
# Check Application Insights for bottlenecks
azd monitor --live

# Consider using a faster model
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd up
```

**ಆಪ್ಟಿಮೈಸೇಶನ್ ಸಲಹೆಗಳು:**
- ಸ್ಟ್ರೀಮಿಂಗ್ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಬಳಸಿ
- ಪ್ರತಿಕ್ರಿಯೆ ಕ್ಯಾಶಿಂಗ್ ಅಳವಡಿಸಿ
- ಸಂದರ್ಭ ವಿಂಡೋದ ಗಾತ್ರವನ್ನು ಕಡಿಮೆ ಮಾಡಿ
</details>

<details>
<summary><strong>❌ ಏಜೆಂಟ್ ತಪ್ಪಾದ ಅಥವಾ ಕಲ್ಪಿತ ಮಾಹಿತಿಯನ್ನು ನೀಡುತ್ತಿದೆ</strong></summary>

```python
# Improve with better system prompts
instructions = """
You are a helpful assistant. IMPORTANT:
- Only answer based on provided context
- If you don't know, say "I don't know"
- Always cite your sources
- Never make up information
"""

# Use these instructions in the agent definition.
# For classic file search, first upload/index documents in a vector store,
# then use FileSearchTool(vector_store_ids=[...]) and pass both its
# .definitions and .resources when creating the agent.
```
ಸೂಚನೆಗಳು ಮತ್ತು ಪುನಃಪ್ರಾಪ್ತಿ ಅಪಾಯವನ್ನು ಕಡಿಮೆ ಮಾಡುತ್ತವೆ; ಆದರೆ ವಾಸ್ತವಿಕ ಉತ್ತರಗಳ ಖಾತರಿ ನೀಡುವುದಿಲ್ಲ. ಆಧಾರಿತ ಮತ್ತು ವ್ಯಾಪ್ತಿಗೆ ಹೊರಗಿನ ಪ್ರಶ್ನೆಗಳನ್ನು ತಿಳಿದ ಉತ್ತರಗಳೊಂದಿಗೆ ಮೌಲ್ಯಮಾಪನ ಮಾಡಿ.
</details>

<details>
<summary><strong>❌ ಟೋಕನ್ ಮಿತಿ ಮೀರಿದ ದೋಷಗಳು</strong></summary>

```python
# Implement context window management
def truncate_context(messages, max_tokens=8000, model="gpt-4.1"):
    """Approximate content-only budget for objects with .content strings."""
    import tiktoken
    encoding = tiktoken.encoding_for_model(model)
    total_tokens = 0
    truncated = []
    
    for msg in reversed(messages):
        msg_tokens = len(encoding.encode(msg.content))
        if total_tokens + msg_tokens > max_tokens:
            break
        truncated.insert(0, msg)
        total_tokens += msg_tokens
    
    return truncated
```
ಈ ಸಹಾಯಕವು role/ಟೂಲ್ ಸ್ಕೀಮಾಗಳು, ಸಿಸ್ಟಮ್ ಸೂಚನೆಗಳು, ಚಿತ್ರ ಟೋಕನ್‌ಗಳು ಮತ್ತು ಪ್ರೋಟೋಕಾಲ್ ಓವರ್‌ಹೆಡ್ ಅನ್ನು ಲೆಕ್ಕಿಸುವುದಿಲ್ಲ. ಅವುಗಳಿಗೆ ಮತ್ತು ಪೂರ್ಣಗೊಳಿಸುವಿಕೆಗೆ ಜಾಗ ಕಾಯ್ದಿರಿಸಿ; ಟೂಲ್-ಕಾಲ್/ಫಲಿತಾಂಶ ಜೋಡಿಗಳನ್ನು ಬೇರ್ಪಡಿಸಬೇಡಿ ಅಥವಾ ಅಗತ್ಯ ಸಿಸ್ಟಮ್ ಸೂಚನೆಗಳನ್ನು ಕೈಬಿಡಬೇಡಿ. ಪ್ರತ್ಯೇಕವಾಗಿ ಸ್ಥಾಪಿಸಿ `tiktoken` . ಇದು ಸಾಮಾನ್ಯ ಸಂದರ್ಭ-ವಿಂಡೋ ಪರಿಶೀಲಕವಲ್ಲ.
</details>

---

## 🎓 ಪ್ರಾಯೋಗಿಕ ಅಭ್ಯಾಸಗಳು

### ಅಭ್ಯಾಸ 1: ಮೂಲಭೂತ ಏಜೆಂಟ್ ಅನ್ನು ನಿಯೋಜಿಸಿ (20 ನಿಮಿಷಗಳು)

**ಗುರಿ:** AZD ಬಳಸಿ ನಿಮ್ಮ ಮೊದಲ AI ಏಜೆಂಟ್ ಅನ್ನು ನಿಯೋಜಿಸಿ

```bash
# Step 1: Initialize template
azd init --template get-started-with-ai-agents .

# Step 2: Login to Azure
azd auth login
# If you work across tenants, add --tenant-id <tenant-id>

# Step 3: Deploy
azd up

# Step 4: Test the agent
# Expected output after deployment:
#   Deployment Complete!
#   Endpoint: https://<app-name>.<region>.azurecontainerapps.io
# Open the URL shown in the output and try asking a question

# Step 5: View monitoring
azd monitor --overview

# Step 6: Review the listed resources and confirm cleanup
azd down
```

**ಯಶಸ್ಸಿನ ಮಾನದಂಡಗಳು:**
- [ ] ಏಜೆಂಟ್ ಪ್ರಶ್ನೆಗಳಿಗೆ ಪ್ರತಿಕ್ರಿಯಿಸುತ್ತದೆ
- [ ] ಇದರ ಮೂಲಕ ಮೇಲ್ವಿಚಾರಣಾ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್ ಅನ್ನು ಪ್ರವೇಶಿಸಬಹುದು `azd monitor`
- [ ] ಸಂಪನ್ಮೂಲಗಳನ್ನು ಯಶಸ್ವಿಯಾಗಿ ಸ್ವಚ್ಛಗೊಳಿಸಲಾಗಿದೆ

### ಅಭ್ಯಾಸ 2: ಕಸ್ಟಮ್ ಟೂಲ್ ಸೇರಿಸಿ (30 ನಿಮಿಷಗಳು)

**ಗುರಿ:** ಕಸ್ಟಮ್ ಟೂಲ್‌ನೊಂದಿಗೆ ಏಜೆಂಟ್ ಅನ್ನು ವಿಸ್ತರಿಸಿ

**ಆರಂಭಿಕ ಸ್ಥಿತಿ:** ಇಲ್ಲಿರುವ ಕ್ಲಾಸಿಕ್ SDK ಕ್ಲೈಂಟ್ ಬಳಸಿ [ಟೂಲ್ ಕಾನ್ಫಿಗರೇಶನ್](#tool-configuration-in-foundry-agents)ಬೇರೆ SDK ಆವೃತ್ತಿಯನ್ನು ಬಳಸುವ ಯಾದೃಚ್ಛಿಕ ಟೆಂಪ್ಲೇಟ್ ಅನ್ನು ಬಳಸಬೇಡಿ.

1. ಈ ನಿರ್ಧಾರಿತ ಫಿಕ್ಸ್ಚರ್ ಅನ್ನು ಇಲ್ಲಿ ಸೇರಿಸಿ `agent_config.py`:
   ```python
   def get_weather(location: str) -> str:
       """Return demonstration weather, not live conditions.

       :param location: City name.
       :return: A clearly labelled fixture.
       """
       print(f"TOOL_CALLED: {location}")
       return f"Demo weather in {location}: Sunny, 72°F (fixture, not live)"
   ```
2. ಸರ್ಚ್-ಟೂಲ್ ನೋಂದಣಿ ಮತ್ತು ರಚನೆ ಬ್ಲಾಕ್ ಅನ್ನು ಇದರೊಂದಿಗೆ ಬದಲಾಯಿಸಿ:
   ```python
   weather_tool = FunctionTool(functions={get_weather})
   project_client.agents.enable_auto_function_calls(weather_tool)
   agent = project_client.agents.create_agent(
       model=os.environ["MODEL_DEPLOYMENT_NAME"],
       name="Weather Agent",
       instructions="Call get_weather for weather questions; explain that it returns demo data.",
       tools=weather_tool.definitions,
   )
   thread = project_client.agents.threads.create()
   try:
       project_client.agents.messages.create(
           thread_id=thread.id, role="user", content="Use get_weather for Seattle."
       )
       run = project_client.agents.runs.create_and_process(
           thread_id=thread.id, agent_id=agent.id
       )
       if run.status != "completed":
           raise RuntimeError(f"Run status: {run.status}; error: {run.last_error}")
       for message in project_client.agents.messages.list(thread_id=thread.id):
           for text in message.text_messages:
               print(text.text.value)
   finally:
       project_client.agents.threads.delete(thread.id)
       project_client.agents.delete_agent(agent.id)
       project_client.close()
   ```
3. ಸ್ಥಳೀಯವಾಗಿ ರನ್ ಮಾಡಿ (ಇದು ಈಗಿರುವ Azure ಪ್ರಾಜೆಕ್ಟ್ ಅನ್ನು ಕರೆಯುತ್ತದೆ ಮತ್ತು ಮಾದರಿ ಬಳಕೆಗೆ ಶುಲ್ಕ ವಿಧಿಸುತ್ತದೆ):
   ```bash
   python agent_config.py
   # Expected: TOOL_CALLED: Seattle, then a completed answer labelled demo data.
   ```

**ಯಶಸ್ಸಿನ ಮಾನದಂಡಗಳು:**
- [ ] ಏಜೆಂಟ್ ಹವಾಮಾನಕ್ಕೆ ಸಂಬಂಧಿಸಿದ ಪ್ರಶ್ನೆಗಳನ್ನು ಗುರುತಿಸುತ್ತದೆ
- [ ] ಟೂಲ್ ಅನ್ನು ಸರಿಯಾಗಿ ಕರೆಯಲಾಗುತ್ತದೆ
- [ ] ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲಿ ಹವಾಮಾನದ ಮಾಹಿತಿ ಇರುತ್ತದೆ

### ಅಭ್ಯಾಸ 3: RAG ಏಜೆಂಟ್ ನಿರ್ಮಿಸಿ (45 ನಿಮಿಷಗಳು)

**ಗುರಿ:** ನಿಮ್ಮ ದಾಖಲೆಗಳಿಂದ ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಿಸುವ ಏಜೆಂಟ್ ರಚಿಸಿ

```bash
# Step 1: Deploy RAG template
azd init --template azure-search-openai-demo .
azd up

# Step 2: Upload your documents
# For the sample's local ingestion path, place supported files in data/.
# Run from the sample root after following its Python environment setup:
./scripts/prepdocs.sh
# Windows PowerShell equivalent: .\\scripts\\prepdocs.ps1

# Step 3: Test with domain-specific questions
# Open the web app URL from the azd up output
# Ask questions about your uploaded documents
# Responses should include citation references like [doc.pdf]
```

**ಯಶಸ್ಸಿನ ಮಾನದಂಡಗಳು:**
- [ ] ಏಜೆಂಟ್ ಅಪ್‌ಲೋಡ್ ಮಾಡಿದ ದಾಖಲೆಗಳಿಂದ ಉತ್ತರಿಸುತ್ತದೆ
- [ ] ಪ್ರತಿಕ್ರಿಯೆಗಳಲ್ಲಿ ಉಲ್ಲೇಖಗಳು ಸೇರಿರುತ್ತವೆ
- [ ] ವ್ಯಾಪ್ತಿಗೆ ಸೇರದ ಪರೀಕ್ಷಾ ಪ್ರಶ್ನೆಗಳಿಗೆ ಆಧಾರವಿಲ್ಲದ ಹೇಳಿಕೆಗಳಿಲ್ಲದೆ ಉತ್ತರಿಸಲಾಗುತ್ತದೆ (ಭವಿಷ್ಯದ ಪ್ರತಿಯೊಂದು ಪ್ರಶ್ನೆಗೂ ಇದು ಖಾತರಿಯಲ್ಲ)

ಒಂದು ವೇಳೆ `USE_CLOUD_INGESTION=true`, ಮಾದರಿಯ ಕ್ಲೌಡ್ ಇಂಜೆಷನ್/ಅಪ್‌ಲೋಡ್ ಕಾರ್ಯಪ್ರವಾಹವನ್ನು ಬಳಸಿ; ಸ್ಥಳೀಯ ರ್ಯಾಪರ್ ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಇಂಜೆಷನ್ ಅನ್ನು ಬಿಟ್ಟುಬಿಡುತ್ತದೆ. ಪರೀಕ್ಷಿಸಿದ ನಂತರ, `azd down` ಅನ್ನು RAG ಪರಿಸರದಲ್ಲಿ ರನ್ ಮಾಡಿ ಮತ್ತು ಅಳಿಸಬೇಕಾದ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.

---

## 📚 ಮುಂದಿನ ಹಂತಗಳು

ಈಗ ನೀವು AI ಏಜೆಂಟ್‌ಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಂಡಿರುವುದರಿಂದ, ಈ ಮುಂದುವರಿದ ವಿಷಯಗಳನ್ನು ಅನ್ವೇಷಿಸಿ:

| ವಿಷಯ | ವಿವರಣೆ | ಲಿಂಕ್ |
|-------|-------------|------|
| **ಬಹು-ಏಜೆಂಟ್ ವ್ಯವಸ್ಥೆಗಳು** | ಒಟ್ಟಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಅನೇಕ ಏಜೆಂಟ್‌ಗಳನ್ನು ಹೊಂದಿರುವ ವ್ಯವಸ್ಥೆಗಳನ್ನು ನಿರ್ಮಿಸಿ | [ಚಿಲ್ಲರೆ ವ್ಯಾಪಾರದ ಬಹು-ಏಜೆಂಟ್ ಉದಾಹರಣೆ](../../examples/retail-scenario.md) |
| **ಸಮನ್ವಯ ಮಾದರಿಗಳು** | ಆರ್ಕೆಸ್ಟ್ರೇಶನ್ ಮತ್ತು ಸಂವಹನ ಮಾದರಿಗಳನ್ನು ತಿಳಿಯಿರಿ | [ಸಮನ್ವಯ ಮಾದರಿಗಳು](../chapter-06-pre-deployment/coordination-patterns.md) |
| **ಉತ್ಪಾದನಾ ನಿಯೋಜನೆ** | ಉದ್ಯಮಗಳಿಗೆ ಸಿದ್ಧವಾದ ಏಜೆಂಟ್ ನಿಯೋಜನೆ | [ಉತ್ಪಾದನಾ AI ಅಭ್ಯಾಸಗಳು](../chapter-08-production/production-ai-practices.md) |
| **ಏಜೆಂಟ್ ಮೌಲ್ಯಮಾಪನ** | ಏಜೆಂಟ್ ಕಾರ್ಯಕ್ಷಮತೆಯನ್ನು ಪರೀಕ್ಷಿಸಿ ಮತ್ತು ಮೌಲ್ಯಮಾಪನ ಮಾಡಿ | [AI ದೋಷನಿವಾರಣೆ](../chapter-07-troubleshooting/ai-troubleshooting.md) |
| **AI ಕಾರ್ಯಾಗಾರ ಪ್ರಯೋಗಾಲಯ** | ಪ್ರಾಯೋಗಿಕ: ನಿಮ್ಮ AI ಪರಿಹಾರವನ್ನು AZDಗೆ ಸಿದ್ಧಗೊಳಿಸಿ | [AI ಕಾರ್ಯಾಗಾರ ಪ್ರಯೋಗಾಲಯ](ai-workshop-lab.md) |

---

## 📖 ಹೆಚ್ಚುವರಿ ಸಂಪನ್ಮೂಲಗಳು

### ಅಧಿಕೃತ ದಸ್ತಾವೇಜುಗಳು
- [Microsoft Foundry Agent Service](https://learn.microsoft.com/azure/ai-services/agents/)
- [Microsoft Foundry Agent Service ತ್ವರಿತ ಪ್ರಾರಂಭ](https://learn.microsoft.com/azure/ai-services/agents/quickstart)
- [Semantic Kernel Agent Framework](https://learn.microsoft.com/semantic-kernel/)

### ಏಜೆಂಟ್‌ಗಳಿಗಾಗಿ AZD ಟೆಂಪ್ಲೇಟ್‌ಗಳು
- [AI ಏಜೆಂಟ್‌ಗಳೊಂದಿಗೆ ಪ್ರಾರಂಭಿಸಿ](https://github.com/Azure-Samples/get-started-with-ai-agents)
- [Prompty ಬಳಸಿ ಸೃಜನಾತ್ಮಕ ಬರವಣಿಗೆಯ ಏಜೆಂಟ್‌ಗಳು](https://github.com/Azure-Samples/contoso-creative-writer)
- [Azure Search OpenAI ಡೆಮೋ](https://github.com/Azure-Samples/azure-search-openai-demo)

### ಸಮುದಾಯ ಸಂಪನ್ಮೂಲಗಳು
- [Awesome AZD - ಏಜೆಂಟ್ ಟೆಂಪ್ಲೇಟ್‌ಗಳು](https://azure.github.io/awesome-azd/?tags=ai-agents)
- [Azure AI Discord](https://discord.gg/microsoft-azure)
- [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG)

### ನಿಮ್ಮ ಎಡಿಟರ್‌ಗಾಗಿ ಏಜೆಂಟ್ ಕೌಶಲ್ಯಗಳು
- [**Microsoft Azure Agent Skills**](https://skills.sh/microsoft/github-copilot-for-azure) - GitHub Copilot, Cursor ಅಥವಾ ಬೆಂಬಲಿತ ಯಾವುದೇ ಏಜೆಂಟ್‌ನಲ್ಲಿ Azure ಅಭಿವೃದ್ಧಿಗಾಗಿ ಮರುಬಳಕೆ ಮಾಡಬಹುದಾದ AI ಏಜೆಂಟ್ ಕೌಶಲ್ಯಗಳನ್ನು ಸ್ಥಾಪಿಸಿ. ಇವುಗಳಲ್ಲಿ ಇವುಗಳಿಗಾಗಿ ಕೌಶಲ್ಯಗಳು ಸೇರಿವೆ [Azure AI](https://skills.sh/microsoft/github-copilot-for-azure/azure-ai), [Microsoft Foundry](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry), [ನಿಯೋಜನೆ](https://skills.sh/microsoft/github-copilot-for-azure/azure-deploy), ಮತ್ತು [ರೋಗನಿರ್ಣಯ](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics):
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**ನ್ಯಾವಿಗೇಶನ್**
- **ಹಿಂದಿನ ಪಾಠ**: [Microsoft Foundry ಏಕೀಕರಣ](microsoft-foundry-integration.md)
- **ಮುಂದಿನ ಪಾಠ**: [AI ಮಾದರಿ ನಿಯೋಜನೆ](ai-model-deployment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->