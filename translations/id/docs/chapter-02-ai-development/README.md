# Bab 2: Pengembangan Berprioritas AI

**📚 Kursus**: [AZD untuk Pemula](../../README.md) | **⏱Durasi**: 4–5 jam termasuk lokakarya | **⭐ Tingkat kesulitan**: Menengah

---

## Ringkasan

Bab ini berfokus pada penerapan aplikasi bertenaga AI menggunakan Azure Developer CLI dan layanan Microsoft Foundry. Mulai dari aplikasi obrolan AI sederhana hingga agen cerdas dengan alat.

> **Pembaruan GA Foundry (2026-11-09):** Paket `microsoft.foundry` bundel 1.0 kini [tersedia secara umum](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Gunakan `azd >= 1.37.0`; evaluasi tetap memerlukan instalasi terpisah. Panduan [langkah demi langkah agen yang di-host](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) mencakup pengujian Agent Inspector secara lokal dan penerapan kode jarak jauh. Ini adalah tinjauan dokumentasi, bukan validasi penerapan langsung; fitur pratinjau opsional tetap memiliki statusnya sendiri.

> **Bukti sampel (2026-12-10):** Catatan validasi [azd 1.40.2](../../examples/VALIDATION.md)
> mencakup inferensi CLI obrolan lokal tanpa kata sandi. Catatan itu tidak memvalidasi
> panduan agen yang di-host, evaluasi, atau aplikasi RAG eksternal lengkap/berbasis agen.

## Tujuan Pembelajaran

Setelah menyelesaikan bab ini, Anda akan dapat:
- Menerapkan aplikasi AI menggunakan templat AZD siap pakai
- Memahami integrasi Microsoft Foundry dengan AZD
- Menginstal bundel GA dan menguji agen yang di-host secara lokal sebelum menerapkan kode sumbernya ke Foundry
- Meninjau `azure.yaml`, aset evaluasi, serta pembersihan proyek baru versus proyek yang digunakan kembali
- Mengonfigurasi dan menyesuaikan agen AI dengan alat
- Menerapkan aplikasi RAG (Generasi yang Ditambah dengan Pengambilan) berbasis RAG

---

## 📚 Pelajaran

| # | Pelajaran | Deskripsi | Waktu |
|---|--------|-------------|------|
| 1 | [Integrasi Microsoft Foundry](microsoft-foundry-integration.md) | Alur kerja bundel GA dan agen yang di-host dari lokal ke cloud, serta evaluasi | 60 menit |
| 2 | [Panduan Agen AI](agents.md) | Menerapkan agen cerdas dengan alat | 45 menit |
| 3 | [Penerapan Model AI](ai-model-deployment.md) | Menerapkan dan mengonfigurasi model AI | 30 menit |
| 4 | [Lab Lokakarya AI](ai-workshop-lab.md) | Praktik langsung: Jelajahi templat dan rencanakan konversinya | 2–3 jam |

---

## 🚀 Mulai Cepat

Pilih satu opsi di direktori kosong yang baru. Bagian akhir `.` menginisialisasi direktori saat ini; jika tidak, AZD dapat membuat subdirektori tanpa mengubah direktori kerja shell Anda.

Untuk jalur **penerapan kode agen GA yang di-host**, mulailah dengan [panduan langkah demi langkah](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Jalur ini memerlukan AZD 1.37.0+, uv versi terkini, Python 3.13+, izin Foundry, dan kuota model. Templat aplikasi lengkap di bawah ini adalah alternatif, bukan prasyarat untuk panduan tersebut.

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

## 🤖 Templat AI Unggulan

| Templat | Deskripsi | Layanan |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | Obrolan RAG dengan kutipan | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | Agen AI dengan alat | Layanan Agen AI |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Obrolan AI dasar | OpenAI + Container Apps |

---

## 💰 Perkiraan Biaya

Ini adalah kisaran ilustratif, bukan penawaran harga atau batas biaya; lalu lintas model, SKU komputasi Search,/wilayah, dan fitur opsional dapat membuat biaya melampaui kisaran tersebut. Tinjau panduan harga terbaru untuk sampel yang dipilih sebelum menyediakan sumber daya.

| Lingkungan | Perkiraan Biaya Bulanan |
|-------------|----------------------|
| Pengembangan | $80-150 |
| Staging | $150-300 |
| Produksi | $300-3,500+ |

**Pembersihan:** Tinjau `azd down` sebelum mengonfirmasi: untuk proyek Foundry yang baru dibuat, tindakan ini menghapus grup sumber daya beserta semua isinya. Untuk proyek Foundry yang digunakan kembali, proyek dan sumber daya agennya tetap ada; ikuti [panduan pembersihan dalam panduan langkah demi langkah](microsoft-foundry-integration.md#7-clean-up-deliberately) untuk menghapus sumber daya yang tidak diinginkan secara terpisah.

---

## 🔗 Navigasi

| Arah | Bab |
|-----------|---------|
| **Sebelumnya** | [Bab 1: Dasar-Dasar](../chapter-01-foundation/README.md) |
| **Berikutnya** | [Bab 3: Konfigurasi](../chapter-03-configuration/README.md) |
| **Lewati ke** | [Bab 8: Pola Produksi](../chapter-08-production/README.md) |

---

## 📖 Sumber Daya Terkait

- [Pemecahan Masalah AI](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Praktik AI Produksi](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->