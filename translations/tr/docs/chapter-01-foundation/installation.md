# Kurulum ve Yapılandırma Kılavuzu

**Bölüm Gezintisi:**
- **📚 Kursun Ana Sayfası**: [Yeni Başlayanlar İçin AZD](../../README.md)
- **📖 Geçerli Bölüm**: Bölüm 1 &#45; Temeller ve Hızlı Başlangıç
- **⬅️ Önceki**: [AZD&#39;nin Temelleri](azd-basics.md)
- **➡️ Sonraki**: [İlk Projeniz](first-project.md)
- **🚀 Sonraki Bölüm**: [Bölüm 2&#58; Yapay Zekâ Öncelikli Geliştirme](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Giriş

Bu kapsamlı kılavuz, Azure Developer CLI&#39;ı yükleme ve yapılandırma sürecinde size adım adım yol gösterecek (azd) sisteminizde&#46; Azure dağıtımları için geliştirme ortamınızı hazırlamak üzere farklı işletim sistemlerine yönelik çeşitli yükleme yöntemlerini, kimlik doğrulama kurulumunu ve ilk yapılandırmayı öğreneceksiniz&#46;

## Öğrenme Hedefleri

Bu dersin sonunda şunları yapabileceksiniz&#58;
- Azure Developer CLI&#39;ı işletim sisteminize başarıyla yüklemek
- Birden çok yöntem kullanarak Azure kimlik doğrulamasını yapılandırmak
- Gerekli ön koşullarla geliştirme ortamınızı kurmak
- Farklı yükleme seçeneklerini ve her birinin ne zaman kullanılacağını anlamak
- Yaygın yükleme ve kurulum sorunlarını gidermek

## Öğrenme Çıktıları

Bu dersi tamamladıktan sonra şunları yapabileceksiniz&#58;
- Platformunuza uygun yöntemi kullanarak azd&#39;yi yüklemek
- azd auth login kullanarak Azure&#39;da kimlik doğrulaması yapmak
- Yüklemenizi doğrulamak ve temel azd komutlarını sınamak
- azd&#39;yi verimli kullanmak için geliştirme ortamınızı yapılandırmak
- Yaygın yükleme sorunlarını bağımsız olarak çözmek

Bu kılavuz, işletim sisteminiz veya geliştirme ortamınız ne olursa olsun Azure Developer CLI&#39;ı sisteminize yükleyip yapılandırmanıza yardımcı olacaktır&#46;

## Ön Koşullar

azd&#39;yi yüklemeden önce aşağıdakilere sahip olduğunuzdan emin olun&#58;
- **Azure aboneliği** - [Ücretsiz hesap oluşturun](https://azure.microsoft.com/free/)
- **Azure CLI** (isteğe bağlı) &#45; Açıkça çalıştıran örnekler için `az`; azd kimlik doğrulamasını bağımsız olarak yapar
- **Git** &#45; Şablonları kopyalamak ve sürüm denetimi için
- **Docker** (isteğe bağlı) &#45; Kapsayıcılı uygulamalar için

**Bölüm 2 Foundry GA yolu:** AZD&#39;yi kullanın **1&#46;37&#46;0 veya sonraki bir sürümünü**, paketini yüklemek için kullanın ve `azd ext install microsoft.foundry`Python **3.13+** ile güncel **uv** barındırılan aracı örneği için kullanın&#46; Kod dağıtım modu derlemeyi uzaktan yapar; bu nedenle yerel Docker derlemesi gerekmez&#46; Foundry izinleri, bölgesel model kullanılabilirliği ve kota yine gereklidir; bkz&#46; [barındırılan aracı kurulumu](../chapter-02-ai-development/microsoft-foundry-integration.md#1-prepare-and-initialize).

## Yükleme Yöntemleri

### Windows

#### 1&#46; Seçenek&#58; Windows Paket Yöneticisi (Önerilen)
```cmd
winget install microsoft.azd
```

#### 2&#46; Seçenek&#58; PowerShell Yükleme Betiği
```powershell
# Useful when winget is unavailable
powershell -ex AllSigned -c "Invoke-RestMethod 'https://aka.ms/install-azd.ps1' | Invoke-Expression"
```

#### 3&#46; Seçenek&#58; Chocolatey
```cmd
choco install azd
```

#### 4&#46; Seçenek&#58; Elle Yükleme
1. En son sürümü şuradan indirin&#58; [GitHub](https://github.com/Azure/azure-dev/releases)
2. Şuraya çıkarın&#58; `C:\Program Files\azd\`
3. PATH ortam değişkenine ekleyin

### macOS

#### 1&#46; Seçenek&#58; Homebrew (Önerilen)
```bash
brew tap azure/azd
brew install azd
```

#### 2&#46; Seçenek&#58; Yükleme Betiği
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### 3&#46; Seçenek&#58; Elle Yükleme
macOS mimarinize uygun arşivi şuradaki [sürüm varlıklarından](https://github.com/Azure/azure-dev/releases)indirin, arşivi çıkarın ve `azd` ikilisini `PATH`.

### Linux

#### 1&#46; Seçenek&#58; Yükleme Betiği (Önerilen)
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### 2&#46; Seçenek&#58; Paket Yöneticileri

**Sürüm varlıklarından elle yükleme:**
```bash
# Download the latest archive for your Linux architecture from:
# https://github.com/Azure/azure-dev/releases
# Then extract it and add the azd binary to your PATH.
```

### GitHub Codespaces

Bazı Codespaces ve geliştirme kapsayıcısı ortamlarında `azd`önceden bulunur; ancak bunu varsaymak yerine doğrulamanız gerekir&#58;

```bash
azd version
```

Eğer `azd` yüklü değilse, ortam için standart betiği kullanarak yükleyin&#46;

### Docker

```bash
# Run azd in a container
docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest

# Create an alias for easier use
alias azd='docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest azd'
```

Bu geçici kapsayıcı, çalıştırmalar arasında oturum açma durumunu korumaz&#46; Tekrarlanan dağıtımlar için [geliştirme kapsayıcısı kurulumunu](dev-containers.md)kullanın; kapsayıcı derlemeleri ayrıca kapsayıcının içinden erişilebilen bir Docker arka plan programı gerektirir&#46;

## ✅ Yüklemeyi Doğrulayın

Yüklemeden sonra azd&#39;nin düzgün çalıştığını doğrulayın&#58;

```bash
# Check version
azd version

# View help
azd --help

# List available templates
azd template list
```

Beklenen çıktı&#58;
```
azd version 1.x.x (commit xxxxxx)
```

**Not**: Gerçek sürüm numarası değişiklik gösterecektir&#46; En son sürüm için [Azure Developer CLI sürümlerine](https://github.com/Azure/azure-dev/releases) bakın&#46;

**✅ Yükleme Başarısı Kontrol Listesi:**
- [ ] `azd version` sürüm numarasını hatasız gösterir
- [ ] `azd --help` komut belgelerini görüntüler
- [ ] `azd template list` kullanılabilir şablonları gösterir
- [ ] Bir test dizini oluşturup şu komutu çalıştırabilirsiniz&#58; `azd init` başarıyla

**Tüm kontroller başarılıysa, devam etmeye hazırsınız&#58; [İlk Projeniz](first-project.md)!**

## Kimlik Doğrulama Kurulumu

### Yeni Başlayanlar İçin Önerilen Kurulum

AZD öncelikli iş akışlarında oturum açmak için `azd auth login`.

```bash
# Required for AZD commands such as azd up
azd auth login

# Verify AZD authentication status
azd auth login --check-status
```

Ders boyunca Azure CLI komutlarını kendiniz çalıştırmayı planlıyorsanız Azure CLI oturum açma yöntemini kullanın&#46; `az` komutlarını kendiniz çalıştıracaksanız&#46;

### Azure CLI Kimlik Doğrulaması (İsteğe bağlı)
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

### Hangi Oturum Açma Akışını Kullanmalısınız?

- Kullanımı `azd auth login` yeni başlayanlara yönelik AZD yolunu izliyor ve çoğunlukla `azd` komutlarını çalıştırıyorsanız&#46;
- Şunu da kullanın&#58; `az login` gibi Azure CLI komutlarını çalıştırmak `az account show` veya kaynakları doğrudan incelemek istiyorsanız&#46;
- Bir alıştırmada hem `azd` hem de `az` komutları yer alıyorsa, başlangıçta her iki oturum açma komutunu da bir kez çalıştırın&#46;

### Cihaz Kodu ile Kimlik Doğrulaması
Başsız bir sistem kullanıyorsanız veya tarayıcı sorunları yaşıyorsanız&#58;
```bash
azd auth login --use-device-code
```

### Hizmet Sorumlusu (CI/CD)
Otomatikleştirilmiş ortamlar için&#58;
```bash
azd auth login \
  --client-id "<client-id>" \
  --client-secret "<client-secret>" \
  --tenant-id "<tenant-id>"
```

### Kurulumunuzun Tümünü Doğrulayın

1&#46; Bölüme başlamadan önce hızlı bir hazırlık kontrolü yapmak isterseniz&#58;

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

## Yapılandırma

### Genel Yapılandırma
```bash
# Set default subscription
azd config set defaults.subscription "<subscription-id>"

# Set default location
azd config set defaults.location eastus2

# View all configuration
azd config show
```

### Ortam Değişkenleri
Kabuk profilinize ekleyin (`.bashrc`, `.zshrc`, `.profile`):
```bash
# Azure configuration
export AZURE_SUBSCRIPTION_ID="your-subscription-id"
export AZURE_LOCATION="eastus2"

# Enable diagnostics per command rather than relying on undocumented variables
azd version --debug
```

## IDE Entegrasyonu

### Visual Studio Code
Azure Developer CLI uzantısını yükleyin&#58;
1. VS Code&#39;u açın
2. Uzantılar&#39;a gidin (Ctrl+Shift+X)
3. &#34;Azure Developer CLI&#34; için arama yapın
4. Uzantıyı yükleyin

Özellikler&#58;
- azure&#46;yaml için IntelliSense
- Entegre terminal komutları
- Şablonlara göz atma
- Dağıtım izleme

### GitHub Codespaces
Bir `.devcontainer/devcontainer.json`:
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
1. Azure eklentisini yükleyin
2. Azure kimlik bilgilerini yapılandırın
3. azd komutları için entegre terminali kullanın

## 🐛 Yükleme Sorunlarını Giderme

### Yaygın Sorunlar

#### İzin Reddedildi (Windows)
```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### PATH Sorunları
azd&#39;yi PATH&#39;inize elle ekleyin&#58;

**Windows:**
```cmd
setx PATH "%PATH%;C:\Program Files\azd\"
```

**macOS/Linux:**
```bash
echo 'export PATH=$PATH:/usr/local/bin' >> ~/.bashrc
source ~/.bashrc
```

#### Ağ/Ara Sunucu Sorunları
```bash
# Configure standard proxy environment variables for the current Bash session
export HTTP_PROXY="http://proxy:8080"
export HTTPS_PROXY="http://proxy:8080"
# Use your organization's trusted CA configuration; do not disable TLS validation.
```

#### Sürüm Çakışmaları
```bash
# Remove old installations
# Windows: winget uninstall microsoft.azd
# macOS: brew uninstall azd
# Linux: remove the previous azd binary or symlink before reinstalling

# Clean configuration
rm -rf ~/.azd
```

### Daha Fazla Yardım Alma
```bash
# Enable debug logging
azd show --debug

# View current configuration
azd config show

# View current deployment status
azd show
```

## azd&#39;yi Güncelleme

### Güncellemeleri Denetleme
azd, daha yeni bir sürüm kullanıma sunulduğunda sizi uyarır; ayrıca mevcut derlemenizi şu komutla doğrulayabilirsiniz&#58;
```bash
azd version
```

### Elle Güncelleme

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

## 💡 Sık Sorulan Sorular

<details>
<summary><strong>azd ile az CLI arasındaki fark nedir?</strong></summary>

**Azure CLI (az)**: Tek tek Azure kaynaklarını yönetmeye yönelik düşük seviyeli araç
- `az webapp create`, `az storage account create`
- Her seferinde bir kaynak
- Altyapı yönetimine odaklanır

**Azure Developer CLI (azd)**: Uygulamaların eksiksiz dağıtımına yönelik üst düzey araç
- `azd up` tüm kaynaklarıyla birlikte uygulamanın tamamını dağıtır
- Şablon tabanlı iş akışları
- Geliştirici verimliliğine odaklanır

**Birbirlerinden bağımsızdırlar**: azd varsayılan olarak kendi kimlik doğrulamasını kullanır&#46; Azure CLI&#39;ı yalnızca şu komutlar için yükleyip oturum açın&#58; `az` komutları veya açıkça etkinleştirin `azd config set auth.useAzCliAuth true`.
</details>

<details>
<summary><strong>azd&#39;yi mevcut Azure kaynaklarıyla kullanabilir miyim?</strong></summary>

Evet! Şunları yapabilirsiniz&#58;
1. Mevcut kaynakları azd ortamlarına aktarabilirsiniz
2. Bicep şablonlarınızda mevcut kaynaklara başvurabilirsiniz
3. Mevcut altyapının yanında yeni dağıtımlar için azd&#39;yi kullanabilirsiniz

Ayrıntılar için [Yapılandırma Kılavuzu&#39;na](../chapter-03-configuration/configuration.md) bakın&#46;
</details>

<details>
<summary><strong>azd, Azure Government veya Azure China ile çalışır mı?</strong></summary>

Evet, bulutu yapılandırın&#58;
```bash
# Azure Government (azd)
azd config set cloud.name AzureUSGovernment
azd auth login

# Azure China (alternative)
azd config set cloud.name AzureChinaCloud
azd auth login
```

Azure CLI da kullanıyorsanız, `az cloud set --name ...` ayrıca yapılandırın&#46; Şablon hizmetleri ve model kullanılabilirliği buluta göre değişir&#46;
</details>

<details>
<summary><strong>azd&#39;yi CI/CD işlem hatlarında kullanabilir miyim?</strong></summary>

Elbette! azd otomasyon için tasarlanmıştır&#58;
- GitHub Actions entegrasyonu
- Azure DevOps desteği
- Hizmet sorumlusu kimlik doğrulaması
- Etkileşimsiz mod

CI [CD kalıpları için](../chapter-04-infrastructure/deployment-guide.md) dağıtım kılavuzuna/bakın&#46;
</details>

<details>
<summary><strong>azd kullanmanın maliyeti nedir?</strong></summary>

azd&#39;nin kendisi **tamamen ücretsizdir** ve açık kaynaklıdır&#46; Yalnızca şunlar için ödeme yaparsınız&#58;
- Dağıttığınız Azure kaynakları
- Azure kullanım maliyetleri (işlem, depolama vb&#46;)

Kullanarak `azd provision --preview` önerilen kaynakları inceleyin, ardından maliyetlerini [Azure Fiyatlandırma Hesaplayıcısı](https://azure.microsoft.com/pricing/calculator/)ile tahmin edin&#46; Önizleme fiyatları hesaplamaz&#46;
</details>

## Sonraki Adımlar

1. **Kimlik doğrulamayı tamamlayın**: Azure aboneliğinize erişebildiğinizden emin olun
2. **İlk dağıtımınızı deneyin**: Şu kılavuzu izleyin&#58; [İlk Proje Kılavuzu](first-project.md)
3. **Şablonları keşfedin**: Şu komutla kullanılabilir şablamlara göz atın&#58; `azd template list`
4. **IDE&#39;nizi yapılandırın**: Geliştirme ortamınızı kurun

## Destek

Sorunlarla karşılaşırsanız&#58;
- [Resmî Belgeler](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Sorun Bildirin](https://github.com/Azure/azure-dev/issues)
- [Topluluk Tartışmaları](https://github.com/Azure/azure-dev/discussions)
- [Azure Desteği](https://azure.microsoft.com/support/)
- [**Azure Agent Skills**](https://skills.sh/microsoft/github-copilot-for-azure) &#45; Azure komutlarıyla ilgili yönergeleri doğrudan düzenleyicinizde alın&#58; `npx skills add microsoft/github-copilot-for-azure`

---

**Bölüm Gezintisi:**
- **📚 Kursun Ana Sayfası**: [Yeni Başlayanlar İçin AZD](../../README.md)
- **📖 Geçerli Bölüm**: Bölüm 1 &#45; Temeller ve Hızlı Başlangıç
- **⬅️ Önceki**: [AZD&#39;nin Temelleri](azd-basics.md) 
- **➡️ Sonraki**: [İlk Projeniz](first-project.md)
- **🚀 Sonraki Bölüm**: [Bölüm 2&#58; Yapay Zekâ Öncelikli Geliştirme](../chapter-02-ai-development/microsoft-foundry-integration.md)

**✅ Yükleme Tamamlandı!** Devam ederek [İlk Projeniz&#39;e geçin](first-project.md) azd ile uygulama geliştirmeye başlamak için&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->