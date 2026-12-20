# azd के लिए Dev Containers और GitHub Codespaces

**अध्याय नेविगेशन:**
- **📚 कोर्स होम**: [शुरुआती लोगों के लिए AZD](../../README.md)
- **📖 वर्तमान अध्याय**: अध्याय 1 - बुनियाद और त्वरित शुरुआत
- **⬅️ पिछला**: [अपना ऐप लाएँ](bring-your-own-app.md)
- **🚀 अगला अध्याय**: [अध्याय 2: AI-प्रथम विकास](../chapter-02-ai-development/README.md)

> कमांड और कॉन्फ़िगरेशन की समीक्षा का लक्ष्य: `azd 1.37.2` (नवंबर 2026). इस समीक्षा के हिस्से के रूप में कंटेनर बिल्ड और Azure डिप्लॉयमेंट नहीं किए गए।

## परिचय

हर मशीन पर azd, सही भाषा रनटाइम, Docker और Azure CLI इंस्टॉल करना झंझट का काम है—और यही सबसे बड़ा कारण है कि "मेरी मशीन पर तो चलता है" वाला ट्यूटोरियल दूसरों के लिए काम नहीं करता। एक **डेव कंटेनर** आपके पूरे टूलचेन का वर्णन एक फ़ाइल में करके इस समस्या को हल करता है। VS Code या GitHub Codespaces में प्रोजेक्ट खोलने वाले सभी लोगों को एक जैसा परिवेश मिलता है, जिसमें azd पहले से इंस्टॉल होता है। यह पाठ दिखाता है कि इसे कैसे जोड़ा जाए।

## सीखने के लक्ष्य

इस पाठ के अंत तक, आप यह कर सकेंगे:
- समझना कि dev container क्या होता है और यह azd के लिए क्यों उपयोगी है
- एक न्यूनतम `.devcontainer/devcontainer.json` प्रोजेक्ट में जोड़ना
- Dev Container *सुविधाओं के ज़रिए azd, Azure CLI और Docker शामिल करना*
- प्रोजेक्ट को GitHub Codespaces या VS Code में खोलना

## सीखने के परिणाम

इस पाठ को पूरा करने के बाद, आप यह कर सकेंगे:
- azd प्रोजेक्ट के लिए एक `devcontainer.json` लिखना
- मैन्युअल इंस्टॉल के बिना azd और Azure टूलिंग जोड़ना
- कंटेनर या Codespace के भीतर से `azd up` चलाना

---

## Dev Container क्या है?

Dev container, Docker पर आधारित एक विकास परिवेश है, जिसे आपकी repository में मौजूद एक `.devcontainer/devcontainer.json` फ़ाइल द्वारा परिभाषित किया जाता है। जब आप प्रोजेक्ट खोलते हैं:

- **VS Code** (में Dev Containers एक्सटेंशन के साथ) कंटेनर बनाता है और उससे जुड़ता है।
- **GitHub Codespaces** क्लाउड में वही कंटेनर बनाता है और ब्राउज़र-आधारित संपादक देता है।

दोनों ही मामलों में, हर योगदानकर्ता को एक जैसे टूल मिलते हैं—इस बात की पड़ताल नहीं करनी पड़ती कि "क्या आपने azd इंस्टॉल किया?"

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## चरण 1: devcontainer फ़ाइल बनाएँ

बनाएँ `.devcontainer/devcontainer.json` अपने प्रोजेक्ट के रूट में:

```json
{
  "name": "azd-project",
  "image": "mcr.microsoft.com/devcontainers/base:bookworm",
  "features": {
    "ghcr.io/devcontainers/features/azure-cli:1": {},
    "ghcr.io/azure/azure-dev/azd:0": { "version": "1.40.2" },
    "ghcr.io/devcontainers/features/docker-in-docker:2": {},
    "ghcr.io/devcontainers/features/node:1": {}
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-azuretools.azure-dev",
        "ms-azuretools.vscode-bicep"
      ]
    }
  },
  "forwardPorts": [3000],
  "postCreateCommand": "azd version"
}
```

हर हिस्सा क्या करता है:

| कुंजी | उद्देश्य |
|-----|---------|
| `image` | कंटेनर के लिए आधार OS |
| `features` | पहले से तैयार इंस्टॉलर—यहाँ: Azure CLI, **azd**, Docker और Node.js |
| `customizations.vscode.extensions` | azd और Bicep VS Code एक्सटेंशन अपने आप इंस्टॉल करता है |
| `forwardPorts` | आपके ऐप का पोर्ट ब्राउज़र के लिए उपलब्ध करता है |
| `postCreateCommand` | कंटेनर बनने के बाद एक बार चलता है (यहाँ, एक बुनियादी जाँच) |

> feature संस्करण (`azd:0`) और इंस्टॉल किया गया CLI संस्करण अलग-अलग हैं। CLI को निश्चित करने के लिए feature का `version` विकल्प `"1.40.2"` को सेट करें; CLI संस्करण को feature टैग के रूप में इस्तेमाल न करें। यह पिन 10 दिसंबर, 2026 को अपडेट किया गया था; ऊपर दी गई नवंबर की समीक्षा ऐतिहासिक संदर्भ के लिए है।

