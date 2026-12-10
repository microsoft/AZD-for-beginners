# AZD For Beginners'a Katkıda Bulunma

AZD For Beginners kursuna katkıda bulunmaya gösterdiğiniz ilgi için teşekkür ederiz! Bu belge, katkıda bulunanlar için yönergeler ve bilgiler sunar.

## Nasıl Katkıda Bulunabilirsiniz

### Sorun Bildirme

Hata veya yanlışlık bulursanız ya da iyileştirme önerileriniz varsa:

1. **Mevcut Sorunları Kontrol Edin**: Arama yaparak [mevcut sorunlarda](https://github.com/microsoft/azd-for-beginners/issues) yinelenen kayıtları önleyin
2. **Yeni Bir Sorun Oluşturun**: Uygun sorun şablonunu kullanın
3. **Ayrıntıları Belirtin**: Yeniden oluşturma adımlarını, beklenen davranışı ve uygunsa ekran görüntülerini ekleyin

### Değişiklik Önerme

1. **Depoyu Fork'layın**: Projenin kendi fork'unuzu oluşturun
2. **Dal Oluşturun**: Değişiklikleriniz için bir özellik dalı oluşturun
3. **Değişiklik Yapın**: Kodlama ve belgelendirme standartlarımıza uyun
4. **Değişikliklerinizi Test Edin**: Tüm bağlantıların çalıştığını ve içeriğin doğru görüntülendiğini doğrulayın
5. **Pull Request Gönderin**: Değişikliklerinizi açıkça açıklayın

### Katkı Türleri

Aşağıdaki katkı türlerini memnuniyetle karşılıyoruz:

#### İçerik İyileştirmeleri
- Yazım, dil bilgisi ve biçimlendirme hatalarını düzeltin
- Mevcut belgelerin anlaşılırlığını artırın
- Güncelliğini yitirmiş bilgileri güncelleyin
- Eksik açıklamalar veya bağlam ekleyin

#### Yeni Örnekler
- Gerçek dünya dağıtım senaryoları ekleyin
- Yaygın kullanım örnekleri için yeni AZD şablonları oluşturun
- Ek kod örnekleri ve alıştırmalar sağlayın

#### Çeviri Desteği
- Mevcut çevirilerin bakımına yardımcı olun
- Çeviri kalitesini artırın
- Yeni içerikler için çeviriler ekleyin

#### Hata Bildirimleri
- Bozuk bağlantıları veya hatalı kod örneklerini bildirin
- Belgelendirmedeki tutarsızlıkları belirleyin
- Erişilebilirlik sorunlarını bildirin

## Katkı Yönergeleri

### Belgelendirme Standartları

- Açık ve yeni başlayanlara uygun bir dil kullanın
- Öğrenme hedeflerini ve kazanımlarını belirtin
- Beklenen çıktılarla birlikte adım adım talimatlar verin
- İlgili içeriğe gezinme bağlantıları ekleyin
- Tutarlı biçimlendirme ve Markdown stili kullanın

### Kod Örnekleri

- Tüm kod örneklerinin test edildiğinden ve çalıştığından emin olun
- Temel kavramları açıklayan yorumlar ekleyin
- Azure ve AZD en iyi uygulamalarına uyun
- Uygun olduğunda beklenen çıktıyı belirtin

### İngilizce Belgeleri Doğrulama

Depo kök dizininden mevcut geliştirme gereksinimlerini yükleyin ve şu komutu çalıştırın:

```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s .github/scripts -p "test_*.py"
python .github/scripts/check_links.py
python -m mkdocs build --strict --config-file workshop/mkdocs.yml
```

Çevrimdışı bağlantı denetleyicisi İngilizce Markdown/HTML yollarını, başlıkları, açıkça belirtilen sabit bağlantıları ve boş bağlantı yer tutucularını denetler. Oluşturulan `translations/` ve `translated_images/`bu dizinlere yönlendiren bağlantılar da dahil olmak üzere bu dizinleri denetim dışında tutar. Harici web sitelerini getirmez veya Azure dağıtımlarını doğrulamaz. Hataları ve harici URL envanterini ayrı bir ağ denetimi için dışa aktarmak üzere `--json <report-path>` komutunu kullanın. Teknik talimatları değiştirirken güncel üst kaynak komutlarını ve örneklerin ön koşullarını doğrulayın; test edilmiş uygulamalarla tasarım taslaklarını birbirinden ayırın.

### İşlem İletileri

Açık ve açıklayıcı işlem iletileri kullanın:
- `docs: fix typo in installation guide`
- `feat: add new container app example`
- `fix: correct broken link in chapter 2`

## Davranış Kuralları

Lütfen topluluğumuzun sıcak ve kapsayıcı kalmasını sağlamak için [Davranış Kurallarımızı](CODE_OF_CONDUCT.md) okuyun ve bunlara uyun.

## Yardım Alma

- **Sorular**: Arama yapın veya bir [GitHub sorunu](https://github.com/microsoft/AZD-for-beginners/issues)
- **Topluluk**: Bize katılın: [Azure Discord](https://discord.gg/microsoft-azure)
- **Belgelendirme**: Şunları inceleyin: [Azure Developer CLI belgeleri](https://learn.microsoft.com/azure/developer/azure-developer-cli/)

## Lisans

Bu depoya katkıda bulunarak katkılarınızın şu lisans kapsamında sunulmasını kabul etmiş olursunuz: [MIT Lisansı](../../LICENSE).

---

AZD For Beginners'ı topluluk için daha iyi bir öğrenme kaynağı hâline getirmeye yardımcı olduğunuz için teşekkür ederiz!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->