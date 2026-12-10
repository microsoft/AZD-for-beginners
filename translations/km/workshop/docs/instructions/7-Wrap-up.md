# ៧. សេចក្តីសន្និដ្ឋាន និងជំហានបន្ទាប់

> [!TIP]
> **សារសំខាន់ៗដែលអ្នកគួរចងចាំគឺ**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## ១. អ្វីដែលអ្នកសម្រេចបាន

សូមអបអរសាទរ! នៅក្នុងសិក្ខាសាលានេះ អ្នកបានសម្រេចដោយជោគជ័យនូវ៖

| ម៉ូឌុល | សមិទ្ធផល |
|:---|:---|
| **ម៉ូឌុល ១** | បានស្វែងយល់អំពី Azure Developer CLI និងជ្រើសរើសគំរូ AI មួយ |
| **ម៉ូឌុល ២** | បានដាក់ពង្រាយ និងផ្ទៀងផ្ទាត់ដំណោះស្រាយភ្នាក់ងារ AI ពេញលេញមួយ |
| **ម៉ូឌុល ៣** | បានវិភាគគំរូ ដើម្បីយល់ពីស្ថាបត្យកម្មរបស់វា |
| **ម៉ូឌុល ៤** | បានស្វែងយល់អំពី `azure.yaml` ការកំណត់រចនាសម្ព័ន្ធ និង hooks នៃវដ្តជីវិត |
| **ម៉ូឌុល ៥** | បានកែសម្រួលគំរូសម្រាប់សេណារីយ៉ូផ្ទាល់ខ្លួនរបស់អ្នក |
| **ម៉ូឌុល ៦** | បានលុបហេដ្ឋារចនាសម្ព័ន្ធ និងគ្រប់គ្រងធនធានដោយសុវត្ថិភាព |

---

## ២. គោលគំនិតសំខាន់ៗដែលបានស្ទាត់ជំនាញ

### Azure Developer CLI (azd)
- `azd init` - ចាប់ផ្តើមគម្រោងពីគំរូ
- `azd up` - រៀបចំធនធាន និងដាក់ពង្រាយដោយប្រើពាក្យបញ្ជាតែមួយ
- `azd env` - គ្រប់គ្រងអថេរបរិស្ថាន
- `azd down` - សម្អាតធនធានដោយសុវត្ថិភាព

### រចនាសម្ព័ន្ធគំរូ AZD
- `azure.yaml` - ការកំណត់រចនាសម្ព័ន្ធ និង hooks សម្រាប់ការដាក់ពង្រាយ
- `infra/` - ហេដ្ឋារចនាសម្ព័ន្ធជា​កូដដោយប្រើ Bicep
- `src/` - កូដប្រភពកម្មវិធី
- `scripts/` - ស្គ្រីបស្វ័យប្រវត្តិកម្ម និងដំឡើង

### សមត្ថភាពរបស់ Microsoft Foundry
- សេវាកម្ម AI Agent សម្រាប់ជំនួយការឆ្លាតវៃ
- File Search និង Azure AI Search សម្រាប់ការស្វែងរកព័ត៌មានចំណេះដឹង
- ការតាមដាន ការឃ្លាំមើល និងការវាយតម្លៃដែលមានស្រាប់
- ការធ្វើ Red Teaming ដើម្បីផ្ទៀងផ្ទាត់សុវត្ថិភាព AI

---

## ៣. បន្តដំណើរសិក្សារបស់អ្នក

### ជំហានបន្ទាប់ដែលបានណែនាំ

