# ៦. រុះរើហេដ្ឋារចនាសម្ព័ន្ធ

> [!TIP]
> **នៅចុងបញ្ចប់នៃម៉ូឌុលនេះ អ្នកនឹងអាច:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## លំហាត់បន្ថែម

មុនពេលរុះរើគម្រោង សូមចំណាយពេលពីរបីនាទីស្វែងយល់ដោយសេរី។

> [!NOTE]
> **សាកល្បងសំណួរសម្រាប់ការស្វែងយល់ទាំងនេះ**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## ដកហេដ្ឋារចនាសម្ព័ន្ធចេញ

> [!WARNING]
> **ប្រសិនបើអ្នកបានបញ្ចប់លំហាត់ GA hosted-agent ផងដែរ**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. ការរុះរើហេដ្ឋារចនាសម្ព័ន្ធគឺងាយស្រួលដូចនេះ៖
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. បញ្ជាក់បរិស្ថានដែលបានជ្រើសរើស ហើយពិនិត្យធនធានដែលនឹងត្រូវលុប។ វានឹងដកធនធាន Azure ចេញ ហើយអាចបំផ្លាញទិន្នន័យបាន។ សម្រាប់ដំណើរការរៀននេះ សូមរក្សាទុកសារបញ្ជាក់។ នៅពេលបញ្ចប់ អ្នកនឹងឃើញលទ្ធផលស្រដៀងនឹង៖
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. ផ្ទៀងផ្ទាត់ការលុបនៅក្នុងផតថល ហើយពិនិត្យរកធនធានដែលស្ថិតនៅក្រៅវិសាលភាពនៃការដាក់ឱ្យប្រើប្រាស់។ ការរាយការណ៍ថ្លៃដើម និងការធ្វើបច្ចុប្បន្នភាពកូតាអាចយឺតយ៉ាវ។ ការកំណត់រចនាសម្ព័ន្ធក្នុងមូលដ្ឋាន `.azure` នៅតែមាន លុះត្រាតែអ្នកលុបវាចេញដោយចេតនា។

1. `azd down --purge` ក៏ស្នើសុំឱ្យលុបជាអចិន្ត្រៃយ៍នូវធនធានដែលគាំទ្រការលុបទន់ដែលនៅសល់ផងដែរ។ ប្រើវាតែនៅពេលមិនចាំបាច់ស្ដារឡើងវិញ ហើយអ្នកយល់ពីគោលការណ៍រក្សាទុក/និងការការពារការសម្អាតទិន្នន័យ។ វាមិនធានាថាកូតានឹងត្រូវបានដោះលែងភ្លាមៗទេ។

1. កុំដាក់ឱ្យប្រើប្រាស់ឡើងវិញ គ្រាន់តែដើម្បីផ្ទៀងផ្ទាត់ការសម្អាតប៉ុណ្ណោះ។ ការដំណើរការដោយចេតនានៅពេលក្រោយ `azd up` អាចបង្កើតធនធានឡើងវិញដោយប្រើធាតុបញ្ចូលក្នុងមូលដ្ឋានដែលនៅសល់ ហើយធ្វើឱ្យមានការគិតថ្លៃម្តងទៀត។ ការធ្វើបច្ចុប្បន្នភាពម៉ូដែលជាទូទៅប្រើការផ្លាស់ប្តូរការផ្តល់ធនធានដែលគាំទ្រ មិនមែនការរុះរើទេ។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->