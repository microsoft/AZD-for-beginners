# Microsoft Foundry'nin AZD ile Entegrasyonu

**Bölüm Gezinme:**
- **📚 Kurs Ana Sayfası**: [Yeni Başlayanlar İçin AZD](../../README.md)
- **📖 Geçerli Bölüm**: Bölüm 2 - Yapay Zekâ Öncelikli Geliştirme
- **⬅️ Önceki Bölüm**: [Bölüm 1: İlk Projeniz](../chapter-01-foundation/first-project.md)
- **➡️ Sonraki**: [Yapay Zekâ Aracıları](agents.md)
- **🚀 Sonraki Bölüm**: [Bölüm 3: Yapılandırma](../chapter-03-configuration/configuration.md)

## Genel Bakış

Bu kılavuz, Azure Developer CLI ile Microsoft Foundry hizmetlerinin nasıl tümleştirileceğini gösterir (AZD) ve yapay zekâ uygulamalarının dağıtımını kolaylaştırır. Microsoft Foundry, yapay zekâ uygulamaları oluşturmak, dağıtmak ve yönetmek için kapsamlı bir platform sunarken AZD, altyapı ve dağıtım sürecini basitleştirir.

## Microsoft Foundry Nedir?

Microsoft Foundry, aşağıdakileri içeren Microsoft'un birleşik yapay zekâ geliştirme platformudur:

- **Model Kataloğu**: En gelişmiş yapay zekâ modellerine erişim
- **Prompt Flow**: Yapay zekâ iş akışları için görsel tasarım aracı
- **Microsoft Foundry Portalı**: Yapay zekâ uygulamaları için tümleşik geliştirme ortamı
- **Dağıtım Seçenekleri**: Birden çok barındırma ve ölçeklendirme seçeneği
- **Emniyet ve Güvenlik**: Yerleşik sorumlu yapay zekâ özellikleri

## AZD + Microsoft Foundry: Birlikte Daha İyi

| Özellik | Microsoft Foundry | AZD Tümleştirmesinin Avantajı |
|---------|-----------------|------------------------|
| **Model Dağıtımı** | Portal üzerinden el ile dağıtım | Otomatik, yinelenebilir dağıtımlar |
| **Altyapı** | Proje ve kaynak yapılandırması | Şununla başlayın: `azure.yaml`; gerektiğinde Bicep veya Terraform'u dışa aktarın |
| **Ortam Yönetimi** | Tek ortam odağı | Birden çok ortam (geliştirme/hazırlık/üretim) |
| **Sürekli Tümleştirme/Sürekli Dağıtım Tümleştirmesi** | Dağıtım ve değerlendirme hizmetleri | Yapılandırmayı GitHub Actions veya Azure DevOps'ta yeniden kullanın |
| **Maliyet Yönetimi** | Temel izleme | Ortama özgü maliyet iyileştirmesi |

## Önkoşullar

- Uygun izinlere sahip Azure aboneliği
- GA Foundry iş akışı için Azure Developer CLI 1.37.0 veya üzeri
- Microsoft Foundry Models hizmetlerine erişim
- Microsoft Foundry hakkında temel bilgi

> **Foundry GA güncellemesi (2026-11-09):** Şu `microsoft.foundry` uzantı paketi 1.0 sürümüne ulaştı ve genel kullanıma açıldı: [5 Kasım 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Aşağıdaki adım adım kılavuz, bu duyuruyu ve bağlantılı Microsoft Learn hızlı başlangıç kılavuzunu izler. Bu, canlı dağıtım doğrulaması değil, dokümantasyon incelemesidir. İsteğe bağlı önizleme özellikleri ve bağımsız olarak yayımlanan uzantılar, kendi sürüm durumlarını korur.

**Öğrenme çıktıları:** GA paketini yükleyin, bir aracının `azure.yaml`öğesini inceleyin, yerel ve dağıtılmış yanıtları karşılaştırın ve değerlendirme, Sürekli Tümleştirme/Sürekli Dağıtım ve temizleme sınırlarını açıklayın. Adım adım aracı dağıtımı için [barındırılan aracı adım adım kılavuzuna](#hosted-agent-walkthrough-ga)gidin. Aşağıdaki kaynak parçaları diğer tümleştirme düzenlerini kapsar.

## Temel Tümleştirme Düzenleri

**Örneklerin kapsamı:** Aşağıdaki Bicep kodu, dağıtıma hazır eksiksiz bir şablon değil, açıklayıcı kaynak parçaları içerir. Bu parçaları içeren şablonda adlar, `location`başvurulan kaynaklar, kimlikler, çıktılar ve uygulama barındırma tanımlanmalıdır. Çalıştırılabilir bir başlangıç noktası için bağlantılı bir örnek kullanın. Bash örneklerinde, `azd auth login`.

### Desen 1: Microsoft Foundry Models Tümleştirmesi

**Kullanım Alanı**: Microsoft Foundry'deki Azure OpenAI modelleriyle sohbet uygulamaları dağıtın

```yaml
# azure.yaml
name: ai-chat-app
services:
  api:
    project: ./api
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

**Altyapı (main.bicep):**
```bicep
// Microsoft Foundry Models Account
resource openAIAccount 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: openAIAccountName
  location: location
  kind: 'OpenAI'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: openAIAccountName
    disableLocalAuth: true
  }
}

// Deploy GPT model
resource gptDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAIAccount
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30 // 30,000 TPM for this text-model deployment type
  }
}
```

Çağıran tarafın ekli bir yönetilen kimliğe ve `Cognitive Services OpenAI User` hesap kapsamında sahip olması gerekir; anahtarları devre dışı bırakmak erişim izni vermez. Dağıtımdan önce bölge,/model/SKU kullanılabilirliğini ve kotayı doğrulayın.

### Desen 2: AI Search + RAG Tümleştirmesi

**Kullanım Alanı**: Bilgi erişimiyle zenginleştirilmiş üretim (RAG) uygulamalarını dağıtın

```bicep
// Azure AI Search
resource searchService 'Microsoft.Search/searchServices@2023-11-01' = {
  name: searchServiceName
  location: location
  sku: {
    name: 'basic'
  }
  properties: {
    replicaCount: 1
    partitionCount: 1
    hostingMode: 'default'
  }
}