| ផ្លូវសិក្សា | ធនធាន | រយៈពេល |
|:---|:---|:---|
| **បញ្ចប់វគ្គសិក្សា** | [AZD for Beginners Curriculum](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | រៀនតាមល្បឿនផ្ទាល់ខ្លួន |
| **សាកល្បងគំរូផ្សេងទៀត** | [Microsoft Foundry Templates](https://ai.azure.com/templates) | ១–២ ម៉ោង |
| **សិក្សាស៊ីជម្រៅ** | [Azure Developer CLI Documentation](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | បន្តជាប្រចាំ |
| **សហគមន៍** | [Azure Discord](https://aka.ms/foundry/discord) | ចូលរួមថ្ងៃនេះ! |

### គំរូដែលណែនាំឱ្យសាកល្បងបន្ទាប់

1. **[ចាប់ផ្តើមប្រើ AI Chat](https://github.com/Azure-Samples/get-started-with-ai-chat)** - ការជជែកមូលដ្ឋានជាមួយទិន្នន័យរបស់អ្នក
2. **[Azure Search OpenAI Demo](https://github.com/Azure-Samples/azure-search-openai-demo)** - លំនាំ RAG កម្រិតខ្ពស់
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - សេណារីយ៉ូវិស័យលក់រាយសម្រាប់សហគ្រាស

---

## ៤. បញ្ហាប្រឈមក្នុងសិក្ខាសាលា

ត្រៀមសាកល្បងជំនាញរបស់អ្នកហើយឬនៅ? សាកល្បងបញ្ហាប្រឈមទាំងនេះ៖

| បញ្ហាប្រឈម | ការពិពណ៌នា | កម្រិតលំបាក |
|:---|:---|:---|
| **១. សេណារីយ៉ូពហុភ្នាក់ងារ** | ដាក់ពង្រាយ និងកែសម្រួលសម្រាប់ឧស្សាហកម្មផ្សេង (ឧ. សុខាភិបាល ហិរញ្ញវត្ថុ) | ⭐⭐ |
| **២. មូលដ្ឋានចំណេះដឹងផ្ទាល់ខ្លួន** | បន្ថែមឯកសារទិន្នន័យផ្ទាល់ខ្លួនរបស់អ្នក និងបង្កើតលិបិក្រមស្វែងរកផ្ទាល់ខ្លួន | ⭐⭐⭐ |
| **៣. ការដាក់ពង្រាយសម្រាប់ប្រើប្រាស់ក្នុងផលិតកម្ម** | រៀបចំ CI/CD ជាមួយ GitHub Actions ដោយប្រើ `azd pipeline config` | ⭐⭐⭐⭐ |

---

## ៥. ចែករំលែកមតិកែលម្អរបស់អ្នក

មតិកែលម្អរបស់អ្នកជួយយើងកែលម្អសិក្ខាសាលានេះ!

- **បញ្ហា GitHub**: [បង្ហោះមតិកែលម្អ](https://github.com/microsoft/azd-for-beginners/issues) - ដាក់ស្លាកជាមួយ `Workshop`
- **Discord**: ចូលរួម [Microsoft Foundry Discord](https://aka.ms/foundry/discord) - បង្ហោះក្នុង `#get-help`
- **ការរួមចំណែក**: ជួយកែលម្អសិក្ខាសាលានេះដោយដាក់ស្នើ pull request!

---

## សូមអរគុណ! 🎉

សូមអរគុណដែលបានបញ្ចប់សិក្ខាសាលា AZD for AI Developers។ យើងសង្ឃឹមថាបទពិសោធន៍នេះបានផ្តល់ជូនអ្នកនូវជំនាញ និងទំនុកចិត្ត ដើម្បីបង្កើត និងដាក់ពង្រាយកម្មវិធី AI នៅលើ Azure។

**បន្តបង្កើត បន្តរៀន ហើយសូមស្វាគមន៍មកកាន់សហគមន៍អ្នកអភិវឌ្ឍន៍ Azure AI!**

---

| | |
|:---|:---|
| **📚 ទំព័រដើមវគ្គសិក្សា** | [AZD For Beginners](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 ឯកសារណែនាំ** | [Azure Developer CLI Docs](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ គំរូ AI** | [Microsoft Foundry Templates](https://ai.azure.com/templates) |
| **💬 សហគមន៍** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->