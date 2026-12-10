# 3. Bir Şablonu Parçalara Ayırma

> [!TIP]
> **Bu Modülün Sonunda Şunları Yapabileceksiniz:**

    - [ ] Use GitHub Copilot and optional MCP tools for Azure documentation and read-only exploration
    - [ ] Identify the template's application, infrastructure, configuration, and test entry points
    - [ ] Verify generated explanations against actual repository files
    - [ ] **Lab 3:** Trace one request and one configuration input through the project

---

## 1. GitHub Copilot'ı etkinleştirme

VS Code'da başlatılmış AI örneğini açın ve [GitHub Copilot'ı](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode). Uygun bir plana sahip bir hesapla oturum açın; kullanım sınırları değişiklik gösterir. Değişikliklere izin vermeden önce Copilot'tan depoyu açıklamasını isteyin.

### İsteğe bağlı MCP sunucuları

Bu hizmetler ek araçlar sağlayabilir:

- [Azure MCP Server](https://learn.microsoft.com/azure/developer/azure-mcp-server/overview)
- [Microsoft Learn MCP Server](https://learn.microsoft.com/training/support/mcp)

VS Code'da [MCP yapılandırma kılavuzunu](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) gözden geçirin ve `.vscode/mcp.json` gerekirse oluşturun:

```json
{
  "servers": {
    "Azure MCP Server": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@azure/mcp@latest", "server", "start"]
    },
    "microsoft.docs.mcp": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

Bu `npx` komutu, desteklenen bir Node.js/npm kurulumu gerektirir ve yürütülebilir kod indirir. Paketi gözden geçirin ve ekibiniz için tekrarlanabilir bir kurulum sağlamak üzere onaylanmış bir sürümü sabitleyin. Sunucuları VS Code'un MCP denetimlerini kullanarak başlatın ve kullanılabilir araçlarını inceleyin; adlar sürümler arasında değişebilir.

**Kimlik doğrulama ayrı bir konudur.** AZD için `azd auth login` kullanın. Araçları için Azure MCP'nin belgelenmiş kimlik doğrulama akışını izleyin; yalnızca AZD'de oturum açmak bir MCP oturumu oluşturmaz. Bir alıştırma veya kanca Azure CLI'yi çağırdığında ayrıca `az login` kullanın.

Salt okunur istemleri deneyin:

1. “Azure Developer CLI yapılandırma belgelerini bulmak için Microsoft Learn MCP'yi kullan.”
2. “Bu deponun `azure.yaml`bölümünü açıkla; her kancayı uygulayan dosyalara atıfta bulun.”
3. “Kullanılabilir Azure MCP araçlarını kullanarak hiçbir şeyi değiştirmeden dağıtılmış kaynaklarımı listele.”

Seçili kiracıyı/aboneliği ve önerilen her araç çağrısını denetleyin. Mimariyi keşfetmek için kaynak oluşturma, silme veya erişim değişikliklerini onaylamayın.

## 2. Mimarinin anlaşılması

Örnek, Azure Container Apps'te bir Python FastAPI arka ucu ve bir React/TypeScript ön ucu barındırır. Arka uç, bir Microsoft Foundry projesindeki aracıyla iletişim kurar. Bilgi getirme ve gözlemlenebilirlik, etkinleştirilen şablon özelliklerine ve kurulumun başarılı olmasına bağlıdır; yalnızca uygulama dağıtıldı diye bunların çalışacağı garanti edilmez.

![Örnek mimari](../../../../../translated_images/tr/architecture.8cec470ec15c65c7.webp)

Bu diyagramı [güncel upstream dağıtım kılavuzuyla](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deployment.md) ve gerçek kaynaklarınızla karşılaştırın. Yapılandırılmış model dağıtımını, aracı araçlarını, yönetilen kimliği, rol atamalarını ve isteğe bağlı AI Search/Application Insights kaynaklarını denetleyin.

**Alıştırma:** Copilot'tan bir sohbet isteğini dosya ve işlev referanslarıyla birlikte ön uçtan API üzerinden Foundry'ye kadar izlemesini isteyin. Bu referansları açın ve açıklamayı doğrulayın. Yalnızca bir diyagrama bakarak kimlik doğrulamanın, yönlendirmenin veya yetkilendirmenin uygulandığı sonucuna varmayın.

## 3. Depo yapısı

Aşağıdaki seçili yollar, 4 Kasım 2026'da örneğe göre denetlenmiştir. Başlattığınız sürüm asıl başvuru kaynağınızdır:

```text
get-started-with-ai-agents/
  azure.yaml
  docker-compose.yaml
  requirements-dev.txt
  .devcontainer/
  infra/
    main.bicep
    main.parameters.json
    api.bicep
    core/
  src/
    Dockerfile
    pyproject.toml
    requirements.txt
    api/
      main.py
      routes.py
      search_index_manager.py
    frontend/
      package.json
      src/
    files/
  scripts/
    validate_env_vars.sh
    validate_env_vars.ps1
    postdeploy.sh
    postdeploy.ps1
  tests/
    test_evaluation.py
    test_red_teaming.py
  docs/
    deployment.md
    deploy_customization.md
    ai_search.md
    observability.md
    local_development.md
    troubleshooting.md
```

### Altyapı ve yapılandırma

`infra/main.bicep` kaynakları düzenler; `main.parameters.json` şablon girdilerini AZD ortam değerlerine bağlar. `azure.yaml` uygulama hizmetini ve yaşam döngüsü kancalarını seçer. Gerçekte neyin değiştiğini bulmak için `USE_AZURE_AI_SEARCH_SERVICE` gibi bir girdiyi bu dosyalarda izleyin.

### Uygulama ve kimlik

Şunları `src/api/` ve `src/frontend/` birlikte okuyun. Aracının nerede oluşturulduğunu veya alındığını, yönergelerin nerede yapılandırıldığını,/araçların nerede yapılandırıldığını ve her Azure çağrısında hangi kimliğin kullanıldığını belirleyin. Şu konumun altındaki örnek dosyalar `src/files/` üretim kataloğu veya yetkilendirme modeli değil, gösterim amaçlı verilerdir.

### Testler ve gözlemlenebilirlik

Güncel değerlendirme ve kırmızı takım testlerinin giriş noktaları şurada bulunur: `tests/`; daha önceki `evals/` ve `airedteaming/` dizin başvuruları bu örnek için geçersizdir. Bulut testlerini çalıştırmadan önce ön koşullar ve maliyetler için `docs/observability.md` dosyasını okuyun. Bu Python testleri, isteğe bağlı `azure.ai.evaluations` AZD uzantısından ayrıdır.

## 4. Bulgularınızı doğrulayın

- Bir örnek soru için API yolunu, aracı etkileşimini ve bilgi getirme kodunu belirleyin.
- Foundry'ye hangi kimliğin eriştiğini ve uç noktasını hangi yapılandırmanın seçtiğini açıklayın.
- Gerçek pre-up ve post-deploy betiklerini ve bunların hata işleme davranışını bulun.
- Dağıtımınızda bulunmayan bağımlılıkları veya isteğe bağlı özellikleri listeleyin.

Şununla devam edin: [Bir Şablonu Yapılandırma](4-Configure-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->