```

Bu tümleştirme için bir `Microsoft.Search/searchServices/dataConnections` ARM kaynağı yoktur. Desteklenen Search veri düzlemi API'leri aracılığıyla Search dizinini, veri kaynağını, dizinleyiciyi/beceri kümesini veya vektörleştiriciyi yapılandırın. Search bir ekleme modelini çağırıyorsa, yönetilen kimliğini etkinleştirin, ilgili model rolünü atayın ve ekleme becerisini/vektörleştiriciyi yapılandırın. Bkz. [tümleşik vektörleştirme](https://learn.microsoft.com/azure/search/vector-search-integrated-vectorization).

### Desen 3: Document Intelligence Tümleştirmesi

**Kullanım Alanı**: Belge işleme ve analiz iş akışları

```bicep
// Document Intelligence service
resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: documentIntelligenceName
  location: location
  kind: 'FormRecognizer'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: documentIntelligenceName
  }
}

// Storage for document processing
resource storageAccount 'Microsoft.Storage/storageAccounts@2023-01-01' = {
  name: storageAccountName
  location: location
  sku: {
    name: 'Standard_LRS'
  }
  kind: 'StorageV2'
  properties: {
    accessTier: 'Hot'
    allowBlobPublicAccess: false
  }
}
```

## 🔧 Yapılandırma Düzenleri

### Ortam Değişkenlerini Ayarlama

gibi belgelenmiş AZD ayarları dışında, bunlar `AZURE_LOCATION`özel şablon girdi adlarıdır **Özel şablon girdi adları**. Şablon/bunları parametre ve barındırma ortamı eşlemeleri aracılığıyla tüketmedikçe hiçbir etkileri olmaz. Şunun için `azure-search-openai-demo`bunun yerine, aşağıdaki gibi gerçek adlarını kullanın: `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` ve `AZURE_SEARCH_SERVICE_SKU` . Model kapasitesi, hesap SKU'su değildir.

**Üretim Yapılandırması:**
```bash
# Core AI services
azd env set AZURE_OPENAI_ENDPOINT "https://your-openai.openai.azure.com/"
azd env set AZURE_SEARCH_ENDPOINT "https://your-search.search.windows.net"
azd env set AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT "https://your-formrec.cognitiveservices.azure.com/"

# Model configurations
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd env set AZURE_OPENAI_EMBEDDING_MODEL "text-embedding-3-large"

# Performance settings
azd env set AZURE_OPENAI_CAPACITY 30
azd env set AZURE_SEARCH_SKU "standard"
```

**Geliştirme Yapılandırması:**
```bash
# Cost-optimized settings for development
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set AZURE_DOCUMENT_INTELLIGENCE_SKU "F0"  # Free tier
```

### Key Vault ile Güvenli Yapılandırma

Yerel anahtar kimlik doğrulaması devre dışı bırakılmış Entra ID'yi tercih edin. Aşağıdaki yöntem yalnızca bir **eski anahtar kimlik doğrulama alternatifidir** anahtar gerektiren uygulamalar için: anahtar kimlik doğrulaması etkin bir hesap, uygulamanın konağına eklenmiş uygulama kimliği ve çalışan Key Vault erişimi/ağ yapılandırması gerektirir. Anahtar alımını `disableLocalAuth: true` ile birleştirip anahtar tabanlı çağrıların çalışmasını beklemeyin.

```bicep
// Key Vault for secrets
resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: keyVaultName
  location: location
  properties: {
    tenantId: tenant().tenantId
    enableRbacAuthorization: false // This fragment deliberately uses access policies
    sku: {
      family: 'A'
      name: 'standard'
    }
    accessPolicies: [
      {
        tenantId: tenant().tenantId
        objectId: webAppIdentity.properties.principalId
        permissions: {
          secrets: ['get']
        }
      }
    ]
  }
}

// Store OpenAI key securely
resource openAIKeySecret 'Microsoft.KeyVault/vaults/secrets@2023-02-01' = {
  parent: keyVault
  name: 'openai-api-key'
  properties: {
    value: openAIAccount.listKeys().key1
  }
}
```

## Dağıtım İş Akışları

### Foundry için AZD Uzantıları

GA iş akışı için temel uzantıları tek tek bir araya getirmek yerine `microsoft.foundry` paketini yükleyin:

```bash
# Check the core CLI, then sign in and install the GA bundle
azd version
azd auth login
azd ext install microsoft.foundry

