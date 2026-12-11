# 1. Bir Şablon Seçin

> [!TIP]
> **Bu modülün sonunda şunları yapabileceksiniz:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. Bir İnşaat Benzetmesi

Kurumsal kullanıma hazır modern bir yapay zekâ uygulamasını _sıfırdan_ oluşturmak göz korkutucu olabilir. Bu, yeni evinizi tuğla tuğla kendi başınıza inşa etmeye biraz benzer. Evet, yapılabilir! Ancak istenen sonuca ulaşmanın en etkili yolu bu değildir! 

Bunun yerine, genellikle mevcut bir _tasarım planıyla_, başlar ve bunu kişisel gereksinimlerimize göre özelleştirmek için bir mimarla birlikte çalışırız. Akıllı uygulamalar geliştirirken izlememiz gereken yaklaşım da tam olarak budur. Önce, sorun alanınıza uygun bir tasarım mimarisi bulun. Ardından çözümü özel senaryonuza göre özelleştirmek ve geliştirmek için bir çözüm mimarıyla birlikte çalışın.

Peki bu tasarım planlarını nerede bulabiliriz? Bu planları kendi başımıza nasıl özelleştirip dağıtacağımızı bize öğretmeye istekli bir mimarı nasıl bulabiliriz? Bu atölyede sizi üç teknolojiyle tanıştırarak bu soruları yanıtlıyoruz:

