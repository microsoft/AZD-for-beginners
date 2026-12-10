# Azure Developer CLI ile Yapay Zekâ Aracıları

**Bölümde Gezinme:**
- **📚 Kurs Ana Sayfası**: [Yeni Başlayanlar İçin AZD](../../README.md)
- **📖 Geçerli Bölüm**: Bölüm 2 - Yapay Zekâ Öncelikli Geliştirme
- **⬅️ Önceki**: [Microsoft Foundry Entegrasyonu](microsoft-foundry-integration.md)
- **➡️ Sonraki**: [Yapay Zekâ Modeli Dağıtımı](ai-model-deployment.md)
- **🚀 İleri Düzey**: [Çoklu Aracı Çözümleri](../../examples/retail-scenario.md)

---

## Giriş

Yapay zekâ aracıları; ortamlarını algılayabilen, kararlar alabilen ve belirli hedeflere ulaşmak için eyleme geçebilen özerk programlardır. İstemlere yanıt veren basit sohbet botlarının aksine, aracılar şunları yapabilir:

- **Araçları kullanma** - API'leri çağırma, veritabanlarında arama yapma, kod yürütme
- **Planlama ve akıl yürütme** - Karmaşık görevleri adımlara bölme
- **Bağlamdan öğrenme** - Belleği koruma ve davranışları uyarlama
- **İş birliği** - Diğer aracılarla birlikte çalışma (çok aracılı sistemler)

Bu kılavuz, Azure Developer CLI kullanarak yapay zekâ aracılarını Azure'a nasıl dağıtacağınızı gösterir (azd).

Konuşma bağlamını kullanmak model eğitimi değildir: kalıcı bellek, erişim denetimi ve saklama/uygulama tarafından yapılandırılmalıdır.

> **Foundry GA güncellemesi (2026-11-09):** Genel kullanıma sunulan `microsoft.foundry` 1.0 paketini `azd >= 1.37.0`ile yükleyin. Değerlendirmeler ayrı yüklenir; isteğe bağlı önizleme özellikleri ve aşağıdaki klasik SDK parçası, paket duyurusu kapsamında GA'ya yükseltilmemiştir. Bu kılavuz, canlı bir Azure dağıtımına değil, [GA duyurusuna](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/) ve belgelere dayanır.

## Öğrenme Hedefleri

Bu kılavuzu tamamladığınızda:
- Yapay zekâ aracılarını ve sohbet botlarından farklarını anlayacaksınız
- Önceden oluşturulmuş yapay zekâ aracı şablonlarını AZD kullanarak dağıtacaksınız
- Özel aracılar için Foundry Agents'ı yapılandıracaksınız
- Temel aracı kalıplarını uygulayacaksınız (araç kullanımı, RAG, çoklu aracı)
- Dağıtılan aracıları izleyecek ve hatalarını ayıklayacaksınız

## Öğrenme Çıktıları

Kılavuzu tamamladığınızda şunları yapabileceksiniz:
- Yapay zekâ aracı uygulamalarını tek bir komutla Azure'a dağıtma
- Aracı araçlarını ve özelliklerini yapılandırma
- Getirme destekli üretimi uygulama (RAG) aracılarla birlikte
- Karmaşık iş akışları için çoklu aracı mimarileri tasarlama
- Yaygın aracı dağıtım sorunlarını giderme

---

## 🤖 Bir Aracıyı Sohbet Botundan Farklı Kılan Nedir?

| Özellik | Sohbet Botu | Yapay Zekâ Aracısı |
|---------|---------|----------|
| **Davranış** | İstemlere yanıt verir | Özerk eylemlerde bulunur |
| **Araçlar** | Getirme veya araçlardan yararlanabilir | Genellikle hedef odaklı bir döngüde araçları kullanır |
| **Bellek** | Uygulamaya bağlıdır | Kalıcı bellek yalnızca açıkça uygulanırsa vardır |
| **Planlama** | Tek yanıt | Çok adımlı akıl yürütme |
| **İş Birliği** | Tek varlık | Diğer aracılarla birlikte çalışabilir |

### Basit Bir Benzetme

- **Sohbet botu** = Bilgi masasındaki soruları yanıtlayan yardımsever bir kişi
- **Yapay zekâ aracısı** = Sizin için arama yapabilen, randevu alabilen ve görevleri tamamlayabilen kişisel bir asistan

