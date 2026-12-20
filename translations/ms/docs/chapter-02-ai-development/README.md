# Bab 2: Pembangunan Berteraskan AI

**📚 Kursus**: [AZD untuk Pemula](../../README.md) | **⏱Tempoh**: 4–5 jam termasuk bengkel | **⭐ Kerumitan**: Pertengahan

---

## Gambaran Keseluruhan

Bab ini memfokuskan penggunaan Azure Developer CLI dan perkhidmatan Microsoft Foundry untuk melaksanakan aplikasi berkuasa AI. Daripada aplikasi sembang AI ringkas kepada ejen pintar dengan alat.

> **Kemas kini GA Foundry (2026-11-09):** Pakej `microsoft.foundry` 1.0 kini [tersedia secara umum](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Gunakan `azd >= 1.37.0`; penilaian kekal sebagai pemasangan berasingan. Panduan [langkah demi langkah ejen yang dihoskan](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) merangkumi ujian Agent Inspector setempat dan penggunaan kod dari jauh. Ini ialah semakan dokumentasi, bukannya pengesahan penggunaan langsung; ciri pratonton pilihan mengekalkan statusnya sendiri.

> **Bukti sampel (2026-12-10):** Rekod pengesahan [azd 1.40.2](../../examples/VALIDATION.md)
> merangkumi inferens CLI sembang setempat tanpa kata laluan. Ini tidak mengesahkan
> panduan langkah demi langkah ejen yang dihoskan, penilaian atau RAG luaran yang lengkap/aplikasi ejen.

## Objektif Pembelajaran

Selepas melengkapkan bab ini, anda akan dapat:
- Menggunakan templat AZD sedia bina untuk melaksanakan aplikasi AI
- Memahami penyepaduan Microsoft Foundry dengan AZD
- Memasang pakej GA dan menguji ejen yang dihoskan secara setempat sebelum menggunakan kod sumbernya ke Foundry
- Semak `azure.yaml`, aset penilaian dan pembersihan projek baharu berbanding projek sedia ada
- Mengkonfigurasi dan menyesuaikan ejen AI dengan alat
- Melaksanakan aplikasi RAG (Penjanaan Diperkukuh Pengambilan Semula) aplikasi

---

## 📚 Pelajaran

| # | Pelajaran | Penerangan | Masa |
|---|--------|-------------|------|
| 1 | [Penyepaduan Microsoft Foundry](microsoft-foundry-integration.md) | Pakej GA, aliran kerja ejen dihoskan dari setempat ke awan dan penilaian | 60 minit |
| 2 | [Panduan Ejen AI](agents.md) | Laksanakan ejen pintar dengan alat | 45 minit |
| 3 | [Penggunaan Model AI](ai-model-deployment.md) | Laksanakan dan konfigurasikan model AI | 30 minit |
| 4 | [Makmal Bengkel AI](ai-workshop-lab.md) | Amali: Teroka templat dan rancang penukaran anda | 2–3 jam |

---

## 🚀 Mula Pantas

Pilih satu pilihan dalam direktori kosong yang baharu. Akhiran `.` memulakan direktori semasa; jika tidak, AZD boleh mencipta subdirektori tanpa mengubah direktori kerja shell anda.

Bagi **laluan penggunaan kod ejen dihoskan GA**, mulakan dengan [panduan langkah demi langkah](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Ia memerlukan AZD 1.37.0+, uv semasa, Python 3.13+, kebenaran Foundry dan kuota model. Templat aplikasi penuh di bawah ialah pilihan alternatif, bukannya prasyarat untuk panduan langkah demi langkah itu.

```bash
# Option 1: RAG Chat Application
azd init --template azure-search-openai-demo .
azd up

# Option 2: AI Agents
azd init --template get-started-with-ai-agents .
azd up

# Option 3: Quick Chat App
azd init --template openai-chat-app-quickstart .
azd up
```

---

## 🤖 Templat AI Pilihan

| Templat | Penerangan | Perkhidmatan |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | Sembang RAG dengan petikan | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | Ejen AI dengan alat | Perkhidmatan Ejen AI |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Sembang AI asas | OpenAI + Container Apps |

---

## 💰 Kesedaran Kos

Julat ini hanyalah anggaran ilustrasi, bukannya sebut harga atau had; trafik model, SKU pengiraan Search/wilayah dan ciri pilihan boleh menyebabkan kos melebihinya. Semak panduan harga semasa bagi sampel pilihan anda sebelum menyediakan sumber.

| Persekitaran | Anggaran Kos Bulanan |
|-------------|----------------------|
| Pembangunan | $80-150 |
| Pementasan | $150-300 |
| Pengeluaran | $300-3,500+ |

**Pembersihan:** Semak `azd down` sebelum mengesahkan: bagi projek Foundry yang baru dicipta, tindakan ini memadam kumpulan sumber dan semua kandungannya. Bagi projek Foundry yang digunakan semula, projek dan sumber ejen akan dikekalkan; ikuti [panduan pembersihan panduan langkah demi langkah](microsoft-foundry-integration.md#7-clean-up-deliberately) untuk mengalih keluar sumber yang tidak dikehendaki secara berasingan.

---

## 🔗 Navigasi

| Arah | Bab |
|-----------|---------|
| **Sebelumnya** | [Bab 1: Asas](../chapter-01-foundation/README.md) |
| **Seterusnya** | [Bab 3: Konfigurasi](../chapter-03-configuration/README.md) |
| **Langkau ke** | [Bab 8: Corak Pengeluaran](../chapter-08-production/README.md) |

---

## 📖 Sumber Berkaitan

- [Penyelesaian Masalah AI](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Amalan AI Pengeluaran](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->