# Verify installation and update the bundle when needed
azd ext list --installed
azd ext upgrade microsoft.foundry
```

Paket; aracıları, bağlantıları, denetleyiciyi, projeleri, yordamları, becerileri ve araç kutularını yükler. Bir `microsoft.foundry` komut grubu eklemez. Değerlendirmeler, veri kümeleri, ince ayar ve özel modeller gerektiğinde ayrı olarak yüklenir. Bkz. [uzantı paketleme başvurusu](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions).

### Barındırılan Aracı Adım Adım Kılavuzu (GA)

Bir **barındırılan aracı** aracı kodunuzu Foundry tarafından yönetilen işlem kaynaklarında çalıştırır. Bu alıştırmada, diğer derslerdeki klasik Agent Service SDK parçaları değil, yukarı akıştaki temel Python Agent Framework Responses API örneği kullanılır.

#### 1. Hazırlama ve başlatma

Bu kurs deposunun dışında boş bir dizin kullanın. Python 3.13 veya üzeri ile güncel bir [uv sürümü](https://docs.astral.sh/uv/getting-started/installation/)yükleyin. Bağımsız uv yüklemelerinde `uv self update`kullanılabilir. Aboneliğinizde ve bölgenizde [barındırılan aracı izinlerini](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions), model kullanılabilirliğini ve kotayı denetleyin. Azure kaynakları ve yerel model çağrıları ücretlendirilir.

Yukarıdaki `azd auth login` ve paket yükleme adımlarını tamamlayın. Yerel örnek kod `DefaultAzureCredential`kullanır; Azure CLI kimlik bilgilerini kullanıyorsanız, `az login` komutuyla AZD ile aynı hesap ve kiracıyı kullanarak oturum açın. Yalnızca AZD'de oturum açmak, Azure CLI'da oturum açmış olmak anlamına gelmez.

Bash veya PowerShell'de bu tek satırlık komutu çalıştırın:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

Yeni veya mevcut bir Foundry projesiyle hedef aboneliği ve bölgeyi seçin. Model dağıtımını yeniden kullanmak için başlatma komutuna `--model-deployment <existing-deployment-name>` ekleyin **ve mevcut projeyi seçin.**, Oluşturulan `azure.yaml` dosyasının bulunduğu dizinde kalın ve kalan komutları burada çalıştırın.

#### 2. Dağıtım tanımını inceleme

Dosyayı açın: `azure.yaml` ve aşağıdaki ayarları bulun: [yukarı akış örneğinde](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml):

| Ayar | Denetlenecekler |
|---------|---------------|
| `host: azure.ai.project` ve `deployments` | Hedef Foundry projesi ve model adı, sürüm, dağıtım SKU'su ve kapasitesi |
| `host: azure.ai.agent` ve `project` | Barındırılan aracı ve kaynak kodunu içeren dizin |
| `codeConfiguration` | Python çalışma zamanı ve giriş noktası; incelenen örnek şunları kullanır: `python_3_13` ve `main.py` |
| `uses` | Foundry proje hizmetine bağımlılık |
| `container.resources` | Kod uzaktan derlense bile CPU ve bellek tahsisi |
| `env` | Model dağıtımı eşlemesi ve `PYTHONNOUSERSITE: "1"` kullanıcı sitesi paket yüklemesini devre dışı bırakma ayarı |
| `infra.provider` | `microsoft.foundry`, gerekli altyapıyı oluşturan |

İncelenmiş `azure.yaml` dosyasını ve aracı kodunu birlikte kaydedin. Başlangıç için elle yazılmış bir altyapı gerekmez; düzenlenebilir sağlama dosyalarına ihtiyacınız olduğunda [altyapıyı dışa aktarma](https://learn.microsoft.com/azure/foundry/agents/concepts/cli-infrastructure) adımlarını izleyerek Bicep veya Terraform kullanın ve `azd provision`kullanmaya devam edin. Kimlik bilgilerini veya `.azure/` ortam durumunu kaydetmeyin.

#### 3. Sağlama ve yerel olarak test etme

```bash
azd provision
azd ai agent run
```

Sağlama işlemi, yeniden kullanılan bir projede bile eksik model dağıtımları **oluşturabilir**. Model istemlerini inceleyin ve Global Standard ya da Data Zone Standard gibi kullanılabilir bir çevrimiçi dağıtım türü seçin; kota ve bölgesel destek değişiklik gösterir.

Yerel çalıştırma bağımlılıkları hazırlar ve **Agent Inspector'ı**, açar; burada istekleri, yanıtları ve araç/model etkinliğini inceleyebilirsiniz. Çalışır durumda bırakın ve aynı proje dizininde ikinci bir terminal açın:

```bash
azd ai agent invoke --local "Explain one benefit of keeping agent deployment settings with application code."
```

**Kontrol noktası:** İlgili bir yanıt aldığınızı ve bağlantılı yerel etkinliği inceleyebildiğinizi doğrulayın. Yerel çalıştırma yine de Azure model dağıtımınızı çağırır; çevrimdışı veya ücretsiz bir test değildir. Sentetik istemler kullanın ve Inspector çıktısında gizli ya da hassas bilgileri açığa çıkarmaktan kaçının.

#### 4. Dağıtma ve karşılaştırma

İşiniz bittiğinde yerel çalıştırmayı Ctrl+C ile durdurun. Uzaktan çağırmadan önce projenin [Application Insights bağlantısını ve izleri okuma erişimini](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources#connect-application-insights-for-agent-tracing).

```bash
azd deploy
azd ai agent invoke "Explain one benefit of keeping agent deployment settings with application code."
```

yapılandırın veya doğrulayın. Kod dağıtım modunda AZD, kaynağı uzaktan derlemek üzere yükler; bu yol için yerel kapsayıcı derlemesi gerekmez. Dağıtım çıktısında oyun alanı ve uç nokta bağlantıları sunulur. Dağıtılan aracıdan yanıt aldığınızı ve bulut izini doğrulayın; yalnızca yerel Inspector olayları bulut izlemenin çalıştığını kanıtlamaz.

Sonraki değişiklikler için desteklenen barındırılan aracı yapılandırmasını `azd deploy --preview`ile inceleyin. Günlükleri `azd ai agent monitor --follow`ile akış olarak alın veya kurulum ve erişim sorunlarını `azd ai agent doctor`ile teşhis edin. Dağıtım önizlemesi, altyapı veya güvenlik incelemesinin tamamı değildir.

#### 5. Yinelenebilir bir kalite denetimi ekleme

Bağımsız olarak yayımlanan değerlendirme uzantısını yükleyin, ardından taslak test varlıkları oluşturun:

```bash
azd ext install azure.ai.evaluations
azd ai eval generate
```

Aracının amaçlanan davranışını açıklayın ve **Veri Kümesi ve Değerlendirici**, seçeneğini belirleyin, ardından **özelliğini açın**. Değerlendirmeyi yapılandırmadan önce, desteklenmeyen bir soru örneği de dâhil olmak üzere oluşturulan senaryoları ve puanlama ölçütlerini inceleyip düzenleyin:

```bash
azd ai eval init --name quality
```

İncelenmiş veri kümesini ve puanlama ölçütlerini seçin, değerlendirici model dağıtımını doğrulayın. Şunları inceleyin: `evals/azure.eval.yaml` ve değerlendirme hizmeti başvurusunu `azure.yaml`içinde, ardından varlıkları kaydedip çalıştırın:

```bash
azd up
azd ai eval run start --eval quality
```

Puanları ve başarısız ya da hatalı senaryoları inceleyin; tamamlanmış bir değerlendirme otomatik olarak kaliteyi geçtiği anlamına gelmez. Oluşturma ve puanlama da model kullanım ücreti doğurur. Ekip arkadaşlarınızın değişiklikleri karşılaştırabilmesi için gizli olmayan yapılandırmaları, veri kümelerini ve puanlama ölçütlerini kaydedin. `azd ai agent optimize` uyumlu bir değerlendirmeyi temel çizgi olarak yeniden kullanabilir; ancak adayları açıkça dağıtmadan önce inceleyin. Bkz. [kalite kapıları ve geçiş](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) eski projeler ve CI için.

#### 6. İş akışını Sürekli Tümleştirme//Sürekli Dağıtım'da yeniden kullanma

başarılı bir `azd up`işleminden sonra `azd pipeline config` komutunu çalıştırıp oluşturulan GitHub Actions veya Azure DevOps iş akışını inceleyin. Çalıştırıcıya `microsoft.foundry` uzantısını ve değerlendirme çalıştırılacaksa `azure.ai.evaluations` uzantısını yükleyin. Oluşturulan checkout, oturum açma ve ortam ayarlarını koruyun; tek başına yükleme işlem hattında kimlik doğrulaması sağlamaz.

Her aşama için ayrı bir AZD ortamı kullanın, işlem hattı kimliğine gerekli kaynak ve Foundry izinlerini verin, kimlik bilgilerini işlem hattı gizli dizilerinde saklayın veya federasyon kimliği kullanın. Değerlendirme varlıklarını kaydedin ve kimliğin başvurulan veri kümelerine/ve değerlendiricilere erişebildiğini doğrulayın. Bkz. [kurs işlem hattı örneği](../chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration) ve [Foundry Sürekli Tümleştirme/Sürekli Dağıtım kılavuzu](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli).

#### 7. Bilinçli biçimde temizleme

Bir **bu ortam tarafından oluşturulan yeni proje**, için onaylamadan önce `azd down` tarafından listelenen kaynakları inceleyin: kaynak grubunu ve içindeki her şeyi siler.

Yeniden kullanılan bir **proje için**, `azd down` projeyi, barındırılan aracı ve diğer kaynakları olduğu gibi bırakır. Yalnızca size ait, istemediğiniz kaynakları şu kaynaktaki [hızlı başlangıç temizleme yönergelerini](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources)kullanarak kaldırın; tek bir alıştırmayı temizlemek için paylaşılan kaynak grubunu silmeyin.

**Tamamlanma denetimi:** Yerel ve bulut davranışını hangi ayarların denetlediğini açıklayın, yerel ve dağıtılmış yanıtları gösterin, bir değerlendirme sonucunu inceleyin ve temizleme sonrasında hangi kaynakların kaldığını belirleyin.

### İsteğe bağlı: Microsoft Foundry Skill ile İskelet Oluşturma

Şunu yükleyin: [Microsoft Foundry Skill](https://learn.microsoft.com/azure/foundry/how-to/develop/use-microsoft-foundry-skill) kodlama aracınızın konağı için, ardından ayrı ve boş bir klasör açın. Aracınızdan temel Python Agent Framework Responses API örneğini kod dağıtım modunda iskelet olarak oluşturmasını, oluşturulan `azure.yaml`dosyasını açıklamasını ve aboneliği, bölgeyi, projeyi ve model dağıtımını önermesini isteyin. Azure kaynakları oluşturmadan **önce onayınızı isteyin**, , yerel test yapmasını isteyin ve dağıtıma hazır olana kadar durmasını söyleyin. Çıktısını inceleyin ve yalnızca hazır olduğunuzda yukarıdaki dağıtım adımlarıyla devam edin.

Mevcut projelerde, `--template`/`-t` kullanımdan kaldırılan `--manifest`/`-m` yazımının yerine geçer; bayrağı değiştirmek eski bildirimleri veya iç içe geçmiş aracı yapılandırmalarını taşımaz. Bkz. [AI CLI başvurusu](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

### Tek Komutla Dağıtım

```bash
# Deploy everything with one command
azd up