---

## 🚀 Hızlı Başlangıç: İlk Aracınızı Dağıtın

Bir **yeni boş çalışma dizininde**. Sondaki `.` burada başlatır; açık bir hedef belirtilmezse güncel AZD, şablon adını taşıyan bir alt dizin oluşturabilir ve kabuğun geçerli dizinini değiştirmez. Ayrı şablonları/ayrı dizinlerdeki ortamlarda tutun.

Aşağıdaki süre/ve maliyet aralıkları örnek niteliğindedir; doğrulanmış teklifler değildir. Dağıtımdan önce her örneğin güncel önkoşullarını, fiyatlandırmasını, model kotasını ve isteğe bağlı hizmetlerini kontrol edin.

### Seçenek 1: Foundry Agents Şablonu (Önerilen)

```bash
# Initialize the AI agents template
azd init --template get-started-with-ai-agents .

# Deploy to Azure
azd up
```

**Neler dağıtılır:** Örneğin güncel altyapısı ve seçilen seçenekler; model, araçlar, barındırma ve izleme kaynaklarını belirler. Sağlama işleminden önce README dosyasını ve `infra/` inceleyin; her aracı şablonunda Search veya web arayüzü olduğunu varsaymayın.

**Süre:** ~15-20 dakika
**Maliyet:** ~$100-150/ay (geliştirme)

### Seçenek 2: Prompty ile Yaratıcı Yazarlık Aracıları

```bash
# Initialize the Prompty-based agent template
azd init --template https://github.com/Azure-Samples/contoso-creative-writer .

# Deploy to Azure
azd up
```

**Neler dağıtılır:** Azure OpenAI, Bing Grounding ve Azure AI Search kullanan bir FastAPI/Prompty çok aracılı yazarlık örneği. Eski `agent-openai-python-prompty` deposu buraya yönlendirilir; bu, asgari düzeyde bir Azure Functions hava durumu aracısı şablonu değildir. Barındırma, model kotası ve Bing Grounding önkoşulları için güncel README dosyasındaki yönergeleri izleyin.

**Süre:** ~10-15 dakika
**Maliyet:** ~$50-100/ay (geliştirme)

### Seçenek 3: RAG Sohbet Aracısı

```bash
# Initialize RAG chat template
azd init --template azure-search-openai-demo .

# Deploy to Azure
azd up
```

**Neler dağıtılır:**
- ✅ Microsoft Foundry Models
- ✅ Örnek verilerle Azure AI Search
- ✅ Belge işleme işlem hattı
- ✅ Alıntılar içeren sohbet arayüzü

**Süre:** ~15-25 dakika
**Maliyet:** ~$80-150/ay (geliştirme)

### Seçenek 4: GA Foundry Paketiyle Barındırılan Aracı

Temel Python Agent Framework Responses API örneği için [barındırılan aracının baştan sona anlatımını](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) kullanın. Bu kod dağıtım yolu için Python 3.13+, güncel uv, Foundry izinleri ve bölgesel model kotası gerekir. Azure CLI kimlik bilgilerini kullanırken yerel SDK çağrıları için ayrıca kimlik doğrulaması yapın.

```bash
azd auth login
azd ext install microsoft.foundry
```

Boş dizinde örneği başlatın:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

Yeni veya mevcut bir proje seçin, `azure.yaml`öğesini inceleyin ve `azd provision`çalıştırın. Agent Inspector'ı açmak için `azd ai agent run` kullanın; ayrıca aynı dizindeki başka bir terminalden `azd ai agent invoke --local "Explain how this agent is hosted."`çalıştırın. Yerel doğrulamadan sonra `azd deploy` ve `azd ai agent invoke "Explain how this agent is hosted."` komutlarını kullanarak dağıtılan yanıtı karşılaştırın. Foundry, yüklenen kaynağı uzaktan derler; yerel kapsayıcı derlemesi gerekmez.

**Kullanım zamanı `azd ai agent init` ve `azd init --template`:**

| Yaklaşım | En Uygun Olduğu Durum | Nasıl Çalışır |
|----------|----------|------|
| `azd init --template` | Çalışan bir örnek uygulamayla başlama | Kod + altyapı içeren eksiksiz bir şablon deposunu klonlar |
| `azd ai agent init --template` | Güncel bir Foundry aracı projesini benimseme | Bir `azure.yaml` proje belgesi ve tanımlarını kullanır |

