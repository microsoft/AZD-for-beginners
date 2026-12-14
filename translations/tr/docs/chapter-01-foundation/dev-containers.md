# azd için Dev Containers ve GitHub Codespaces

**Bölüm Navigasyonu:**
- **📚 Kurs Ana Sayfası**: [Yeni Başlayanlar İçin AZD](../../README.md)
- **📖 Geçerli Bölüm**: Bölüm 1 - Temeller ve Hızlı Başlangıç
- **⬅️ Önceki**: [Kendi Uygulamanızı Getirin](bring-your-own-app.md)
- **🚀 Sonraki Bölüm**: [Bölüm 2: Önce Yapay Zekâ Odaklı Geliştirme](../chapter-02-ai-development/README.md)

> Komut ve yapılandırma incelemesi hedefi: `azd 1.37.2` (Kasım 2026). Bu inceleme kapsamında kapsayıcı derlemeleri ve Azure dağıtımları çalıştırılmadı.

## Giriş

Her makineye azd, doğru dil çalışma zamanı, Docker ve Azure CLI'ı yüklemek zahmetlidir ve “benim makinemde çalışıyor” diyen bir öğreticinin başkasında başarısız olmasının bir numaralı nedenidir. Bir **geliştirme kapsayıcısı** tüm araç zincirinizi tek bir dosyada tanımlayarak bu sorunu çözer. Projeyi VS Code'da veya GitHub Codespaces'te açan herkes, azd önceden yüklenmiş olarak aynı ortamı elde eder. Bu derste nasıl ekleyeceğiniz gösterilir.

## Öğrenme Hedefleri

Bu dersin sonunda şunları yapabileceksiniz:
- Geliştirme kapsayıcısının ne olduğunu ve azd kullanımına nasıl yardımcı olduğunu anlamak
- Bir projeye temel bir `.devcontainer/devcontainer.json` eklemek
- Dev Container özellikleri aracılığıyla azd, Azure CLI ve Docker'ı dahil etmek *özellikleri*
- Projeyi GitHub Codespaces'te veya VS Code'da açmak

## Öğrenme Çıktıları

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:
- Bir azd projesi için `devcontainer.json` hazırlamak
- Elle yükleme yapmadan azd ve Azure araçlarını eklemek
- Bir kapsayıcının veya Codespace'in içinden `azd up` çalıştırmak

---

## Geliştirme Kapsayıcısı Nedir?

Geliştirme kapsayıcısı, deponuzdaki bir `.devcontainer/devcontainer.json` dosyasıyla tanımlanan Docker tabanlı bir geliştirme ortamıdır. Projeyi açtığınızda:

- **VS Code** (Dev Containers uzantısıyla) kapsayıcıyı oluşturur ve ona bağlanır.
- **GitHub Codespaces** aynı kapsayıcıyı bulutta oluşturur ve tarayıcı tabanlı bir düzenleyici sunar.

Her iki durumda da tüm katkıda bulunanlar aynı araçlara sahip olur; “azd'yi yükledin mi?” sorununu gidermeye gerek kalmaz.

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## Adım 1: devcontainer Dosyasını Oluşturun

Oluşturun `.devcontainer/devcontainer.json` projenizin kök dizininde:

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

Her bölümün yaptığı iş:

| Anahtar | Amaç |
|-----|---------|
| `image` | Kapsayıcı için temel işletim sistemi |
| `features` | Önceden oluşturulmuş yükleyiciler — burada: Azure CLI, **azd**, Docker ve Node.js |
| `customizations.vscode.extensions` | azd ve Bicep VS Code uzantılarını otomatik olarak yükler |
| `forwardPorts` | Uygulamanızın bağlantı noktasını tarayıcınıza açar |
| `postCreateCommand` | Kapsayıcı oluşturulduktan sonra bir kez çalışır (burada, bir doğruluk denetimi) |

> Özelliğin sürümü (`azd:0`) ile yüklenen CLI sürümü farklıdır. Özelliğin `version` seçeneğini `"1.40.2"` CLI sürümünü sabitlemek için ayarlayın; özellik etiketi olarak CLI sürümü kullanmayın. Bu sabitleme 10 Aralık 2026'da yenilendi; yukarıdaki Kasım incelemesi tarihsel olarak geçerliliğini korur.

