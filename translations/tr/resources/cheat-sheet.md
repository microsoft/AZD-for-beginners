# Komut Hile Sayfası - Temel AZD Komutları

**Tüm Bölümler İçin Hızlı Başvuru**
- **📚 Kurs Ana Sayfası**: [Yeni Başlayanlar İçin AZD](../README.md)
- **📖 Hızlı Başlangıç**: [Bölüm 1: Temeller ve Hızlı Başlangıç](../README.md#-chapter-1-foundation--quick-start)
- **🤖 AI Komutları**: [Bölüm 2: AI Öncelikli Geliştirme](../README.md#-chapter-2-ai-first-development-recommended-for-ai-developers)
- **🔧 İleri Düzey**: [Bölüm 4: Kod Olarak Altyapı](../README.md#️-chapter-4-infrastructure-as-code--deployment)

## Giriş

Bu kapsamlı hile sayfası, en sık kullanılan Azure Developer CLI komutları için kategoriye göre düzenlenmiş ve pratik örneklerle desteklenmiş hızlı bir başvuru kaynağı sunar. Geliştirme, sorun giderme ve azd projeleriyle günlük işlemler sırasında hızlıca başvurmak için idealdir.

## Öğrenme Hedefleri

Bu hile sayfasını kullanarak:
- Temel Azure Developer CLI komutlarına ve söz dizimine anında erişebileceksiniz
- Komutların işlevsel kategorilere ve kullanım senaryolarına göre nasıl düzenlendiğini anlayacaksınız
- Yaygın geliştirme ve dağıtım senaryolarına yönelik pratik örneklere başvurabileceksiniz
- Sorunları hızla çözmek için sorun giderme komutlarına erişebileceksiniz
- Gelişmiş yapılandırma ve özelleştirme seçeneklerini verimli biçimde bulabileceksiniz
- Ortam yönetimi ve çoklu ortam iş akışlarına yönelik komutları bulabileceksiniz

## Öğrenme Çıktıları

Bu hile sayfasına düzenli olarak başvurduğunuzda şunları yapabileceksiniz:
- Tam belgelere başvurmadan azd komutlarını güvenle çalıştırabileceksiniz
- Uygun tanılama komutlarını kullanarak yaygın sorunları hızla çözebileceksiniz
- Birden çok ortamı ve dağıtım senaryosunu verimli biçimde yönetebileceksiniz
- Gerektiğinde gelişmiş azd özelliklerini ve yapılandırma seçeneklerini uygulayabileceksiniz
- Sistematik komut dizilerini kullanarak dağıtım sorunlarını giderebileceksiniz
- azd kısayollarını ve seçeneklerini etkili kullanarak iş akışlarını iyileştirebileceksiniz

## Başlangıç Komutları

### Kimlik Doğrulama
```bash
# Login to Azure via AZD
azd auth login

# Optional: login separately for exercises or hooks that run Azure CLI
az login

# Check Azure CLI's current account (not AZD's login)
az account show

# Set default subscription
az account set --subscription "your-subscription-id"
azd config set defaults.subscription "your-subscription-id"

# Logout from AZD
azd auth logout

# Logout from Azure CLI
az logout
```

### Proje Başlatma
```bash
# Browse available templates
azd template list

# Initialize from a template in the current empty directory (alternatives)
azd init --template todo-nodejs-mongo .
azd init --template <template-name> .

# Initialize in current directory
azd init .

# Initialize with custom name
azd init --template todo-nodejs-mongo my-awesome-app
cd my-awesome-app
```

## Temel Dağıtım Komutları

### Eksiksiz Dağıtım İş Akışı
```bash
# Deploy everything (provision + deploy)
azd up

# Deploy with confirmation prompts disabled
azd up --no-prompt

# Deploy to specific environment
azd up --environment production

# Persist the region before deployment
azd env set AZURE_LOCATION westus2
azd up
```

### Yalnızca Altyapı
```bash
# Provision Azure resources
azd provision

# 🧪 Preview infrastructure changes
azd provision --preview
# Uses provider-specific planning (Bicep what-if / Terraform plan)
# It can require Azure reads and can run configured lifecycle hooks
```

### Yalnızca Uygulama
```bash
# Deploy application code
azd deploy

# Deploy specific service
azd deploy web
azd deploy api

# Deploy all services
azd deploy --all
```

### Derleme ve Paketleme
```bash
# Restore (download) application dependencies
azd restore

# Restore a specific service
azd restore api

# Build a deployable artifact without deploying
azd package

# Build specific service
azd package api
```

> **`azd restore`** uygulamanızın bağımlılıklarını indirir (npm, pip, NuGet, Maven vb.). Bu işlem otomatik olarak şu komutlar sırasında çalışır: `azd package` ve `azd deploy`, bu nedenle doğrudan nadiren çağırmanız gerekir; bağımlılıkları önceden almak için elle çalıştırın (örneğin, CI önbelleğini önceden doldurmak veya daha sonra çevrimdışı çalışmak için).

> **`azd package`** uygulama hizmetini dağıtmadan dağıtıma hazır bir yapıt hazırlar. Davranış dile ve barındırma ortamına bağlıdır: kapsayıcı paketleme, Azure uzaktan derlemelerini kullanıp görüntüleri bir kayıt defterine yayımlayabilir; dolayısıyla bu işlem mutlaka çevrimdışı gerçekleşmez veya Azure'da hiçbir değişiklik yapmadan tamamlanmaz. `azd deploy` otomatik olarak paketleme yapabilir; bir yapıta veya derleme denetimine ihtiyacınız olduğunda ayrı bir paketleme adımı kullanın.


## 🌍 Ortam Yönetimi

### Ortam İşlemleri
```bash
# List all environments
azd env list

# Create new environment
azd env new development
azd env new staging --location westus2

# Select environment
azd env select production

# Show available environments
azd env list

# Refresh environment state
azd env refresh
```

### Ortam Değişkenleri
```bash
# Set environment variable
azd env set LOG_LEVEL info
azd env set DEBUG true

# Get environment variable
azd env get-value LOG_LEVEL

# List all environment variables
azd env get-values

# Remove environment variable (beta in AZD 1.37.0+)
azd env unset DEBUG
```

Ortam dosyaları düz metindir. Şunu `azd env set` gizli bilgileri depolamak için kullanmayın; uygun olduğunda Key Vault başvurularını veya yönetilen kimliği kullanın.

## ⚙️ Yapılandırma Komutları

### Genel Yapılandırma
```bash
# List all configuration
azd config show

# Set global defaults
azd config set defaults.location eastus2
azd config set defaults.subscription "sub-id"

# Remove configuration
azd config unset defaults.location

# Reset all configuration
azd config reset
```

### Proje Yapılandırması
```bash
# Inspect user configuration (this is not azure.yaml validation)
azd config show

# Show project information
azd show

# Get service endpoints
azd show --output json
```

## 📊 İzleme ve Tanılama

### İzleme Panosu
```bash
# Open Azure portal monitoring dashboard
azd monitor

# Open Application Insights live metrics
azd monitor --live

# Open Application Insights logs blade
azd monitor --logs

# Open Application Insights overview
azd monitor --overview
```

Application Insights şablon tarafından yapılandırılmalıdır. AZD Live Metrics seçeneği şu anda Python uygulamalarında desteklenmiyor; bunun yerine genel bakışı, günlükleri veya örnekte belgelenen izleme iş akışını kullanın.

### Kapsayıcı Günlüklerini Görüntüleme
```bash
# View logs via Azure CLI (for Container Apps)
az containerapp logs show --name <app-name> --resource-group <rg-name>

# Follow logs in real-time
az containerapp logs show --name <app-name> --resource-group <rg-name> --follow

# View logs from Azure Portal
azd monitor --logs
```

### Log Analytics Sorguları
```bash
# Access Log Analytics via Azure Portal
azd monitor --logs

# Query logs using Azure CLI
az monitor log-analytics query \
  --workspace <workspace-id> \
  --analytics-query "AppTraces | where TimeGenerated > ago(1h)"
```

## 🛠️ Bakım Komutları

### Temizleme
```bash
# Remove all Azure resources
azd down

# Force delete without confirmation
azd down --force

# Purge soft-deleted resources
azd down --purge

# Complete cleanup
azd down --force --purge
```

### Güncellemeler
```bash
# Check for azd updates
azd version

# Get current version
azd version

# View current configuration
azd config show
```

## 🔧 Gelişmiş Komutlar

### İşlem Hattı ve CI/CD
```bash
# Configure GitHub Actions
azd pipeline config

# Configure Azure DevOps
azd pipeline config --provider azdo

# Inspect supported pipeline configuration options
azd pipeline config --help
```

### Altyapı Yönetimi
```bash
# Generate infrastructure templates
azd infra generate

# 🧪 Infrastructure Preview & Planning
azd provision --preview
# Simulates infrastructure provisioning without deploying
# Analyzes Bicep/Terraform templates and shows:
# - Resources to be added (green +)
# - Resources to be modified (yellow ~) 
# - Resources to be deleted (red -)
# Review provider behavior and configured hooks before treating preview as read-only

# Inspect supported infrastructure operations
azd infra --help
```

### Proje Bilgileri
```bash
# Show project status and endpoints
azd show

# Show detailed project info as JSON
azd show --output json

# Get service endpoints
azd show --output json | jq '.services'
```

## 🤖 AI ve Eklenti Komutları

### AZD Eklentileri

Foundry GA başvurusu 2026-11-09 tarihinde güncellendi: `microsoft.foundry` 1.0 paketi, şu tarihte duyuruldu: [5 Kasım 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Şunu kullanın: `azd >= 1.37.0`; bileşenlerin sürümleri birbirinden bağımsızdır ve isteğe bağlı önizleme özelliklerinin durumu kendilerine özgüdür.

```bash
# List all available extensions (including AI)
azd extension list

# Check/update the core CLI before updating extensions
azd version
azd update

# Install the GA bundle (agents, connections, inspector, projects,
# routines, skills, and toolboxes)
azd ext install microsoft.foundry

# Install the separate evaluations extension
azd extension install azure.ai.evaluations

# Install the fine-tuning extension
azd extension install azure.ai.finetune

# Install the custom models extension
azd extension install azure.ai.models

# Inspect installed versions and upgrade the bundle
azd ext list --installed
azd ext upgrade microsoft.foundry
```

Paket; değerlendirmeleri, veri kümelerini, ince ayarı veya özel modelleri içermez. Ayrı temel eklentileri yükleme desteği devam etmektedir. Çalıştırılabilir bir örnek için şu kaynağı izleyin: [GA barındırılan aracı adım adım kılavuzu](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) Python 3.13+, güncel uv, izinler ve model kotasını içeren çalıştırılabilir bir örnek için.

### AI Aracısı Komutları
```bash
# Initialize an agent project interactively
azd ai agent init

# Or adopt a current azure.yaml agent project template
azd ai agent init --template <path-to-azure.yaml>

# Target a specific Foundry project
azd ai agent init --template <path-to-azure.yaml> --project-id <foundry-project-id>

# Adopt into a specified directory, then follow the printed cd next step
azd ai agent init --template <path-to-azure.yaml> --src ./agents/my-agent

# For a code-based hosted agent, add --deploy-mode code during init
# Review azure.yaml, then provision before running locally
azd provision
azd ai agent run

# In a second terminal in the same project directory
azd ai agent invoke --local "Explain how this agent is deployed."

# Upload source for a remote Foundry build (code mode)
azd deploy

# Test a deployed agent (prints latency + time-to-first-byte)
azd ai agent invoke

# Show the live endpoint configuration
azd ai agent endpoint show

# Review hosted-agent changes, stream logs, or diagnose permissions
azd deploy --preview
azd ai agent monitor --follow
azd ai agent doctor

# Download the deployed source of a code-based hosted agent
azd ai agent code download

# Delete a hosted agent and all its versions (--force ends active sessions)
azd ai agent delete --force
```

`--template`/`-t` kullanımdan kaldırılmış yazım biçiminin yerini alır; eski bildirim dosyalarının geçirilmesi gerekir. Güncel bir agent-init `--manifest`/`-m` seçeneği yoktur. Yönetilen harness, ses ve uzun süreli önizleme özellikleri için bağımsız kabuk `--host containerapp` CI ortamı katılım ayarları gerekir; bkz./AI CLI başvurusu [AI CLI başvurusu](../docs/chapter-08-production/production-ai-practices.md#optional-preview-features).

Yerel testlerde Azure model dağıtımları kullanılır ve ücret uygulanır. Temizlemek için, `azd down` yeni oluşturulmuş bir Foundry projesinin kaynak grubunu siler, ancak yeniden kullanılan projelerin kaynaklarını olduğu gibi bırakır; yalnızca size ait olan ve istemediğiniz kaynakları ayrıca kaldırın.

### AI Değerlendirmeleri ve İyileştirme
```bash
# Generate and review a draft dataset and rubric (Dataset and evaluator / Turn)
azd ai eval generate

# In the initialized agent project, select those assets and a judge model
azd ai eval init --name quality

# Register datasets/evaluators/eval groups, then run and inspect results
azd up
azd ai eval run start --eval quality --wait
azd ai eval run list
azd ai eval run show <run-id>
azd ai eval run output list <run-id>

# Reuse a compatible turn-level dataset evaluation for optimization
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

Agents beta.22, eski değerlendirme komutlarının yerine şunu getirdi: `azd ai eval` şuradan `azure.ai.evaluations`. Yeni değerlendirme yapılandırmalarında camelCase anahtarları kullanılır. İyileştirme `--config` bağımsız bir iyileştirme API isteği alır; **eski** olan `eval.yaml` veya yeni `azure.eval.yaml`değil; değerlendirmeyi yeniden kullanmak için şunu kullanın: `--eval`/`--eval-config` Değerlendirmeyi yeniden kullanmak için. Bkz. [değerlendirme kurulumu](../docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) ve [iyileştirme geçişi](../docs/chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

### Foundry CI/CD
```bash
# After a successful local deployment, generate and review the pipeline
azd up
azd pipeline config

# Runner steps: install extensions, authenticate, then deploy
azd ext install microsoft.foundry azure.ai.evaluations
# Keep the generated OIDC sign-in and environment settings here
azd up --no-prompt
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

Çalıştırıcı parçası eksiksiz bir iş akışı değildir. İncelenmiş değerlendirme yapılandırmasını ve gizli olmayan varlıkları kaydedin; veri kümesi için erişim izni verin/değerlendiriciye/modele erişim verin ve her aşama için bir ortam kullanın. Bkz. [kimliği doğrulanmış CI/CD örneği](../docs/chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration).

### MCP Sunucusu (Alfa)
```bash
# Start the MCP server for your project
azd mcp start

# Manage tool consent for MCP operations
azd copilot consent list
```

### Altyapı Oluşturma
```bash
# Generate IaC files from your project definition
azd infra generate

# Inspect supported infrastructure operations
azd infra --help
```

---

## 🎯 Hızlı İş Akışları

### Geliştirme İş Akışı
```bash
# Start a new project in an explicit directory
azd init --template todo-nodejs-mongo my-project
cd my-project

# Deploy to development
azd env new dev
azd up

# Make changes and redeploy
azd deploy

# Open monitoring dashboard
azd monitor --live
```

### Çoklu Ortam İş Akışı
```bash
# Set up environments
azd env new dev
azd env new staging  
azd env new production

# Deploy to dev
azd env select dev
azd up

# Test and promote to staging
azd env select staging
azd up

# Deploy to production
azd env select production
azd up
```

### Sorun Giderme İş Akışı
```bash
# Check deployment status
azd show --debug

# Validate configuration
azd config show

# Open monitoring dashboard for logs
azd monitor --logs

# Check resource status
azd show --output json
```

## 🔍 Hata Ayıklama Komutları

### Hata Ayıklama Bilgileri
```bash
# Enable debug output for a command
azd <command> --debug

# Disable telemetry for cleaner output
export AZURE_DEV_COLLECT_TELEMETRY=no

# Check current configuration
azd config show

# Reauthenticate AZD if needed (Azure CLI has a separate login)
azd auth login
```

### Şablon Hata Ayıklama
```bash
# List available templates with details
azd template list --output json

# Show template information
azd template show <template-name>

# Inspect supported template operations
azd template --help
```

## 📁 Dosya ve Dizin Komutları

### Proje Yapısı
```bash
# Show current directory structure
tree /f  # Windows
find . -type f  # Linux/macOS

# Navigate to your project's directory
cd /path/to/your/project

# Show azd configuration directory
echo $AZD_CONFIG_DIR  # Usually ~/.azd
```

## 🎨 Çıktı Biçimlendirme

### JSON Çıktısı
```bash
# Get JSON output for scripting
azd show --output json
azd env list --output json
azd config show --output json

# Parse with jq
azd show --output json | jq -r '.services.web.ingressUrl'
azd env get-values --output json | jq -r '.DATABASE_URL'
```

### Tablo Çıktısı
```bash
# Human-readable environment table
azd env list

# View deployed services
azd show --output json | jq '.services | keys'
```

## 🔧 Yaygın Komut Birleşimleri

### Sağlık Denetimi Betiği
```bash
#!/bin/bash
# Quick health check
azd show
azd env get-values
azd monitor --logs
```

### Dağıtım Doğrulaması
```bash
#!/bin/bash
# Pre-deployment validation
azd show
azd provision --preview  # Preview changes before deploying
az account show
```

### Ortam Karşılaştırması
```bash
#!/bin/bash
# Compare environments
for env in dev staging production; do
    echo "=== $env ==="
    azd show --environment "$env" --output json | jq '.services'
done
```

### Kaynak Temizleme Betiği
```bash
#!/bin/bash
# Review environments, then explicitly select the one to remove
azd env list
azd down --environment <environment-name>
```

## 📝 Ortam Değişkenleri

### Yaygın Ortam Değişkenleri
```bash
# Azure configuration
export AZURE_SUBSCRIPTION_ID="your-subscription-id"
export AZURE_LOCATION="eastus2"
export AZURE_ENV_NAME="development"

# AZD configuration
export AZURE_DEV_COLLECT_TELEMETRY=no
export AZD_CONFIG_DIR="$HOME/.azd"

# Application configuration
export NODE_ENV="production"
export LOG_LEVEL="info"
```

## 🚨 Acil Durum Komutları

### Hızlı Düzeltmeler
```bash
# Reauthenticate AZD without changing Azure CLI's account cache
azd auth login

# Force refresh environment
azd env refresh

# Redeploy all services
azd deploy

# Check deployment status
azd show --output json
```

### Kurtarma Komutları
```bash
# Inspect before retrying; deletion/purge is not a routine recovery step
azd show
azd provision --debug

# Reprovision infrastructure only
azd provision

# Redeploy application only
azd deploy
```

## 💡 Profesyonel İpuçları

### Daha Hızlı İş Akışı İçin Takma Adlar
```bash
# Add to your .bashrc or .zshrc
alias azdup='azd up'
alias azdm='azd monitor --live'
alias azds='azd show --output json'
alias azde='azd env'
```

### İşlev Kısayolları
```bash
# Quick environment switching
azd-env() {
    azd env select "$1" && azd show
}

# Quick deployment with monitoring
azd-deploy-watch() {
    azd deploy "$1" && azd monitor --overview
}

# Environment status
azd-status() {
    echo "Current environment:"
    azd env get-values
    echo "Services:"
    azd show --output json | jq -r '.services | keys[]'
}
```

## 📖 Yardım ve Belgeler

### Yardım Alma
```bash
# General help
azd --help
azd help

# Command-specific help
azd up --help
azd env --help
azd config --help

# Show version and build info
azd version
azd version --output json
```

### Belge Bağlantıları
```bash
# Open documentation in browser
azd docs

# Show template documentation
azd template show <template-name> --docs
```

---

**İpucu**: Bu hile sayfasını yer imlerinize ekleyin ve `Ctrl+F` ihtiyacınız olan komutları hızla bulmak için kullanın!

---

**Gezinme**
- **Önceki Ders**: [Ön Uçuş Denetimleri](../docs/chapter-06-pre-deployment/preflight-checks.md)
- **Sonraki Ders**: [Sözlük](glossary.md)

---

> **💡 Düzenleyicinizde Azure komutlarıyla ilgili yardım mı istiyorsunuz?** Şunu yükleyin: [Microsoft Azure Agent Skills](https://skills.sh/microsoft/github-copilot-for-azure) ile birlikte `npx skills add microsoft/github-copilot-for-azure` — AI, Foundry, dağıtım, tanılama ve daha fazlası için 37 beceri.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->