कोर्स repository में प्रकाशित Python 3.15/Debian Bookworm विकास
इमेज और Node.js 26 LTS का उपयोग किया गया है। ऐप इमेज का अलग से परीक्षण किया गया;
इससे Codespaces या Dev Containers feature के पूरे बिल्ड के प्रमाणन का दावा नहीं होता।

---

## चरण 2: Feature को अपने ऐप की भाषा से मिलाएँ

बदलें `node` अपने ऐप में इस्तेमाल होने वाली भाषा के feature से:

```jsonc
// Python project
"ghcr.io/devcontainers/features/python:1": {},

// .NET project
"ghcr.io/devcontainers/features/dotnet:2": {},

// Java project
"ghcr.io/devcontainers/features/java:1": {},

// Go project
"ghcr.io/devcontainers/features/go:1": {}
```

स्थानीय रूप से इमेज बनाते समय `docker-in-docker` को बनाए रखें। कॉन्फ़िगर किया गया रिमोट ACR बिल्ड (`docker.remoteBuild: true`) एक विकल्प है; केवल होस्ट का प्रकार होने से हर बार स्थानीय Docker की आवश्यकता नहीं होती।

---

## चरण 3: इसे खोलें

**VS Code में:**
1. इंस्टॉल करें **Dev Containers** एक्सटेंशन।
2. प्रोजेक्ट फ़ोल्डर खोलें।
3. क्लिक करें **कंटेनर में फिर से खोलें** संकेत मिलने पर (या चलाएँ *Dev Containers: Reopen in Container*).

**GitHub Codespaces में:**
1. repository को GitHub पर पुश करें।
2. क्लिक करें **Code → Codespaces → Create codespace on main**.
3. कंटेनर के बनने की प्रतीक्षा करें—टर्मिनल में azd तैयार होगा।

यदि repository का post-create command Python पैकेज डाउनलोड नहीं कर पाता
TLS handshake failure के
कारण, तो पहले अपने नेटवर्क और संगठन के दिशानिर्देश देखें। यदि आप सार्वजनिक Tsinghua PyPI mirror का उपयोग करने पर भरोसा करते हैं और इसकी अनुमति है, तो आप
कंटेनर कॉन्फ़िगरेशन बदले बिना, कंटेनर टर्मिनल में कमांड को एक बार फिर चला सकते हैं:
इससे:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

पैकेज अनुरोध उस तृतीय-पक्ष mirror पर भेजे जाते हैं और TLS
सत्यापन चालू रहता है। यह वैकल्पिक समाधान है, कोई अनिवार्यता नहीं।

---

## चरण 4: कंटेनर के भीतर से डिप्लॉय करें

कंटेनर में azd पहले से इंस्टॉल है, इसलिए सामान्य वर्कफ़्लो सीधे काम करता है:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **क्यों `--use-device-code`?** रिमोट कंटेनर या Codespace में रीडायरेक्ट करने के लिए कोई स्थानीय ब्राउज़र नहीं होता, इसलिए डिवाइस-कोड लॉगिन भरोसेमंद तरीका है। साइन इन पूरा करने के लिए आप एक कोड ब्राउज़र टैब में पेस्ट करेंगे।

---

## आम समस्याएँ

| समस्या | समाधान |
|---------|-----|
| `azd up` इमेज बिल्ड नहीं कर सकता | यह `docker-in-docker` feature जोड़ें |
| Codespaces में ब्राउज़र लॉगिन अटक जाता है | उपयोग करें `azd auth login --use-device-code` |
| टीम के सदस्यों के टूल अलग-अलग हैं | azd feature के `version` विकल्प के ज़रिए CLI संस्करण पिन करें और भाषा रनटाइम के संस्करण भी पिन करें |
| ऐप ब्राउज़र में पहुँच योग्य नहीं है | पोर्ट को इसमें जोड़ें `forwardPorts` |

---

## सारांश

- Dev container सभी के लिए azd टूलचेन को दोहराने योग्य बनाता है।
- Dev Container सुविधाओं के ज़रिए azd, Azure CLI और Docker जोड़ें *सुविधाएँ*.
- भाषा feature को अपने ऐप से मिलाएँ और `docker-in-docker` को कंटेनर होस्ट के लिए बनाए रखें।
- Codespaces के भीतर चलाते समय डिवाइस-कोड लॉगिन का उपयोग करें।

---

## 🔗 नेविगेशन

| दिशा | संसाधन |
|-----------|----------|
| **पिछला** | [अपना ऐप लाएँ](bring-your-own-app.md) |
| **अध्याय होम** | [अध्याय 1: बुनियाद और त्वरित शुरुआत](README.md) |
| **अगला अध्याय** | [अध्याय 2: AI-प्रथम विकास](../chapter-02-ai-development/README.md) |

## 📖 संबंधित संसाधन

- [इंस्टॉलेशन और सेटअप](installation.md)
- [कमांड की त्वरित संदर्शिका](../../resources/cheat-sheet.md)
- [आधिकारिक Dev Containers विनिर्देश](https://containers.dev/)
- [azd Dev Container feature](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->