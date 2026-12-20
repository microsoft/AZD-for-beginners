# अध्याय 1: पाया आणि झटपट सुरुवात

**📚 अभ्यासक्रम**: [नवशिक्यांसाठी AZD](../../README.md) | **⏱कालावधी**: पहिल्या उपयोजनासह 75–120 मिनिटे; अतिरिक्त सरावासाठी अधिक वेळ लागेल | **⭐ काठिण्य**: नवशिक्यांसाठी

---

## आढावा

या अध्यायात Azure Developer CLI (azd) च्या मूलभूत गोष्टींची ओळख करून दिली आहे. तुम्ही मुख्य संकल्पना शिकाल, साधने स्थापित कराल आणि तुमचा पहिला अनुप्रयोग Azure वर उपयोजित कराल.

> **पुनरावलोकनाची व्याप्ती:** अध्यायातील आदेशांची पडताळणी `azd 1.37.2` नोव्हेंबरमध्ये करण्यात आली.
> स्वतंत्र [डिसेंबरमधील नमुना पडताळणी](../../examples/VALIDATION.md) वापरते
> `azd 1.40.2` आणि निवडक प्रत्यक्ष Azure तपासण्या समाविष्ट करते; प्रत्येक धड्याचा मजकूर नाही.

## अध्ययनाची उद्दिष्टे

हा अध्याय पूर्ण केल्यावर तुम्ही:
- Azure Developer CLI काय आहे आणि ते Azure CLI पेक्षा कसे वेगळे आहे हे समजून घ्याल
- तुमच्या प्लॅटफॉर्मवर AZD स्थापित करून कॉन्फिगर कराल
- याच्या मदतीने तुमचा पहिला अनुप्रयोग Azure वर उपयोजित कराल `azd up`
- याच्या मदतीने संसाधने साफ कराल `azd down`

---

## 📚 धडे

| # | धडा | वर्णन | वेळ |
|---|--------|-------------|------|
| 1 | [AZD ची मूलतत्त्वे](azd-basics.md) | मुख्य संकल्पना, परिभाषा आणि प्रकल्पाची रचना | 15 मिनिटे |
| 2 | [स्थापना आणि सेटअप](installation.md) | प्लॅटफॉर्मनुसार स्थापना मार्गदर्शिका | 10 मिनिटे |
| 3 | [तुमचा पहिला प्रकल्प](first-project.md) | प्रत्यक्ष सराव: वेब अॅप Azure वर उपयोजित करा | 20 मिनिटे |
| 4 | [तुमचे स्वतःचे अॅप आणा](bring-your-own-app.md) | तुमच्याकडे आधीपासून असलेल्या प्रकल्पात azd जोडा | 15 मिनिटे |
| 5 | [Dev Containers आणि Codespaces](dev-containers.md) | Dev Containers वापरून पुनरुत्पादित करता येण्यासारखी azd वातावरणे | 15 मिनिटे |

---

## ✅ येथे सुरुवात करा: तुमचा सेटअप तपासा

सुरुवात करण्यापूर्वी, तुमचा स्थानिक संगणक अध्याय 1 च्या टेम्पलेटसाठी तयार आहे याची खात्री करा:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

स्क्रिप्टमध्ये आवश्यक साधने नसल्याचे आढळल्यास, आधी ती समस्या दुरुस्त करा आणि मग अध्याय पुढे सुरू ठेवा.

---

## 🚀 झटपट सुरुवात

Docker चालू असताना, रिपॉझिटरीच्या मूळ फोल्डरमधून हे Bash आदेश चालवा. वापरा
देखभाल केलेला स्थानिक Flask नमुना; जुन्या todo टेम्पलेट्सचे संग्रहण केले आहे.

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

अपेक्षित आरोग्य प्रतिसाद: HTTP 200 आणि `"status": "healthy"`.
[नमुना मार्गदर्शिका](../../../../examples/container-app/simple-flask-api) CRUD तपासण्यांसाठी.
Azure मध्ये संसाधने काढली गेली आहेत याची खात्री करा; डीफॉल्ट म्हणून force किंवा purge वापरू नका.

---

## ✅ यशाचे निकष

हा अध्याय पूर्ण केल्यानंतर, तुम्हाला हे करता आले पाहिजे:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 नेव्हिगेशन

| दिशा | अध्याय |
|-----------|---------|
| **पुढील** | [अध्याय 2: AI-प्रथम विकास](../chapter-02-ai-development/README.md) |
| **येथे जा** | [अध्याय 3: कॉन्फिगरेशन](../chapter-03-configuration/README.md) |

---

## 📖 संबंधित संसाधने

- [आदेशांची झटपट संदर्भसूची](../../resources/cheat-sheet.md)
- [वारंवार विचारले जाणारे प्रश्न](../../resources/faq.md)
- [शब्दकोश](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->