# Or deploy incrementally
azd provision  # Infrastructure only
azd deploy     # Application only

# For long-running AI app deployments in azd 1.23.11+
azd deploy --timeout 1800
```

### Ortam Bazında Dağıtımlar

```bash
# Development environment
azd env new development
azd env set AZURE_LOCATION eastus
azd env set ENVIRONMENT_TYPE dev
azd up

# Production environment
azd env new production
azd env set AZURE_LOCATION westus2
azd env set ENVIRONMENT_TYPE prod
azd env set AZURE_OPENAI_CAPACITY 100
azd up
```

## İzleme ve Gözlemlenebilirlik

### Application Insights Entegrasyonu

```bicep
// Application Insights for AI application monitoring
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
  }
}

// Custom metrics for AI operations
```

Bu işlem bir Insights kaynağı sağlar, ancak telemetri araçlarını yapılandırmaz. Uygulamanız giden model çağrısı aralıkları üretmeye başladıktan sonra, Application Insights Logs'ta bu örnek sorguyu çalıştırın (filtreyi gerçek aralık adlarınıza göre uyarlayın):

```kusto
dependencies
| where target contains "openai"
| summarize RequestCount = count(), AvgDuration = avg(duration),
    SuccessRate = countif(success == true) * 100.0 / count()
  by bin(timestamp, 5m)
```

### Maliyet İzleme

```bicep
// Supply the first day of the current UTC month, e.g. 2026-11-01T00:00:00Z.
param budgetStartDate string

