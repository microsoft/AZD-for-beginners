# Bab 8: Pola Produksi & Enterprise

**📚 Kursus**: [AZD For Beginners](../../README.md) | **⏱Durasi**: 2–3 jam | **⭐ Kompleksitas**: Lanjutan

---

## Ikhtisar

Bab ini membahas pola deployment siap enterprise, penguatan keamanan, pemantauan, dan optimasi biaya untuk beban kerja AI produksi.

Ini adalah referensi arsitektur, bukan templat produksi lengkap yang siap di-deploy. Contoh-contoh ini tidak mencakup detail integrasi yang harus disediakan dan diuji dalam aplikasi Anda sendiri; membaca daftar periksa ini tidak menjamin kesiapan produksi.

> **Pembaruan GA Foundry (2026-11-09):** Gunakan `azd >= 1.37.0` dan versi yang telah tersedia secara umum `microsoft.foundry` bundel 1.0 untuk alur kerja Foundry; evaluasi dipasang secara terpisah. Lihat [cakupan rilis dan migrasi](production-ai-practices.md#recent-release-changes-and-fixes) serta [contoh pipeline terautentikasi](production-ai-practices.md#cicd-pipeline-configuration). Ini adalah tinjauan dokumentasi, bukan validasi deployment langsung atau pernyataan bahwa semua fitur pratinjau opsional berstatus GA.

> **Bukti sampel (2026-12-10):** Lihat [catatan validasi azd 1.40.2](../../examples/VALIDATION.md)
> untuk pemeriksaan aplikasi langsung tertentu dan kesenjangan yang masih ada. Pemeriksaan tersebut tidak
> membuktikan kesiapan produksi, ketahanan, atau deployment pola-pola di sini.

## Tujuan Pembelajaran

Setelah menyelesaikan bab ini, Anda akan dapat:
- Men-deploy aplikasi tangguh multiwilayah
- Menerapkan pola keamanan enterprise
- Mengonfigurasi pemantauan menyeluruh
- Mengoptimalkan biaya dalam skala besar
- Menyiapkan pipeline CI/CD dengan AZD

---

## 📚 Pelajaran

| # | Pelajaran | Deskripsi | Waktu |
|---|--------|-------------|------|
| 1 | [Praktik AI Produksi](production-ai-practices.md) | Pola deployment enterprise | 90 menit |

---

## 🚀 Daftar Periksa Produksi

- [ ] Deployment multiwilayah untuk ketahanan
- [ ] Identitas terkelola untuk autentikasi (tanpa kunci)
- [ ] Application Insights untuk pemantauan
- [ ] Anggaran dan pemberitahuan biaya telah dikonfigurasi
- [ ] Pemindaian keamanan diaktifkan
- [ ] CI/Integrasi pipeline CD
- [ ] Rencana pemulihan bencana

---

## 🏗️ Pola Arsitektur

### Pola 1: AI layanan mikro

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### Pola 2: AI berbasis peristiwa

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Praktik Terbaik Keamanan

```bicep
// Illustrative properties from different resources, NOT a standalone Bicep file.
// Attach identity to the application host:
identity: {
  type: 'SystemAssigned'
}

// AI account properties (also require private endpoints, DNS and app connectivity):
properties: {
  publicNetworkAccess: 'Disabled'
  networkAcls: {
    defaultAction: 'Deny'
  }
}
```

---

## 💰 Optimasi Biaya

| Strategi | Kendala Utama |
|----------|---------|
| Skalakan hingga nol (Container Apps) | Memerlukan pemicu yang sesuai; layanan lain tetap menimbulkan biaya |
| Gunakan tingkat konsumsi untuk pengembangan | Bandingkan harga layanan yang dipilih dan beban kerja |
| Penskalaan terjadwal | Skalakan melalui infrastruktur yang didukung/otomatisasi |
| Reservasi/kapasitas yang disediakan | Hanya jika didukung; komitmen dapat meningkatkan biaya saat tidak digunakan |

Gunakan [pola lengkap sumber daya anggaran](production-ai-practices.md#2-cost-monitoring-and-budgets) dengan tanggal mulai, cakupan penagihan, penerima, dan izin yang valid. Anggaran mengirimkan pemberitahuan; anggaran tidak membatasi pengeluaran. Penghematan bergantung pada pemanfaatan terukur dan persentasenya tidak dijamin.

---

## 📊 Penyiapan Pemantauan

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Navigasi

| Arah | Bab |
|-----------|---------|
| **Sebelumnya** | [Bab 7: Pemecahan Masalah](../chapter-07-troubleshooting/README.md) |
| **Kursus Selesai** | [Beranda Kursus](../../README.md) |

---

## 📖 Sumber Daya Terkait

- [Panduan Agen AI](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Solusi Multi-Agen](../chapter-05-multi-agent/README.md)
- [Contoh Layanan Mikro](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->