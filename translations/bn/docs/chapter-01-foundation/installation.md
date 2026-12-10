# ইনস্টলেশন ও সেটআপ নির্দেশিকা

**অধ্যায় নেভিগেশন:**
- **📚 কোর্সের মূল পৃষ্ঠা**: [নতুনদের জন্য AZD](../../README.md)
- **📖 বর্তমান অধ্যায়**: অধ্যায় ১ - ভিত্তি ও দ্রুত শুরু
- **⬅️ পূর্ববর্তী**: [AZD-এর প্রাথমিক বিষয়](azd-basics.md)
- **➡️ পরবর্তী**: [আপনার প্রথম প্রকল্প](first-project.md)
- **🚀 পরবর্তী অধ্যায়**: [অধ্যায় ২: AI-প্রথম উন্নয়ন](../chapter-02-ai-development/microsoft-foundry-integration.md)

## ভূমিকা

এই বিস্তারিত নির্দেশিকায় আপনাকে Azure Developer CLI ইনস্টল ও কনফিগার করার ধাপগুলো দেখানো হবে (azd) আপনার সিস্টেমে। Azure-এ ডিপ্লয় করার জন্য আপনার উন্নয়ন পরিবেশ প্রস্তুত করতে আপনি বিভিন্ন অপারেটিং সিস্টেমের জন্য একাধিক ইনস্টলেশন পদ্ধতি, প্রমাণীকরণ সেটআপ এবং প্রাথমিক কনফিগারেশন শিখবেন।

## শেখার লক্ষ্য

এই পাঠের শেষে আপনি পারবেন:
- আপনার অপারেটিং সিস্টেমে Azure Developer CLI সফলভাবে ইনস্টল করতে
- একাধিক পদ্ধতিতে Azure-এর সঙ্গে প্রমাণীকরণ কনফিগার করতে
- প্রয়োজনীয় পূর্বশর্তসহ আপনার উন্নয়ন পরিবেশ প্রস্তুত করতে
- বিভিন্ন ইনস্টলেশন বিকল্প বুঝতে এবং কখন কোনটি ব্যবহার করতে হবে তা জানতে
- ইনস্টলেশন ও সেটআপের সাধারণ সমস্যার সমাধান করতে

## শেখার ফলাফল

এই পাঠ শেষ করার পর আপনি পারবেন:
- আপনার প্ল্যাটফর্মের উপযোগী পদ্ধতিতে azd ইনস্টল করতে
- azd auth login ব্যবহার করে Azure-এ প্রমাণীকরণ করতে
- আপনার ইনস্টলেশন যাচাই করতে এবং azd-এর প্রাথমিক কমান্ড পরীক্ষা করতে
- সর্বোত্তমভাবে azd ব্যবহারের জন্য আপনার উন্নয়ন পরিবেশ কনফিগার করতে
- সাধারণ ইনস্টলেশন সমস্যাগুলো নিজে সমাধান করতে

আপনার অপারেটিং সিস্টেম বা উন্নয়ন পরিবেশ যা-ই হোক, এই নির্দেশিকা আপনাকে আপনার সিস্টেমে Azure Developer CLI ইনস্টল ও কনফিগার করতে সাহায্য করবে।

## পূর্বশর্ত