// Budget alert for AI services
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-services-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 500
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'admin@company.com'
        ]
      }
    }
  }
}
```

Gerçek bir alıcı kullanın ve faturalandırma kapsamı izinlerini doğrulayın. Bütçe uyarı gönderir; harcama sınırı değildir.

## 🔐 Güvenlik İçin En İyi Uygulamalar

### Yönetilen Kimlik Yapılandırması

```bicep
// Managed identity for the web application
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: '${appName}-identity'
  location: location
}

// Assign OpenAI User role
resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id, 'Cognitive Services OpenAI User')
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
    principalType: 'ServicePrincipal'
  }
}
```

### Ağ Güvenliği

Bu uç nokta parçası ayrıca özel bir DNS bölgesi/grubu, VNet bağlantıları, uygulamanın VNet bağlantısı ve açıkça belirtilmiş bir genel erişim ilkesi gerektirir. Yalnızca özel uç nokta oluşturmak genel erişimi devre dışı bırakmaz.

```bicep
// Private endpoints for AI services
resource openAIPrivateEndpoint 'Microsoft.Network/privateEndpoints@2023-04-01' = {
  name: '${openAIAccountName}-pe'
  location: location
  properties: {
    subnet: {
      id: virtualNetwork.properties.subnets[0].id
    }
    privateLinkServiceConnections: [
      {
        name: 'openai-connection'
        properties: {
          privateLinkServiceId: openAIAccount.id
          groupIds: ['account']
        }
      }
    ]
  }
}
```

## Performans İyileştirme

### Önbelleğe Alma Stratejileri

```yaml
# azure.yaml - Redis cache integration
services:
  api:
    project: ./api
    host: containerapp
    env:
      REDIS_CONNECTION_STRING: ${REDIS_CONNECTION_STRING}
      CACHE_TTL: "3600"
```

```bicep
// Existing Azure Cache for Redis example; use Azure Managed Redis for new designs.
resource redisCache 'Microsoft.Cache/redis@2023-04-01' = {
  name: redisCacheName
  location: location
  properties: {
    sku: {
      name: 'Basic'
      family: 'C'
      capacity: 1
    }
    enableNonSslPort: false
    minimumTlsVersion: '1.2'
  }
}
```

Azure Cache for Redis Basic/Standard/Premium kullanımdan kaldırılma sürecindedir [kullanımdan kaldırma yolunda](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq); yeni dağıtımlar için Azure Managed Redis kullanın ve güncel şablonundaki/kimlik doğrulama yönergelerini izleyin. Önbelleğe alınmış AI yanıtlarını yetkilendirme, model/talimatları ve veri sürümüne göre kapsamlandırıp süre sonu belirleyin; özel yanıtları yalnızca sorgu metnine dayanarak asla paylaşmayın.

### Otomatik Ölçeklendirme Yapılandırması

**Kısmi kaynak:** bu ölçeklendirme/giriş ayarlarını yönetilen bir ortama, kapsayıcı görüntüsüne ve kaynak sınırlarına sahip eksiksiz bir Container App ile birleştirin. Daha fazla çoğaltma, model kotasını artırmaz.

```bicep
// Container App with auto-scaling
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: containerAppName
  location: location
  properties: {
    configuration: {
      ingress: {
        external: true
        targetPort: 8000
      }
    }
    template: {
      scale: {
        minReplicas: 1
        maxReplicas: 10
        rules: [
          {
            name: 'http-scaling'
            http: {
              metadata: {
                concurrentRequests: '30'
              }
            }
          }
        ]
      }
    }
  }
}
```

## Yaygın Sorunları Giderme

### Sorun 1: OpenAI Kotası Aşıldı

**Belirtiler:**
- Dağıtım kota hatalarıyla başarısız oluyor
- Uygulama günlüklerinde 429 hataları

**Çözümler:**
```bash
# Check current quota usage
az cognitiveservices usage list --location eastus

# Try a different region in a NEW disposable environment, not by moving resources
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the ORIGINAL environment before reducing its capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision
```

Yukarıdaki kapasite değişkeni yalnızca onu kullanacak şekilde yapılandırılmış özel bir şablon için geçerlidir. RAG örneği için şunu kullanın `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`. Mevcut kaynakları yerinde taşımak için `AZURE_LOCATION` değerini değiştirmeyin; yeni bir bölge için ayrı bir ortam oluşturup geçişi planlayın/ve temizleyin.

### Sorun 2: Kimlik Doğrulama Hataları

**Belirtiler:**
- 401/AI hizmetlerini çağırırken 403 hataları
- "Erişim reddedildi" iletileri

**Çözümler:**
```bash
# Verify role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Check managed identity configuration
az containerapp identity show --name YOUR_APP --resource-group YOUR_RG

# Validate Key Vault access
az keyvault secret show --vault-name YOUR_KV --name openai-api-key --query id -o tsv
```

### Sorun 3: Model Dağıtımı Sorunları

**Belirtiler:**
- Dağıtımda modeller kullanılamıyor
- Belirli model sürümleri başarısız oluyor

**Çözümler:**
```bash
# List available models by region
az cognitiveservices model list --location eastus

