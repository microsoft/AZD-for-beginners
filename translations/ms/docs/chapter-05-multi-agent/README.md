# Bab 5: Penyelesaian AI Berbilang Ejen

**📚 Kursus**: [AZD untuk Pemula](../../README.md) | **⏱Tempoh**: 2–3 jam | **⭐ Kerumitan**: Lanjutan

---

## Gambaran Keseluruhan

Bab ini membincangkan corak seni bina berbilang ejen lanjutan, orkestrasi ejen dan kerja reka bentuk yang diperlukan untuk pelaksanaan produksi.

> **Skop semakan:** Panduan arahan bab disemak berdasarkan `azd 1.37.2`
> pada bulan November. Pengesahan sampel [pada bulan Disember](../../examples/VALIDATION.md)
> menggunakan `azd 1.40.2`; panggilan model runcit tidak mengesahkan aplikasi berbilang ejen yang berfungsi.

## Objektif Pembelajaran

Dengan melengkapkan bab ini, anda akan dapat:
- Memahami corak seni bina berbilang ejen
- Melaksanakan sistem ejen AI yang diselaraskan
- Melaksanakan komunikasi antara ejen
- Mengenal pasti keperluan pelaksanaan dan operasi sebelum produksi

---

## 📚 Pelajaran

| # | Pelajaran | Penerangan | Masa |
|---|--------|-------------|------|
| 1 | [Asas Berbilang Ejen](multi-agent-basics.md) | Amali: laksanakan aplikasi berbilang ejen yang berfungsi dengan `azd up` | 45 min |
| 2 | [Corak Penyelarasan](../chapter-06-pre-deployment/coordination-patterns.md) | Strategi orkestrasi ejen (diteruskan dalam Bab 6) | 30 min |
| 3 | [Pelaksanaan Templat ARM](../../examples/retail-multiagent-arm-template/README.md) | Rangka infrastruktur dan semakan model sintetik; tiada aplikasi ejen | Bergantung pada pelan |

> **Mulakan dengan Pelajaran 1.** Inilah satu-satunya pelajaran amali sepenuhnya yang boleh dilaksanakan dalam bab ini. Pelajaran 2 terdapat dalam Bab 6 (ia dikongsi dengan perancangan sebelum pelaksanaan), dan [Penyelesaian Berbilang Ejen Runcit](../../examples/retail-scenario.md) ialah pelan tindakan seni bina—rujukan reka bentuk, bukannya templat satu arahan.

---

## 🚀 Mula Pantas

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Pendekatan yang mana?** Gunakan `azd init --template` untuk bermula daripada sampel yang berfungsi. Gunakannya `azd ai agent init` secara interaktif, atau `azd ai agent init --template <path-to-azure.yaml>` untuk menggunakan projek ejen semasa. Lihat [Rujukan AZD AI CLI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) untuk keperluan versi dan pemindahan penilaian.

Jalankan alternatif ini dalam folder kosong yang berasingan. Aliran kerja GA Foundry memerlukan `azd >= 1.37.0`; aliran interaktifnya tidak menjana saluran paip Service Bus tersuai dalam pelajaran penyelarasan. Untuk ujian setempat, pelaksanaan kod dan pembersihan projek baharu berbanding projek sedia ada, ikuti [panduan langkah demi langkah ejen yang dihoskan](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Seni Bina Berbilang Ejen

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Penyelesaian Pilihan: Berbilang Ejen Runcit

Penyelesaian [Berbilang Ejen Runcit](../../examples/retail-scenario.md) mencadangkan seni bina berikut; ejen-ejen ini tidak dilaksanakan oleh
kontena pemegang tempatnya:
kontena pemegang tempat:

- **Ejen Pelanggan**: Mengendalikan interaksi dan keutamaan pengguna
- **Ejen Inventori**: Mengurus stok dan pemprosesan pesanan
- **Orkestrator**: Menyelaraskan antara ejen
- **Memori Dikongsi**: Pengurusan konteks merentas ejen

### Perkhidmatan yang Digunakan

| Perkhidmatan | Tujuan |
|---------|---------|
| Model Microsoft Foundry | Pemahaman bahasa |
| Azure AI Search | Katalog produk |
| Cosmos DB | Keadaan dan memori ejen |
| Container Apps | Pengehosan ejen |
| Application Insights | Pemantauan |

---

## 🔗 Navigasi

| Arah | Bab |
|-----------|---------|
| **Sebelumnya** | [Bab 4: Infrastruktur](../chapter-04-infrastructure/README.md) |
| **Seterusnya** | [Bab 6: Sebelum Pelaksanaan](../chapter-06-pre-deployment/README.md) |

---

## 📖 Sumber Berkaitan

- [Panduan Ejen AI](../chapter-02-ai-development/agents.md)
- [Amalan AI Produksi](../chapter-08-production/production-ai-practices.md)
- [Penyelesaian Masalah AI](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->