1. [Azure Developer CLI](https://aka.ms/azd) - yerel geliştirmeden başlayıp (derleme) aşamasından buluta dağıtıma (yayına alma).
1. [Microsoft Foundry Templates](https://ai.azure.com/templates) - yapay zekâ çözüm mimarisi dağıtmak için örnek kod, altyapı ve yapılandırma dosyaları içeren standartlaştırılmış açık kaynak depolar.
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) - Azure bilgisiyle desteklenen ve kod tabanında gezinmemize, doğal dil kullanarak değişiklikler yapmamıza rehberlik edebilen bir kodlama aracısı.

Bu araçlar elimizdeyken artık doğru şablonu _keşfedebilir,_ onu _dağıtarak çalıştığını doğrulayabilir ve_ özelleştirip _belirli senaryolarımıza uygun hâle getirebiliriz. Haydi başlayalım ve bunların nasıl çalıştığını öğrenelim._ belirli senaryolarımıza uygun hâle getirebiliriz. Haydi başlayalım ve bunların nasıl çalıştığını öğrenelim.


---

## 2. Azure Developer CLI

Azure Developer CLI [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (ya da `azd`) geliştirme ortamınızda ve CI (geliştirme) ve CI/CD (DevOps) ortamlarında tutarlı şekilde çalışan, geliştirici dostu komutlarla koddan buluta yolculuğunuzu hızlandırabilen açık kaynaklı bir komut satırı aracıdır.

Azure Developer CLI ile `azd`, dağıtım süreciniz şu kadar basit olabilir:

- `azd init` - Mevcut bir AZD şablonundan yeni bir yapay zekâ projesi başlatır.
- `azd up` - Altyapıyı sağlar ve uygulamanızı tek adımda dağıtır.
- `azd monitor` - Dağıtılan uygulamanız için gerçek zamanlı izleme ve tanılama olanağı sunar.
- `azd pipeline config` - Azure'a dağıtımı otomatikleştirmek için CI/CD işlem hatlarını kurar.

**🎯 | ALIŞTIRMA**: <br/> Şimdi mevcut atölye ortamınızda `azd` komut satırı aracını keşfedin. Bu ortam GitHub Codespaces, bir dev container veya önkoşulları yüklenmiş yerel bir kopya olabilir. Aracın neler yapabileceğini görmek için şu komutu yazarak başlayın:

```bash title="" linenums="0"
azd help
```

![Akış](../../../../../translated_images/tr/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. AZD Şablonu

AZD'nin `azd` bunu yapabilmesi için sağlanacak altyapıyı, uygulanacak yapılandırma ayarlarını ve dağıtılacak uygulamayı bilmesi gerekir. İşte bu noktada [AZD şablonları](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) devreye girer. 

AZD şablonları, çözüm mimarisini dağıtmak için gereken örnek kodu, altyapıyı ve yapılandırma dosyalarını bir araya getiren açık kaynaklı depolardır.
Kod Olarak Altyapı _yaklaşımını kullanarak_ (IaC) şablon kaynak tanımlarının ve yapılandırma ayarlarının, uygulamanın kaynak kodu gibi (sürüm denetiminde tutulmasını) sağlar; böylece projedeki kullanıcılar için yeniden kullanılabilir ve tutarlı iş akışları oluşturur.

Kendi _senaryonuz_ için bir AZD şablonu oluştururken veya yeniden kullanırken şu soruları göz önünde bulundurun:

1. Ne geliştiriyorsunuz? → Bu senaryoya yönelik başlangıç kodu içeren bir şablon var mı?
1. Çözümünüzün mimarisi nasıl? → Gerekli kaynakları içeren bir şablon var mı?
1. Çözümünüz nasıl dağıtılıyor? → Ön işleme `azd deploy` ve son işleme/kancalarını düşünün!!
1. Bunu daha da nasıl iyileştirebilirsiniz? → Yerleşik izleme ve otomasyon işlem hatlarını düşünün!

**🎯 | ALIŞTIRMA**: <br/> 
Awesome AZD [galerisini ziyaret edin ve şu anda sunulan 250'den fazla şablonu filtreleri kullanarak keşfedin. Şunlarla uyumlu bir şablon bulup bulamayacağınıza bakın:](https://azure.github.io/awesome-azd/) senaryo _gereksinimleriniz._ senaryo gereksinimleriniz.

![Kod](../../../../../translated_images/tr/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. Yapay Zekâ Uygulaması Şablonları

Yapay zekâ destekli uygulamalar için Microsoft, **Microsoft Foundry** ve **Foundry Agents**. özelliklerini içeren özel şablonlar sunar. Bu şablonlar, akıllı ve üretime hazır uygulamalar geliştirme yolculuğunuzu hızlandırır.

### Microsoft Foundry ve Foundry Agents Şablonları

Dağıtmak için aşağıdan bir şablon seçin. Her şablon [Awesome AZD](https://azure.github.io/awesome-azd/) üzerinde bulunur ve tek bir komutla başlatılabilir.

| Şablon | Açıklama | Dağıtım Komutu |
|----------|-------------|----------------|
| **[RAG ile Yapay Zekâ Sohbeti](https://github.com/Azure-Samples/azure-search-openai-demo)** | Aramayla temellendirilmiş sohbet uygulaması | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Yapay Zekâ Aracılarıyla Başlayın](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Bu atölye boyunca kullanılan, aracı destekli sohbet uygulaması | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Yapay Zekâ Sohbetiyle Başlayın](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Başlangıç düzeyinde yapay zekâ sohbet uygulaması | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

Bunlar alternatiflerdir: boş dizinlerinin her birinde **tek bir** şablonu başlatın. Sondaki `.` seçeneği bu dizini belirtir; geçerli AZD sürümlerinde bunu eklemezseniz şablonun adını taşıyan bir alt dizin oluşturulur. Başlatma işlemi bir projeyi indirir; `azd up` ise önkoşulları, kaynakları, bölge desteğini ve kotayı gözden geçirmenizin ardından ücretli dağıtımı gerçekleştirir.

### Hızlı Başlangıç

1. **Şablonlara göz atın**: Şu adresi ziyaret edin: [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) ve `AI`, `Agents`seçeneğine göre filtreleyin ya da `Microsoft Foundry`
2. **Şablonunuzu seçin**: Kullanım senaryonuza uygun olanı seçin
3. **Başlatın**: Seçtiğiniz şablon için `azd init` komutunu çalıştırın
4. **Dağıtın**: Şu komutu çalıştırın: `azd up` kaynakları sağlamak ve dağıtmak için

**🎯 | ALIŞTIRMA**: <br/>
Senaryonuza göre yukarıdaki şablonlardan birini seçin:

- **Bu atölyeye devam ediyorsanız?** → Şunu seçin: **Yapay Zekâ Aracılarıyla Başlayın**
- **Aramayla temellendirilmiş sohbet oluşturuyorsanız?** → Şunu ayrıca keşfedin: **RAG ile Yapay Zekâ Sohbeti** ayrı olarak
- **Farklı bir mimariye mi ihtiyacınız var??** → Galeride arama yapın ve gerçek depoyu, uygulama durumunu ve önkoşulları doğrulayın

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Daha Fazla Şablon Keşfedin**
> Awesome AZD [Galerisi](https://azure.github.io/awesome-azd/) 250'den fazla şablon içerir. Dil, çerçeve ve Azure hizmetlerine yönelik özel gereksinimlerinize uyan şablonları bulmak için filtreleri kullanın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->