# Update model version in bicep template
# Check model capacity requirements
```

## Örnek Şablonlar

Bunlar ardışık komutlar değil, alternatiflerdir. Her birini ayrı ve boş bir dizinde başlatın. Açıkça belirtilen `.` hedef, başlatma işleminin geçerli dizininizde yapılmasını sağlar; aksi hâlde güncel AZD, kabuğun çalışma dizinini değiştirmeden şablon adıyla bir alt dizin oluşturabilir.

### RAG Sohbet Uygulaması (Python)

**Depo**: [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo)

**Hizmetler**: Azure OpenAI + Azure AI Search + Azure Container Apps + Azure Blob Storage

**Açıklama**: Belgelerinizle ilgili sorular için Azure AI Search alımını kullanan bir RAG sohbet başvuru uygulaması. Kullanmadan önce mevcut örneğin desteklediği modelleri, isteğe bağlı özellikleri, maliyet yönergelerini ve üretim ortamı için sağlamlaştırma adımlarını inceleyin; bir örneği dağıtmak uygulamayı üretime hazır hâle getirmez.

**Hızlı Başlangıç**:
```bash
azd init --template azure-search-openai-demo .
azd up
```

### RAG Sohbet Uygulaması (.NET)

**Depo**: [azure-search-openai-demo-csharp](https://github.com/Azure-Samples/azure-search-openai-demo-csharp)

**Hizmetler**: Azure OpenAI + Azure AI Search + Azure Container Apps + Semantic Kernel

**Açıklama**: RAG sohbet örneğinin .NET/C# karşılığı. ASP.NET Core Minimal API ve Blazor WebAssembly ön yüzüyle oluşturulmuştur. Sesli sohbet, GPT-4o-mini görüntü desteği ve eşlik eden bir .NET MAUI Blazor Hybrid masaüstü/mobil istemcisi içerir.

**Hızlı Başlangıç**:
```bash
azd init --template azure-search-openai-demo-csharp .
azd up
```

### RAG Sohbet Uygulaması (Java)

**Depo**: [azure-search-openai-demo-java](https://github.com/Azure-Samples/azure-search-openai-demo-java)

**Hizmetler**: Azure OpenAI + Azure AI Search + Azure Container Apps / AKS + Langchain4J + Azure Cosmos DB

**Açıklama**: AI düzenlemesi için Langchain4J kullanan RAG sohbet örneğinin Java sürümü. Mikro hizmet tabanlı, olay güdümlü mimariyi ve birden çok arama stratejisini destekler (metin, vektör, hibrit), Azure Document Intelligence ile belge yüklemeyi ve Azure Container Apps ya da Azure Kubernetes Service üzerinde dağıtımı destekler.

**Hızlı Başlangıç**:
```bash
azd init --template azure-search-openai-demo-java .
azd up
```

### Microsoft Foundry ile Kurumsal Perakende Copilot'u

**Depo**: [contoso-chat](https://github.com/Azure-Samples/contoso-chat)

**Hizmetler**: Azure OpenAI + Microsoft Foundry + Prompty + Azure AI Search + Azure Container Apps + Azure Cosmos DB

**Açıklama**: Microsoft Foundry ve Prompty kullanan uçtan uca bir perakende RAG copilot'u. Ürün kataloğu ve müşteri sipariş verilerini temel alan Contoso Outdoor perakendeci sohbet robotu. GenAIOps iş akışının tamamını gösterir: Prompty ile prototip oluşturma, AI destekli değerlendiricilerle değerlendirme ve AZD aracılığıyla Container Apps'e dağıtım.

**Hızlı Başlangıç**:
```bash
azd init --template contoso-chat .
azd up
```

### Yaratıcı Yazarlık Çoklu Aracı Uygulaması

**Depo**: [contoso-creative-writer](https://github.com/Azure-Samples/contoso-creative-writer)

**Hizmetler**: Azure OpenAI + Azure AI Agent Service + Bing Grounding + Azure AI Search + Azure Container Apps

**Açıklama**: Prompty ile AI aracı düzenlemesini gösteren çoklu aracı örneği. Bir araştırma aracısı (Azure AI Agent Service'te Bing Grounding)bir ürün aracısı (Azure AI Search), iyi araştırılmış makaleler üretmek için ortaklaşa çalışan bir yazar aracısı ve bir editör aracısı kullanır. GitHub Actions'ta değerlendirmeli CI/CD içerir.

**Hızlı Başlangıç**:
```bash
azd init --template contoso-creative-writer .
azd up
```

### Sunucusuz RAG Sohbeti (JavaScript/TypeScript)

**Depo**: [serverless-chat-langchainjs](https://github.com/Azure-Samples/serverless-chat-langchainjs)

**Hizmetler**: Azure OpenAI + Azure Functions + Azure Static Web Apps + Azure Cosmos DB for NoSQL + LangChain.js

**Açıklama**: API için Azure Functions'ı, barındırma için Azure Static Web Apps'i kullanan LangChain.js tabanlı, tamamen sunucusuz RAG sohbet botu. Azure Cosmos DB'yi hem vektör deposu hem de sohbet geçmişi veritabanı olarak kullanır. Sıfır maliyetli testler için Ollama ile yerel geliştirmeyi destekler.

**Hızlı Başlangıç**:
```bash
azd init --template serverless-chat-langchainjs .
azd up
```

### Verilerinizle Sohbet Çözüm Hızlandırıcısı

**Depo**: [chat-with-your-data-solution-accelerator](https://github.com/Azure-Samples/chat-with-your-data-solution-accelerator)

**Hizmetler**: Microsoft Foundry + Azure Container Apps (web/API/alım) + Cosmos DB ile Azure AI Search veya pgvector ile PostgreSQL

**Açıklama**: Alıntılar içeren, belgeleri temel alan bir sohbet hızlandırıcısı. Güncel örnek; React ön yüzünü, FastAPI arka ucunu ve Functions alım çalışanını Container Apps'te barındırır; düzenleyici seçenekleri Agent Framework ve LangGraph'tır. Veritabanı/alım seçenekleri dağıtım sırasında belirlenir. Bu bir başlangıç noktasıdır, kullanıma hazır bir üretim sistemi değildir; eski App Service, Semantic Kernel veya Prompt Flow çeşitlerinin güncel varsayılanı tanımladığını varsaymayın.

**Hızlı Başlangıç**:
```bash
azd init --template chat-with-your-data-solution-accelerator .
azd up
```

### AI Seyahat Aracıları — Çoklu Aracı MCP Düzenlemesi

**Depo**: [azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents)

**Hizmetler**: Azure OpenAI + Microsoft Foundry + Azure Container Apps + MCP Sunucuları (.NET, Python, Java, TypeScript)

**Açıklama**: Üç çerçeveyi kullanan çoklu aracı AI düzenlemesi için başvuru uygulaması (LangChain.js, LlamaIndex.TS ve Microsoft Agent Framework). MCP özellikleri (Model Context Protocol) dört dilde sunucular; OpenTelemetry izleme özelliğiyle sunucusuz Azure Container Apps olarak dağıtılır.

**Hızlı Başlangıç**:
```bash
azd init --template azure-ai-travel-agents .
azd up
```

> **Daha fazla şablona göz atın**: Ziyaret edin: [Awesome AZD AI Template Gallery](https://azure.github.io/awesome-azd/?tags=ai) diller ve senaryolar genelinde şu anda kullanılabilir şablonlar için. Bağlantısı verilen her örnek, bu kursla birlikte sunulan yerel bir örnek değil, harici bir depodur; dağıtımdan önce güncel önkoşullarını ve üretim yönergelerini inceleyin.

## Sonraki Adımlar

1. **Örnekleri Deneyin**: Kullanım senaryonuza uygun, önceden oluşturulmuş bir şablonla başlayın
2. **İhtiyaçlarınıza Göre Özelleştirin**: Altyapıyı ve uygulama kodunu değiştirin
3. **İzleme Ekleyin**: Kapsamlı gözlemlenebilirlik uygulayın
4. **Maliyetleri Optimize Edin**: Yapılandırmaları bütçenize göre ayarlayın
5. **Dağıtımınızın Güvenliğini Sağlayın**: Kurumsal güvenlik modellerini uygulayın
6. **Üretim Ortamına Ölçeklendirin**: Çok bölgeli ve yüksek kullanılabilirlik özellikleri ekleyin

## 🎯 Uygulamalı Alıştırmalar

### Alıştırma 1: Microsoft Foundry Models Sohbet Uygulamasını Dağıtma (30 dakika)
**Amaç**: Bir AI sohbet başvuru uygulaması dağıtıp test etmek

```bash
# Initialize template
mkdir ai-chat-demo && cd ai-chat-demo
azd init --template azure-search-openai-demo .