azd ইনস্টল করার আগে নিশ্চিত করুন, আপনার কাছে আছে:
- **Azure সাবস্ক্রিপশন** - [বিনামূল্যে অ্যাকাউন্ট তৈরি করুন](https://azure.microsoft.com/free/)
- **Azure CLI** (ঐচ্ছিক) - যেসব উদাহরণে সরাসরি চালানো হয় `az`; azd স্বাধীনভাবে প্রমাণীকরণ করে
- **Git** - টেমপ্লেট ক্লোন করা ও সংস্করণ নিয়ন্ত্রণের জন্য
- **Docker** (ঐচ্ছিক) - কনটেইনারভিত্তিক অ্যাপ্লিকেশনের জন্য

**অধ্যায় ২-এর Foundry GA পথ:** AZD **1.37.0 বা পরবর্তী সংস্করণ**, বান্ডেলটি ইনস্টল করতে `azd ext install microsoft.foundry`ব্যবহার করুন এবং Python **3.13+** ও হালনাগাদ **uv** হোস্টেড-এজেন্ট নমুনার জন্য ব্যবহার করুন। এর কোড-ডিপ্লয়মেন্ট মোডে দূরবর্তীভাবে বিল্ড করা হয়, তাই স্থানীয় Docker বিল্ডের প্রয়োজন হয় না। Foundry অনুমতি, অঞ্চলে মডেলের প্রাপ্যতা এবং কোটা এখনও প্রয়োজন; দেখুন [হোস্টেড-এজেন্ট সেটআপ](../chapter-02-ai-development/microsoft-foundry-integration.md#1-prepare-and-initialize).

## ইনস্টলেশন পদ্ধতি

### Windows

#### বিকল্প ১: Windows Package Manager (প্রস্তাবিত)
```cmd
winget install microsoft.azd
```

#### বিকল্প ২: PowerShell ইনস্টল স্ক্রিপ্ট
```powershell
# Useful when winget is unavailable
powershell -ex AllSigned -c "Invoke-RestMethod 'https://aka.ms/install-azd.ps1' | Invoke-Expression"
```

#### বিকল্প ৩: Chocolatey
```cmd
choco install azd
```

#### বিকল্প ৪: ম্যানুয়াল ইনস্টলেশন
1. সর্বশেষ রিলিজটি ডাউনলোড করুন [GitHub](https://github.com/Azure/azure-dev/releases)
2. এখানে এক্সট্র্যাক্ট করুন `C:\Program Files\azd\`
3. PATH পরিবেশ চলকে যোগ করুন

### macOS

#### বিকল্প ১: Homebrew (প্রস্তাবিত)
```bash
brew tap azure/azd
brew install azd
```

#### বিকল্প ২: ইনস্টল স্ক্রিপ্ট
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### বিকল্প ৩: ম্যানুয়াল ইনস্টলেশন
আপনার macOS আর্কিটেকচারের জন্য আর্কাইভটি ডাউনলোড করুন [রিলিজের অ্যাসেট থেকে](https://github.com/Azure/azure-dev/releases)এটি এক্সট্র্যাক্ট করুন এবং `azd` বাইনারিটি আপনার `PATH`.

### Linux

#### বিকল্প ১: ইনস্টল স্ক্রিপ্ট (প্রস্তাবিত)
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### বিকল্প ২: প্যাকেজ ম্যানেজার

**রিলিজের অ্যাসেট থেকে ম্যানুয়ালি ইনস্টলেশন:**
```bash
# Download the latest archive for your Linux architecture from:
# https://github.com/Azure/azure-dev/releases
# Then extract it and add the azd binary to your PATH.
```

### GitHub Codespaces

কিছু Codespaces এবং dev container পরিবেশে আগে থেকেই `azd`থাকে, তবে ধরে না নিয়ে তা যাচাই করে নিন:

```bash
azd version
```

যদি `azd` না থাকে, পরিবেশের জন্য প্রচলিত স্ক্রিপ্ট দিয়ে এটি ইনস্টল করুন।

### Docker

```bash
# Run azd in a container
docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest

# Create an alias for easier use
alias azd='docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest azd'
```

এই অস্থায়ী কনটেইনারে একাধিকবার চালানোর মধ্যে লগইন অবস্থা সংরক্ষিত থাকে না। বারবার ডিপ্লয় করার জন্য ব্যবহার করুন [dev container সেটআপ](dev-containers.md); কনটেইনার বিল্ডের জন্য কনটেইনারের ভেতর থেকে অ্যাক্সেসযোগ্য Docker ডেমনও প্রয়োজন।

## ✅ ইনস্টলেশন যাচাই করুন

ইনস্টলেশনের পর azd সঠিকভাবে কাজ করছে কি না যাচাই করুন:

```bash
# Check version
azd version

# View help
azd --help

# List available templates
azd template list
```

প্রত্যাশিত আউটপুট:
```
azd version 1.x.x (commit xxxxxx)
```

**দ্রষ্টব্য**: প্রকৃত সংস্করণ নম্বর ভিন্ন হতে পারে। সর্বশেষ সংস্করণের জন্য দেখুন [Azure Developer CLI রিলিজ](https://github.com/Azure/azure-dev/releases) .

**✅ ইনস্টলেশন সফলতার চেকলিস্ট:**
- [ ] `azd version` ত্রুটি ছাড়া সংস্করণ নম্বর দেখায়
- [ ] `azd --help` কমান্ডের নথিপত্র দেখায়
- [ ] `azd template list` উপলব্ধ টেমপ্লেট দেখায়
- [ ] আপনি একটি পরীক্ষামূলক ডিরেক্টরি তৈরি করে চালাতে পারেন `azd init` সফলভাবে

**সব যাচাই সফল হলে, আপনি এগিয়ে যেতে প্রস্তুত [আপনার প্রথম প্রকল্প](first-project.md)!**

## প্রমাণীকরণ সেটআপ

### নতুনদের জন্য প্রস্তাবিত সেটআপ

AZD-প্রথম কর্মপ্রবাহের জন্য সাইন ইন করুন `azd auth login`.

```bash
# Required for AZD commands such as azd up
azd auth login

# Verify AZD authentication status
azd auth login --check-status
```

Azure CLI দিয়ে সাইন ইন করবেন শুধু তখনই, যখন কোর্স চলাকালে নিজে `az` কমান্ড চালানোর পরিকল্পনা আছে।

### Azure CLI প্রমাণীকরণ (ঐচ্ছিক)
```bash
# Install Azure CLI if not already installed
# Windows: winget install Microsoft.AzureCLI
# macOS: brew install azure-cli
# Linux: see the Azure CLI install docs for your distribution

# Login to Azure
az login

# Verify authentication
az account show
```

### কোন সাইন-ইন পদ্ধতি ব্যবহার করবেন?

- ব্যবহার করুন `azd auth login` যদি আপনি নতুনদের জন্য AZD পথ অনুসরণ করেন এবং মূলত `azd` কমান্ড চালান।
- এটিও ব্যবহার করুন `az login` যখন আপনি Azure CLI কমান্ড চালাতে চান, যেমন `az account show` অথবা সরাসরি রিসোর্স পরিদর্শন করতে চান।
- যদি কোনো অনুশীলনে `azd` এবং `az` দুটো কমান্ডই থাকে, তাহলে শুরুতে একবার করে উভয় সাইন-ইন কমান্ড চালান।

### ডিভাইস কোড দিয়ে প্রমাণীকরণ
হেডলেস সিস্টেম ব্যবহার করলে বা ব্রাউজারে সমস্যা হলে:
```bash
azd auth login --use-device-code
```

### সার্ভিস প্রিন্সিপাল (CI/CD)
স্বয়ংক্রিয় পরিবেশের জন্য:
```bash
azd auth login \
  --client-id "<client-id>" \
  --client-secret "<client-secret>" \
  --tenant-id "<tenant-id>"
```

### সম্পূর্ণ সেটআপ যাচাই করুন

অধ্যায় ১ শুরু করার আগে দ্রুত প্রস্তুতি যাচাই করতে চাইলে:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

## কনফিগারেশন

### সার্বিক কনফিগারেশন
```bash
# Set default subscription
azd config set defaults.subscription "<subscription-id>"

# Set default location
azd config set defaults.location eastus2

# View all configuration
azd config show
```

### পরিবেশ চলক
আপনার শেল প্রোফাইলে যোগ করুন (`.bashrc`, `.zshrc`, `.profile`):
```bash
# Azure configuration
export AZURE_SUBSCRIPTION_ID="your-subscription-id"
export AZURE_LOCATION="eastus2"

# Enable diagnostics per command rather than relying on undocumented variables
azd version --debug
```

## IDE ইন্টিগ্রেশন

### Visual Studio Code
Azure Developer CLI এক্সটেনশন ইনস্টল করুন:
1. VS Code খুলুন
2. Extensions-এ যান (Ctrl+Shift+X)
3. "Azure Developer CLI" খুঁজুন
4. এক্সটেনশনটি ইনস্টল করুন

বৈশিষ্ট্য:
- azure.yaml-এর জন্য IntelliSense
- সমন্বিত টার্মিনাল কমান্ড
- টেমপ্লেট দেখা
- ডিপ্লয়মেন্ট পর্যবেক্ষণ

### GitHub Codespaces
একটি তৈরি করুন `.devcontainer/devcontainer.json`:
```json
{
  "name": "Azure Developer CLI",
  "image": "mcr.microsoft.com/devcontainers/base:ubuntu",
  "features": {
    "ghcr.io/azure/azure-dev/azd:latest": {}
  },
  "postCreateCommand": "azd version"
}
```

### IntelliJ/JetBrains
1. Azure প্লাগইন ইনস্টল করুন
2. Azure শংসাপত্র কনফিগার করুন
3. azd কমান্ডের জন্য সমন্বিত টার্মিনাল ব্যবহার করুন

## 🐛 ইনস্টলেশন সমস্যা সমাধান

### সাধারণ সমস্যা

#### অনুমতি প্রত্যাখ্যাত (Windows)
```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### PATH-সংক্রান্ত সমস্যা
ম্যানুয়ালি azd-কে আপনার PATH-এ যোগ করুন:

**Windows:**
```cmd
setx PATH "%PATH%;C:\Program Files\azd\"
```

**macOS/Linux:**
```bash
echo 'export PATH=$PATH:/usr/local/bin' >> ~/.bashrc
source ~/.bashrc
```

#### নেটওয়ার্ক/প্রক্সি-সংক্রান্ত সমস্যা
```bash
# Configure standard proxy environment variables for the current Bash session
export HTTP_PROXY="http://proxy:8080"
export HTTPS_PROXY="http://proxy:8080"
# Use your organization's trusted CA configuration; do not disable TLS validation.
```

#### সংস্করণের দ্বন্দ্ব
```bash
# Remove old installations
# Windows: winget uninstall microsoft.azd
# macOS: brew uninstall azd
# Linux: remove the previous azd binary or symlink before reinstalling

# Clean configuration
rm -rf ~/.azd
```

### আরও সহায়তা নিন
```bash
# Enable debug logging
azd show --debug

# View current configuration
azd config show

# View current deployment status
azd show
```

## azd হালনাগাদ করা

### হালনাগাদ পরীক্ষা
নতুন রিলিজ উপলভ্য হলে azd সতর্ক করে, আর আপনি এই কমান্ড দিয়ে বর্তমান বিল্ড যাচাই করতে পারেন:
```bash
azd version
```

### ম্যানুয়ালি হালনাগাদ

**Windows (winget):**
```cmd
winget upgrade microsoft.azd
```

**macOS (Homebrew):**
```bash
brew upgrade azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

## 💡 প্রায়শই জিজ্ঞাসিত প্রশ্ন

<details>
<summary><strong>azd এবং az CLI-এর মধ্যে পার্থক্য কী?</strong></summary>

**Azure CLI (az)**: আলাদা আলাদা Azure রিসোর্স পরিচালনার নিম্ন-স্তরের টুল
- `az webapp create`, `az storage account create`
- একবারে একটি রিসোর্স
- ইনফ্রাস্ট্রাকচার পরিচালনায় গুরুত্ব

**Azure Developer CLI (azd)**: সম্পূর্ণ অ্যাপ্লিকেশন ডিপ্লয়মেন্টের উচ্চ-স্তরের টুল
- `azd up` সব রিসোর্সসহ সম্পূর্ণ অ্যাপ ডিপ্লয় করে
- টেমপ্লেটভিত্তিক কর্মপ্রবাহ
- ডেভেলপারদের উৎপাদনশীলতায় গুরুত্ব

**এগুলো স্বতন্ত্র**: azd ডিফল্টভাবে নিজস্ব প্রমাণীকরণ ব্যবহার করে। শুধু `az` কমান্ডের জন্য Azure CLI ইনস্টল করে সাইন ইন করুন, অথবা স্পষ্টভাবে `azd config set auth.useAzCliAuth true`.
</details>

<details>
<summary><strong>বিদ্যমান Azure রিসোর্সের সঙ্গে azd ব্যবহার করতে পারি?</strong></summary>

হ্যাঁ! আপনি যা করতে পারেন:
1. বিদ্যমান রিসোর্স azd পরিবেশে ইমপোর্ট করতে পারেন
2. আপনার Bicep টেমপ্লেটে বিদ্যমান রিসোর্সের উল্লেখ করতে পারেন
3. বিদ্যমান ইনফ্রাস্ট্রাকচারের পাশাপাশি নতুন ডিপ্লয়মেন্টের জন্য azd ব্যবহার করতে পারেন

বিস্তারিত জানতে দেখুন [কনফিগারেশন নির্দেশিকা](../chapter-03-configuration/configuration.md) .
</details>

<details>
<summary><strong>Azure Government বা Azure China-তে azd কাজ করে?</strong></summary>

হ্যাঁ, ক্লাউডটি কনফিগার করুন:
```bash
# Azure Government (azd)
azd config set cloud.name AzureUSGovernment
azd auth login

# Azure China (alternative)
azd config set cloud.name AzureChinaCloud
azd auth login
```

আপনি Azure CLI-ও ব্যবহার করলে, আলাদাভাবে কনফিগার করুন `az cloud set --name ...` । ক্লাউডভেদে টেমপ্লেট সার্ভিস ও মডেলের প্রাপ্যতা ভিন্ন হয়।
</details>

<details>
<summary><strong>CI/CD পাইপলাইনে azd ব্যবহার করা যায়?</strong></summary>

অবশ্যই! azd স্বয়ংক্রিয় ব্যবহারের জন্য তৈরি:
- GitHub Actions ইন্টিগ্রেশন
- Azure DevOps সমর্থন
- সার্ভিস প্রিন্সিপাল প্রমাণীকরণ
- ইন্টারঅ্যাকশনবিহীন মোড

দেখুন [ডিপ্লয়মেন্ট নির্দেশিকা](../chapter-04-infrastructure/deployment-guide.md) CI/CD পদ্ধতির জন্য।
</details>

<details>
<summary><strong>azd ব্যবহার করতে কত খরচ হয়?</strong></summary>

azd নিজেই **সম্পূর্ণ বিনামূল্যের** ও ওপেন সোর্স। আপনাকে শুধু এগুলোর জন্য অর্থ দিতে হবে:
- আপনার ডিপ্লয় করা Azure রিসোর্স
- Azure ব্যবহারের খরচ (কম্পিউট, স্টোরেজ ইত্যাদি)

ব্যবহার করুন `azd provision --preview` প্রস্তাবিত রিসোর্সগুলো পরিদর্শন করতে, তারপর এগুলোর খরচ হিসাব করুন [Azure Pricing Calculator](https://azure.microsoft.com/pricing/calculator/)। প্রিভিউতে মূল্য হিসাব করা হয় না।
</details>

## পরবর্তী ধাপ

1. **প্রমাণীকরণ সম্পূর্ণ করুন**: নিশ্চিত করুন যে আপনার Azure সাবস্ক্রিপশনে অ্যাক্সেস আছে
2. **আপনার প্রথম ডিপ্লয়মেন্ট চেষ্টা করুন**: অনুসরণ করুন [প্রথম প্রকল্প নির্দেশিকা](first-project.md)
3. **টেমপ্লেট দেখুন**: এই কমান্ড দিয়ে উপলব্ধ টেমপ্লেট দেখুন `azd template list`
4. **আপনার IDE কনফিগার করুন**: আপনার উন্নয়ন পরিবেশ প্রস্তুত করুন

## সহায়তা

সমস্যার সম্মুখীন হলে:
- [অফিশিয়াল নথিপত্র](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [সমস্যা জানান](https://github.com/Azure/azure-dev/issues)
- [কমিউনিটি আলোচনা](https://github.com/Azure/azure-dev/discussions)
- [Azure সহায়তা](https://azure.microsoft.com/support/)
- [**Azure Agent Skills**](https://skills.sh/microsoft/github-copilot-for-azure) - আপনার এডিটরে সরাসরি Azure কমান্ডের নির্দেশনা পান `npx skills add microsoft/github-copilot-for-azure`

---

**অধ্যায় নেভিগেশন:**
- **📚 কোর্সের মূল পৃষ্ঠা**: [নতুনদের জন্য AZD](../../README.md)
- **📖 বর্তমান অধ্যায়**: অধ্যায় ১ - ভিত্তি ও দ্রুত শুরু
- **⬅️ পূর্ববর্তী**: [AZD-এর প্রাথমিক বিষয়](azd-basics.md) 
- **➡️ পরবর্তী**: [আপনার প্রথম প্রকল্প](first-project.md)
- **🚀 পরবর্তী অধ্যায়**: [অধ্যায় ২: AI-প্রথম উন্নয়ন](../chapter-02-ai-development/microsoft-foundry-integration.md)

**✅ ইনস্টলেশন সম্পূর্ণ!** এগিয়ে যান [আপনার প্রথম প্রকল্প](first-project.md) azd দিয়ে তৈরি করা শুরু করতে।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->