Kurs deposu, yayımlanmış Python 3.15/Debian Bookworm geliştirme
imajını ve Node.js 26 LTS'yi kullanır. Uygulama imajları ayrıca test edildi;
bu, eksiksiz bir Codespaces veya Dev Containers özellik derlemesini onaylamaz.

---

## Adım 2: Özelliği Uygulamanızın Diline Uygun Hale Getirin

Uygulamanızın kullandığı dile uygun `node` özelliğiyle değiştirin:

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

Yerel olarak imaj oluştururken `docker-in-docker` kullanmaya devam edin. Yapılandırılmış bir uzak ACR derlemesi (`docker.remoteBuild: true`) alternatif olabilir; yalnızca ana makinenin türü her zaman yerel Docker gerektirmez.

---

## Adım 3: Açın

**VS Code'da:**
1. uzantısını **Dev Containers** yükleyin.
2. Proje klasörünü açın.
3. İstendiğinde **Kapsayıcıda Yeniden Aç** 'a tıklayın (veya *Dev Containers: Kapsayıcıda Yeniden Aç*).

**komutunu çalıştırın:**
1. GitHub Codespaces'te
2. Depoyu GitHub'a gönderin. **Kod → Codespaces → main üzerinde codespace oluştur**.
3. 'a tıklayın

Kapsayıcının oluşturulmasını bekleyin; azd terminalde kullanıma hazırdır.
Deponun oluşturma sonrası komutu, bir TLS el sıkışma hatası nedeniyle Python paketlerini indiremezse önce ağınızı ve kuruluşunuzun yönergelerini kontrol edin.
Genel Tsinghua PyPI yansısını kullanmaya güveniyor ve kullanma izniniz varsa,
kapsayıcı yapılandırmasını değiştirmeden komutu kapsayıcı terminalinde bir kez
yeniden deneyebilirsiniz:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Bu, paket isteklerini üçüncü taraf yansı sunucusuna gönderir ve TLS
doğrulamasını etkin tutar. Bu, isteğe bağlı bir geçici çözümdür; zorunlu değildir.

---

## Adım 4: Kapsayıcının İçinden Dağıtım Yapın

Kapsayıcıda azd önceden yüklüdür; bu nedenle normal iş akışı sorunsuz çalışır:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **Neden `--use-device-code`?** Uzak bir kapsayıcıda veya Codespace'te yönlendirme yapılacak yerel bir tarayıcı olmadığından, cihaz koduyla oturum açmak güvenilir yöntemdir. Oturum açmayı tamamlamak için bir kodu tarayıcı sekmesine yapıştırırsınız.

---

## Sık Karşılaşılan Sorunlar

| Sorun | Çözüm |
|---------|-----|
| `azd up` bir imaj oluşturamıyor | özelliğini `docker-in-docker` ekleyin |
| Codespaces'te tarayıcıyla oturum açma takılıyor | kullanın `azd auth login --use-device-code` |
| Ekip arkadaşlarının araçları farklı | CLI'ı azd özelliğinin `version` seçeneği aracılığıyla sabitleyin ve dil çalışma zamanlarını sabitleyin |
| Uygulamaya tarayıcıdan erişilemiyor | Bağlantı noktasını `forwardPorts` |

---

## bölümüne ekleyin

- Özet
- Geliştirme kapsayıcısı, azd araç zincirinizi herkes için yeniden üretilebilir hale getirir. *Dev Container özellikleri aracılığıyla azd, Azure CLI ve Docker'ı ekleyin*.
- Dil özelliğini uygulamanıza uygun hale getirin ve kapsayıcı ana makineleri için `docker-in-docker` kullanmaya devam edin.
- Codespaces içinde çalışırken cihaz koduyla oturum açın.

---

## 🔗 Navigasyon

| Yön | Kaynak |
|-----------|----------|
| **Önceki** | [Kendi Uygulamanızı Getirin](bring-your-own-app.md) |
| **Bölüm Ana Sayfası** | [Bölüm 1: Temeller ve Hızlı Başlangıç](README.md) |
| **Sonraki Bölüm** | [Bölüm 2: Önce Yapay Zekâ Odaklı Geliştirme](../chapter-02-ai-development/README.md) |

## 📖 İlgili Kaynaklar

- [Kurulum ve Yapılandırma](installation.md)
- [Komut Hızlı Başvuru Kılavuzu](../../resources/cheat-sheet.md)
- [Resmî Dev Containers belirtimi](https://containers.dev/)
- [azd Dev Container özelliği](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->