# Set environment variables
azd env set AZURE_LOCATION eastus2
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 30

# Deploy
azd up

# Test the application
azd show
# Open the web endpoint shown; do not assume a service name/JSON shape.

# Monitor AI operations
azd monitor

# Review the listed resources and confirm cleanup
azd down
```

**Başarı Ölçütleri:**
- [ ] Dağıtım kota hataları olmadan tamamlanır
- [ ] Sohbet arayüzüne tarayıcıdan erişilebilir
- [ ] Sorular sorulabilir ve AI destekli yanıtlar alınabilir
- [ ] Application Insights telemetri verilerini gösterir
- [ ] Kaynaklar başarıyla temizlenmiştir

**Maliyet:** Dağıtımdan önce örneğin güncel maliyet kılavuzunu ve seçili SKU'ları inceleyin. Kaynaklar silinene kadar faturalandırma devam eder; her yapılandırma için sabit bir 30 dakikalık maliyet tahmini geçerli değildir.

### Alıştırma 2: Çoklu Model Dağıtımını Yapılandırma (45 dakika)
**Amaç**: Farklı yapılandırmalara sahip birden çok AI modeli dağıtmak

**Başlangıç noktası:** Mevcut bir Azure OpenAI hesabı ve bu dosyayı çağırabilen bir AZD kaynak grubu modülü. Düzenleyicinizde aşağıdaki içerikle `infra/ai-models.bicep` oluşturun. Sırf `infra/`.

```bicep
param openAiAccountName string

resource openAi 'Microsoft.CognitiveServices/accounts@2023-05-01' existing = {
  name: openAiAccountName
}

// gpt-4.1-mini for general chat
resource gpt4omini 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30
  }
}

// Text embedding for search
resource embedding 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'text-embedding-3-large'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'text-embedding-3-large'
      version: '1'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 50
  }
  dependsOn: [gpt4omini]
}
```

altında bulunduğu için otomatik olarak dağıtılmaz. Hesabı yöneten kaynak grubu kapsamındaki modülden bir modül çağrısı ekleyin (simge adını gerçek hesabınıza göre uyarlayın):

```bicep
module additionalModels 'ai-models.bicep' = {
  name: 'additional-models'
  params: {
    openAiAccountName: openAIAccount.name
  }
}
```

Aynı dağıtımları her iki modülde de bildirmeyin. AZD giriş noktası abonelik kapsamındaysa bunu kaynak grubu kapsamındaki alt modülünden çağırın ve göreli yolu ayarlayın. İçeren modülü `az bicep build --file <path-to-containing-module>`ile derleyin, ardından:

```bash
azd provision
az cognitiveservices account deployment list \
  --name YOUR_OPENAI_ACCOUNT --resource-group YOUR_RG \
  --query "[].{deployment:name,model:properties.model.name,version:properties.model.version,capacity:sku.capacity}" -o table
```

**Başarı Ölçütleri:**
- [ ] Birden çok model başarıyla dağıtılmıştır
- [ ] Farklı kapasite ayarları uygulanmıştır
- [ ] Modellere API üzerinden erişilebilir
- [ ] Uygulamadan her iki model de çağrılabilir

### Alıştırma 3: Maliyet İzleme Uygulama (20 dakika)
**Amaç**: Bütçe uyarıları ve maliyet takibi ayarlamak

**Başlangıç noktası:** Yukarıdaki bütçe modeli ve kaynak grubu kapsamındaki bir altyapı modülü. Düzenleyicinizle bu kaynağı ekleyin; `budgetStartDate` değerini parametre eşlemenizden aktarın (parametre zaten bildirilmişse yinelenen bir bildirim eklemeyin). Alıcıyı değiştirin ve bütçe yazma izniniz olduğunu doğrulayın.

```bicep
param budgetStartDate string
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-monthly-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 200
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: ['your-email@example.com']
      }
      notification2: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 100
        contactEmails: ['your-email@example.com']
      }
    }
  }
}
```

```bash
# Deploy budget alert
azd provision

# Verify the budget at its resource-group scope
az rest --method get \
  --url "https://management.azure.com/subscriptions/YOUR_SUB/resourceGroups/YOUR_RG/providers/Microsoft.Consumption/budgets/ai-monthly-budget?api-version=2024-08-01"