> **İpucu:** 1-3. seçenekler eksiksiz uygulama şablonlarıyla başlar; 4. seçenek GA barındırılan aracı iş akışını öğretir. Başlatma komutlarının hiçbiri eski aracı bildirimlerini otomatik olarak geçirmez. Mevcut bir projeye doğrudan aracı tanımı eklemek için bkz. [başlatma ve geçiş kılavuzu](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

Test verileri oluşturup incelemek için `azure.ai.evaluations` rubrikleri/ayrı yükleyin; bir değerlendirme yapılandırıp çalıştırmak için `azd ai eval`kullanın. İyileştirme, uyumlu bir değerlendirmeyi yeniden kullanabilir; adayı açıkça dağıtmadan önce inceleyin. Eski örnekleri yeniden kullanmadan önce [değerlendirme iş akışını](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) ve [iyileştirme geçişini](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration) izleyin. Temizlik için, yeniden kullanılan bir Foundry projesinin kaynakları `azd down`sonrasında kalır; yeni oluşturulan bir projenin kaynak grubu silinir. Bkz. [kılavuzdaki temizleme yönergeleri](microsoft-foundry-integration.md#7-clean-up-deliberately).

---

## 🏗️ Aracı Mimarisi Kalıpları

### Kalıp 1: Araçlara Sahip Tek Aracı

En basit aracı kalıbı: birden fazla aracı kullanabilen tek bir aracı.

```mermaid
graph TD
    UI[User Interface] --> Agent[AI Agent<br/>gpt-4.1]
    Agent --> Search[Search Tool]
    Agent --> Database[Database Tool]
    Agent --> API[API Tool]
```

**Şunlar için en uygun:**
- Müşteri destek botları
- Araştırma asistanları
- Veri analizi aracıları

**İlgili uygulama örneği:** `azure-search-openai-demo` genel amaçlı, rastgele araç kullanan bir aracı döngüsünü değil, RAG'i gösterir.

### Kalıp 2: RAG Aracısı (Getirme Destekli Üretim)

Yanıt oluşturmadan önce ilgili belgeleri getiren aracı.

```mermaid
graph TD
    Query[User Query] --> RAG[RAG Agent]
    RAG --> Vector[Vector Search]
    RAG --> LLM[LLM<br/>gpt-4.1]
    Vector -- Documents --> LLM
    LLM --> Response[Response with Citations]
```

**Şunlar için en uygun:**
- Kurumsal bilgi tabanları
- Belge Soru-Cevap sistemleri
- Uyumluluk ve hukuki araştırmalar

**AZD Şablonu:** `azure-search-openai-demo`

### Kalıp 3: Çoklu Aracı Sistemi

Karmaşık görevlerde birlikte çalışan birden fazla uzmanlaşmış aracı.

```mermaid
graph TD
    Orchestrator[Orchestrator Agent] --> Research[Research Agent<br/>gpt-4.1]
    Orchestrator --> Writer[Writer Agent<br/>gpt-4.1-mini]
    Orchestrator --> Reviewer[Reviewer Agent<br/>gpt-4.1]
```

**Şunlar için en uygun:**
- Karmaşık içerik üretimi
- Çok adımlı iş akışları
- Farklı uzmanlıklar gerektiren görevler

**Daha Fazla Bilgi:** [Çoklu Aracı Koordinasyon Kalıpları](../chapter-06-pre-deployment/coordination-patterns.md)

---

## ⚙️ Aracı Araçlarını Yapılandırma

Aracılar, araçları kullanabildiklerinde güçlenir. Yaygın araçları nasıl yapılandıracağınız aşağıda açıklanmıştır:

### Foundry Agents'ta Araç Yapılandırması

Bu **klasik Agent Service SDK parçası** şunları hedefler: `azure-ai-projects==1.0.0` ve `azure-ai-agents==1.1.0` ile `azure-identity`. Bu, yeni sürümlü aracı/Responses API değildir; bazı güncel Foundry şablonlarında kullanılır ve `azure.ai.agents` AZD uzantısı (farklı bir pakettir). Bu API nesillerini birbirine karıştırmayın. `PROJECT_ENDPOINT` değerini klasik bir Foundry proje uç noktasına, `MODEL_DEPLOYMENT_NAME` değerini ise mevcut ve desteklenen bir model dağıtımına ayarlayın; `az login` ile yerel olarak kimlik doğrulaması yapın ve gerekli proje izinlerini verin.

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

Bir işlev şeması kaydetmek, Python kodunu hizmette çalıştırmaz. Bu SDK'da `enable_auto_function_calls` ve `agents.runs.create_and_process(...)` kayıtlı geri çağrımları istemci işleminizde çalıştırır. Bkz. [yayımlanan SDK örneği](https://github.com/Azure/azure-sdk-for-python/blob/azure-ai-agents_1.1.0/sdk/ai/azure-ai-agents/samples/agents_tools/sample_agents_auto_function_call.py). İşiniz bittiğinde istemciyi kapatın ve örnek aracıları/ve iş parçacıklarını silin.

### Ortam Yapılandırması

Aşağıdaki adlar **örnek niteliğindeki özel şablon girdileridir;**, yerleşik AZD anahtarları değildir. Önce her değeri `infra/main.parameters.json`, altyapı ve uygulama kodu üzerinden bağlayın. `azd env set` tek başına aracının araçlarını veya yönergelerini değiştirmez.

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

## 📊 Aracıları İzleme

### Application Insights Entegrasyonu

Seçtiğiniz şablon Application Insights kaynaklarını sağlıyor ve izlemeyi yapılandırıyorsa:

```bash
# Open monitoring dashboard
azd monitor --overview

# Open the Application Insights logs view (not a streaming log tail)
azd monitor --logs

# View live metrics
azd monitor --live
```

### İzlenecek Temel Ölçümler

| Ölçüm | Açıklama | Hedef |
|--------|-------------|--------|
| Yanıt Gecikmesi | Yanıt oluşturma süresi | < 5 saniye |
| Belirteç Kullanımı | İstek başına belirteç sayısı | Maliyet açısından izleyin |
| Araç Çağrısı Başarı Oranı | Başarılı araç yürütmelerinin yüzdesi | > 95% |
| Hata Oranı | Başarısız aracı istekleri | < 1% |
| Kullanıcı Memnuniyeti | Geri bildirim puanları | > 4.0/5.0 |

### Aracılar için Özel Günlük Kaydı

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

> **Not:** Gerekli paketi yükleyin: `pip install azure-monitor-opentelemetry`. Bu paket OpenTelemetry bağımlılıklarını da getirir; içe aktarma ad alanı, `opentelemetry`.

---

## adlı bir paketin yüklenmesi gerektiği anlamına gelmez.

### 💰 Maliyetle İlgili Hususlar

Kalıba Göre Tahmini Aylık Maliyetler/Bunlar örnek planlama aralıklarıdır; teklifler veya harcama üst sınırları değildir. Bölge, model belirteçleri, Search `azd up`.

| işlem SKU'ları, araç oturumları, depolama ve trafik bu aralıkları aşabilir. Dağıtımdan önce örneğin maliyet yönergelerini ve Azure fiyatlandırmasını kontrol edin. | Kalıp | Geliştirme Ortamı |
|---------|-----------------|------------|
| Üretim | $50-100 | $200-500 |
| Tek Aracı | $80-150 | $300-800 |
| RAG Aracısı (Çoklu Aracı) | $150-300 | $500-1,500 |
| 2-3 aracı | $300-500 | $1,500-5,000+ |

### Kurumsal Çoklu Aracı

1. **Maliyet Optimizasyonu İpuçları** (Basit görevlerde gpt-4.1-mini kullanın)
   ```bash
   azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
   ```

2. **yalnızca şablonunuz bu girdiyi kullanıyorsa.** Güvenli ve yinelenen sorgular için kapsamı belirlenmiş önbelleğe alma uygulayın/Önbellek anahtarına kiracı `agent.run()` ve kullanıcı yetkilendirmesini, model dağıtımını, yönergeleri ve getirme sürümünü ekleyin; süre sonu belirleyin. Özel konuşma yanıtlarını yalnızca sorguyu kullanan işlem genelindeki bir önbellek üzerinden paylaşmayın. SDK aracı nesnesinde genel amaçlı bir

3. **yöntemi yoktur.**
   ```python
   # Set max_completion_tokens when running the agent, not during creation
   run = project_client.agents.runs.create_and_process(
       thread_id=thread.id,
       agent_id=agent.id,
       max_completion_tokens=1000  # Budget across the run; may finish as incomplete
   )
   ```

4. **Her çalıştırma için belirteç sınırları belirleyin**
   ```bash
   # Custom-template input: must map to template.scale.minReplicas
   azd env set MIN_REPLICAS "0"
   ```
   Kullanılmadığında uygun Container Apps'leri sıfıra ölçeklendirin `azd provision` Altyapı değişikliğini `azd up`veya/ile uygulayın. Sıfıra ölçeklendirme uygun bir tetikleyici gerektirir; Search, depolama veya model aracı ücretlerini durdurmaz.

---

## 🔧 Aracı Sorunlarını Giderme

### Yaygın Sorunlar ve Çözümleri

<details>
<summary><strong>❌ Aracı araç çağrılarına yanıt vermiyor</strong></summary>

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

**Yaygın nedenler:**
- Araç işlev imzası uyuşmazlığı
- Gerekli izinlerin eksik olması
- API uç noktasına erişilemiyor
</details>

<details>
<summary><strong>❌ Aracı yanıtlarında yüksek gecikme</strong></summary>

```bash
# Check Application Insights for bottlenecks
azd monitor --live

# Consider using a faster model
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd up
```

**Optimizasyon ipuçları:**
- Akış yanıtlarını kullanın
- Yanıt önbelleğe alma uygulayın
- Bağlam penceresinin boyutunu küçültün
</details>

<details>
<summary><strong>❌ Aracı yanlış veya halüsinasyon ürünü bilgiler döndürüyor</strong></summary>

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
Yönergeler ve getirme riski azaltır; hiçbiri olgusal yanıtları garanti etmez. Temellendirilmiş ve kapsam dışı soruları bilinen yanıtlarla karşılaştırarak değerlendirin.
</details>

<details>
<summary><strong>❌ Belirteç sınırı aşıldı hataları</strong></summary>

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
Bu yardımcı; rol/tanımlarını, sistem yönergelerini, görüntü belirteçlerini ve protokol ek yükünü hesaba katmaz. Bunlar ve tamamlama için yer bırakın; araç çağrısı/sonuç çiftlerini bölmeyin veya gerekli sistem yönergelerini atmayın. `tiktoken` ayrıca yükleyin. Bu, genel amaçlı bir bağlam penceresi doğrulayıcısı değildir.
</details>

---

## 🎓 Uygulamalı Alıştırmalar

### Alıştırma 1: Temel Bir Aracı Dağıtma (20 dakika)

**Hedef:** AZD kullanarak ilk yapay zekâ aracınızı dağıtın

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

**Başarı Ölçütleri:**
- [ ] Ajan soruları yanıtlar
- [ ] İzleme panosuna şu yolla erişebilir `azd monitor`
- [ ] Kaynaklar başarıyla temizlenir

### Alıştırma 2: Özel Araç Ekleme (30 dakika)

**Amaç:** Bir ajana özel bir araç ekleyin

**Başlangıç noktası:** Şuradaki klasik SDK istemcisini kullanın [Araç Yapılandırması](#tool-configuration-in-foundry-agents), farklı bir SDK sürümü kullanan gelişigüzel bir şablonu değil.

1. Bu deterministik test verisini şuraya ekleyin `agent_config.py`:
   ```python
   def get_weather(location: str) -> str:
       """Return demonstration weather, not live conditions.

       :param location: City name.
       :return: A clearly labelled fixture.
       """
       print(f"TOOL_CALLED: {location}")
       return f"Demo weather in {location}: Sunny, 72°F (fixture, not live)"
   ```
2. Arama aracı kayıt ve oluşturma bloğunu şununla değiştirin:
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
3. Yerel olarak çalıştırın (bu işlem mevcut Azure projesini çağırır ve model kullanım ücreti doğurur):
   ```bash
   python agent_config.py
   # Expected: TOOL_CALLED: Seattle, then a completed answer labelled demo data.
   ```

**Başarı Ölçütleri:**
- [ ] Ajan, hava durumuyla ilgili sorguları tanır
- [ ] Araç doğru şekilde çağrılır
- [ ] Yanıt hava durumu bilgilerini içerir

### Alıştırma 3: RAG Ajanı Oluşturma (45 dakika)

**Amaç:** Belgelerinizden gelen soruları yanıtlayan bir ajan oluşturun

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

**Başarı Ölçütleri:**
- [ ] Ajan, yüklenen belgelerden yararlanarak yanıt verir
- [ ] Yanıtlarda kaynak gösterimleri bulunur
- [ ] Kapsam dışı test soruları, dayanaksız iddialarda bulunmadan ele alınır (gelecekteki her soru için bir garanti değildir)

Eğer `USE_CLOUD_INGESTION=true`, örneğin bulut alımı/yükleme iş akışını kullanın; yerel sarmalayıcı alım adımını özellikle atlar. Test ettikten sonra `azd down` RAG ortamında çalıştırın ve silinecek kaynakları inceleyin.

---

## 📚 Sonraki Adımlar

Artık yapay zekâ ajanlarını anladığınıza göre bu ileri düzey konuları keşfedin:

| Konu | Açıklama | Bağlantı |
|-------|-------------|------|
| **Çok Ajanlı Sistemler** | Birlikte çalışan birden fazla ajanla sistemler oluşturun | [Perakende için Çok Ajanlı Sistem Örneği](../../examples/retail-scenario.md) |
| **Koordinasyon Kalıpları** | Orkestrasyon ve iletişim kalıplarını öğrenin | [Koordinasyon Kalıpları](../chapter-06-pre-deployment/coordination-patterns.md) |
| **Üretim Ortamına Dağıtım** | Kurumsal kullanıma hazır ajan dağıtımı | [Üretim Ortamında Yapay Zekâ Uygulamaları](../chapter-08-production/production-ai-practices.md) |
| **Ajan Değerlendirmesi** | Ajan performansını test edin ve değerlendirin | [Yapay Zekâ Sorun Giderme](../chapter-07-troubleshooting/ai-troubleshooting.md) |
| **Yapay Zekâ Atölyesi Laboratuvarı** | Uygulamalı: Yapay zekâ çözümünüzü AZD'ye hazır hâle getirin | [Yapay Zekâ Atölyesi Laboratuvarı](ai-workshop-lab.md) |

---

## 📖 Ek Kaynaklar

### Resmî Belgeler
- [Microsoft Foundry Agent Service](https://learn.microsoft.com/azure/ai-services/agents/)
- [Microsoft Foundry Agent Service Hızlı Başlangıç](https://learn.microsoft.com/azure/ai-services/agents/quickstart)
- [Semantic Kernel Agent Framework](https://learn.microsoft.com/semantic-kernel/)

### Ajanlar için AZD Şablonları
- [Yapay Zekâ Ajanlarıyla Başlayın](https://github.com/Azure-Samples/get-started-with-ai-agents)
- [Prompty ile Yaratıcı Yazarlık Ajanları](https://github.com/Azure-Samples/contoso-creative-writer)
- [Azure Search OpenAI Demo](https://github.com/Azure-Samples/azure-search-openai-demo)

### Topluluk Kaynakları
- [Awesome AZD - Ajan Şablonları](https://azure.github.io/awesome-azd/?tags=ai-agents)
- [Azure AI Discord](https://discord.gg/microsoft-azure)
- [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG)

### Düzenleyiciniz için Ajan Becerileri
- [**Microsoft Azure Ajan Becerileri**](https://skills.sh/microsoft/github-copilot-for-azure) - GitHub Copilot, Cursor veya desteklenen herhangi bir ajanda Azure geliştirme için yeniden kullanılabilir yapay zekâ ajanı becerilerini yükleyin. Şunlara yönelik becerileri içerir: [Azure AI](https://skills.sh/microsoft/github-copilot-for-azure/azure-ai), [Microsoft Foundry](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry), [dağıtım](https://skills.sh/microsoft/github-copilot-for-azure/azure-deploy), ve [tanılama](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics):
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**Gezinme**
- **Önceki Ders**: [Microsoft Foundry Entegrasyonu](microsoft-foundry-integration.md)
- **Sonraki Ders**: [Yapay Zekâ Modeli Dağıtımı](ai-model-deployment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->