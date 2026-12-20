# Bab 5: Solusi AI Multi-Agen

**📚 Kursus**: [AZD untuk Pemula](../../README.md) | **⏱️ Durasi**: 2–3 jam | **⭐ Kompleksitas**: Lanjutan

---

## Ikhtisar

Bab ini membahas pola arsitektur multi-agen tingkat lanjut, orkestrasi agen, dan pekerjaan desain yang diperlukan untuk penerapan produksi.

> **Cakupan tinjauan:** Panduan perintah bab telah ditinjau berdasarkan `azd 1.37.2`
> pada bulan November. Sampel validasi bulan Desember [validasi sampel bulan Desember](../../examples/VALIDATION.md)
> menggunakan `azd 1.40.2`; pemanggilan model retail tidak membuktikan bahwa aplikasi multi-agen berfungsi.

## Tujuan Pembelajaran

Setelah menyelesaikan bab ini, Anda akan dapat:
- Memahami pola arsitektur multi-agen
- Menerapkan sistem agen AI yang terkoordinasi
- Mengimplementasikan komunikasi ant agen
- Mengidentifikasi persyaratan implementasi dan operasional sebelum produksi

---

## 📚 Pelajaran

| # | Pelajaran | Deskripsi | Waktu |
|---|--------|-------------|------|
| 1 | [Dasar-Dasar Multi-Agen](multi-agent-basics.md) | Praktik langsung: terapkan aplikasi multi-agen yang berfungsi dengan `azd up` | 45 menit |
| 2 | [Pola Koordinasi](../chapter-06-pre-deployment/coordination-patterns.md) | Strategi orkestrasi agen (dilanjutkan di Bab 6) | 30 menit |
| 3 | [Penerapan Templat ARM](../../examples/retail-multiagent-arm-template/README.md) | Kerangka infrastruktur dan pemeriksaan model sintetis; bukan aplikasi agen | Bergantung pada paket |

> **Mulai dengan Pelajaran 1.** Ini satu-satunya pelajaran di bab ini yang sepenuhnya berupa praktik langsung dan dapat diterapkan. Pelajaran 2 ada di Bab 6 (ini juga dibahas dalam perencanaan prapenerapan), dan [Solusi Multi-Agen Retail](../../examples/retail-scenario.md) adalah cetak biru arsitektur—referensi desain, bukan templat sekali perintah.

---

## 🚀 Mulai Cepat

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Pendekatan mana?** Gunakan `azd init --template` untuk memulai dari sampel yang berfungsi. Gunakan `azd ai agent init` secara interaktif, atau `azd ai agent init --template <path-to-azure.yaml>` untuk menggunakan proyek agen terkini. Lihat [referensi AZD AI CLI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) untuk persyaratan versi dan migrasi evaluasi.

Jalankan alternatif-alternatif ini di folder kosong yang terpisah. Alur kerja Foundry GA memerlukan `azd >= 1.37.0`; alur interaktifnya tidak menghasilkan pipeline Service Bus kustom dalam pelajaran koordinasi. Untuk pengujian lokal, penerapan kode, dan pembersihan proyek baru versus proyek yang digunakan kembali, ikuti [panduan langkah demi langkah agen yang dihosting](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Arsitektur Multi-Agen

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Solusi Unggulan: Multi-Agen Retail

Solusi [Solusi Multi-Agen Retail](../../examples/retail-scenario.md) mengusulkan
arsitektur berikut; agen-agen ini tidak diimplementasikan oleh kontainer placeholder-nya:
kontainer:

- **Agen Pelanggan**: Menangani interaksi dan preferensi pengguna
- **Agen Inventaris**: Mengelola stok dan pemrosesan pesanan
- **Orkestrator**: Mengkoordinasikan komunikasi antaragen
- **Memori Bersama**: Mengelola konteks lintas agen

### Layanan yang Digunakan

| Layanan | Tujuan |
|---------|---------|
| Model Microsoft Foundry | Pemahaman bahasa |
| Azure AI Search | Katalog produk |
| Cosmos DB | Status dan memori agen |
| Container Apps | Hosting agen |
| Application Insights | Pemantauan |

---

## 🔗 Navigasi

| Arah | Bab |
|-----------|---------|
| **Sebelumnya** | [Bab 4: Infrastruktur](../chapter-04-infrastructure/README.md) |
| **Berikutnya** | [Bab 6: Prapenerapan](../chapter-06-pre-deployment/README.md) |

---

## 📖 Sumber Terkait

- [Panduan Agen AI](../chapter-02-ai-development/agents.md)
- [Praktik AI Produksi](../chapter-08-production/production-ai-practices.md)
- [Pemecahan Masalah AI](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->