```

Beklenen: yanıt şunları içerir: `amount: 200`, her iki eşik ve alıcınız. Gerçek ücretleri görmek için portalda Maliyet Yönetimi'ni inceleyin; maliyet verileri gecikmeli gelir ve kısa bir alıştırma sırasında uyarı tetiklenmeyebilir.

**Başarı Ölçütleri:**
- [ ] Azure'da bütçe uyarısı oluşturulmuştur
- [ ] E-posta bildirimleri yapılandırılmıştır
- [ ] Azure Portal'da maliyet verileri görüntülenebilir
- [ ] Bütçe eşikleri uygun şekilde ayarlanmıştır

## 💡 Sık Sorulan Sorular

<details>
<summary><strong>Geliştirme sırasında Microsoft Foundry Models maliyetlerini nasıl azaltabilirim?</strong></summary>

1. **Fiyatlandırmayı kontrol edin**: Azure OpenAI modelleri için herkes için geçerli, aylık 50.000 tokenlık ücretsiz bir kullanım hakkı yoktur
2. **Kapasiteyi uygun boyutlandırın**: Kapasite `10` bu Standart metin modelleri için genellikle 10 TPM değil, 10.000 TPM anlamına gelir. Bu hız sınırını düşürmek token başına fiyatı düşürmez
3. **azd down kullanın**: Geliştirme sırasında kullanılmayan geçici kaynakları silin (bu işlem kaynakları tahsis dışı bırakmak değildir)
4. **Yanıtları Önbelleğe Alın**: Tekrarlanan sorgular için Redis önbelleği uygulayın
5. **İstem Mühendisliğinden Yararlanın**: Etkili istemlerle token kullanımını azaltın

```bash
# Development configuration
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
azd provision
# Caching requires application code and infrastructure; no universal AZD toggle.
```
</details>

<details>
<summary><strong>Microsoft Foundry Models ile OpenAI API arasındaki fark nedir?</strong></summary>

**Microsoft Foundry Models**:
- Kurumsal güvenlik ve uyumluluk
- Özel ağ tümleştirmesi
- SLA garantileri
- Yönetilen kimlik doğrulaması
- Daha yüksek kotalar kullanılabilir

**OpenAI API**: Ayrı bir sağlayıcı/Kendi model kullanılabilirliği, fiyatlandırma, kimlik doğrulama ve kurumsal bağlantı seçeneklerine sahip bir API hizmetidir. Yalnızca genel internet üzerinden çalıştığını veya modelleri her zaman ilk sunanın kendisi olduğunu varsaymak yerine güncel hizmetleri karşılaştırın.

Kuruluşunuzun gereksinimlerine göre seçim yapın; bu kurstaki Azure'a özgü yönetilen kimlik ve özel bağlantı örnekleri Azure'da barındırılan hizmetler için geçerlidir, her model/Foundry kataloğundaki sağlayıcısı için değil.
</details>

<details>
<summary><strong>Microsoft Foundry Models kota aşıldı hatalarını nasıl ele alabilirim?</strong></summary>

```bash
# Check current quota
az cognitiveservices usage list --location eastus2

# Try different region
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the original environment before reducing capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision

# Request quota increase
# Go to Azure Portal > Quotas > Request increase
```
</details>

<details>
<summary><strong>Microsoft Foundry Models ile kendi verilerimi kullanabilir miyim?</strong></summary>

Evet! RAG için **Azure AI Search** kullanın (Retrieval Augmented Generation):

```yaml
# azure.yaml
services:
  ai:
    project: ./api
    host: containerapp
    env:
      AZURE_SEARCH_ENDPOINT: ${AZURE_SEARCH_ENDPOINT}
      AZURE_SEARCH_INDEX: ${AZURE_SEARCH_INDEX}
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

Şablon için [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) sayfasına bakın.
</details>

<details>
<summary><strong>Yapay zekâ modeli uç noktalarını nasıl güvenli hâle getiririm?</strong></summary>

**En İyi Uygulamalar**:
1. Yönetilen Kimlik kullanın (API anahtarı kullanmayın)
2. Özel uç noktaları etkinleştirin
3. Ağ güvenlik gruplarını yapılandırın
4. Hız sınırlaması uygulayın
5. Gizli bilgileri Azure Key Vault ile yönetin

```bicep
// Managed Identity authentication
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: 'web-identity'
  location: location
}

resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id)
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
  }
}
```
</details>

## Topluluk ve Destek

- **Microsoft Foundry Discord**: [#Azure kanalı](https://discord.gg/microsoft-azure)
- **AZD GitHub**: [Sorunlar ve tartışmalar](https://github.com/Azure/azure-dev)
- **Microsoft Learn**: [Resmî belgeler](https://learn.microsoft.com/azure/ai-studio/)
- **Aracı Becerileri**: [skills.sh üzerindeki Microsoft Foundry becerisi](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry) - Düzenleyicinizde Azure + Foundry aracı becerilerini şu komutla yükleyin: `npx skills add microsoft/github-copilot-for-azure`

---

**Bölüm Gezintisi:**
- **📚 Kurs Ana Sayfası**: [Yeni Başlayanlar için AZD](../../README.md)
- **📖 Geçerli Bölüm**: Bölüm 2 - Yapay Zekâ Öncelikli Geliştirme
- **⬅️ Önceki Bölüm**: [Bölüm 1: İlk Projeniz](../chapter-01-foundation/first-project.md)
- **➡️ Sonraki**: [Yapay Zekâ Aracıları](agents.md)
- **🚀 Sonraki Bölüm**: [Bölüm 3: Yapılandırma](../chapter-03-configuration/configuration.md)

**Yardıma mı ihtiyacınız var??** Topluluk tartışmalarımıza katılın veya depoda bir sorun bildirin. Azure AI + AZD topluluğu başarılı olmanıza yardımcı olmak için burada!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->