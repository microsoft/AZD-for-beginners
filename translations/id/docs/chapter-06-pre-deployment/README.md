# Bab 6: Perencanaan & Validasi Pra-Penerapan

**📚 Kursus**: [AZD untuk Pemula](../../README.md) | **⏱️ Durasi**: 2–4 jam membaca; waktu tambahan untuk lab yang disesuaikan | **⭐ Kompleksitas**: Menengah–Lanjutan

---

## Ikhtisar

Bab ini membahas langkah-langkah perencanaan dan validasi penting sebelum menerapkan aplikasi Anda. Pelajari cara menghindari kesalahan yang merugikan dengan perencanaan kapasitas, pemilihan SKU, dan pemeriksaan awal yang tepat.

> **Tinjauan cakupan:** Panduan perintah bab ini telah ditinjau berdasarkan `azd 1.37.2`
> pada bulan November. Validasi sampel [bulan Desember yang terpisah](../../examples/VALIDATION.md)
> menggunakan `azd 1.40.2` dan menunjukkan bahwa pratinjau dan kuota bukanlah
> reservasi kapasitas. Fragmen pelajaran yang lebih panjang bukanlah proyek penerapan lengkap.

## Tujuan Pembelajaran

Setelah menyelesaikan bab ini, Anda akan dapat:
- Menjalankan pemeriksaan awal sebelum penerapan
- Merencanakan kapasitas dan memperkirakan kebutuhan sumber daya
- Memilih SKU yang sesuai untuk mengoptimalkan biaya
- Mengonfigurasi Application Insights untuk pemantauan
- Memahami pola koordinasi multi-agen dan persyaratan penerapannya

---

## 📚 Pelajaran

| # | Pelajaran | Deskripsi | Waktu |
|---|--------|-------------|------|
| 1 | [Pemeriksaan Awal](preflight-checks.md) | Memvalidasi konfigurasi sebelum penerapan | 15 menit |
| 2 | [Perencanaan Kapasitas](capacity-planning.md) | Memperkirakan kebutuhan sumber daya | 20 menit |
| 3 | [Pemilihan SKU](sku-selection.md) | Memilih tingkat harga yang sesuai | 15 menit |
| 4 | [Application Insights](application-insights.md) | Mengonfigurasi pemantauan | 20 menit |
| 5 | [Pola Koordinasi](coordination-patterns.md) | Desain orkestrasi multi-agen tingkat lanjut | 60–75 menit |

---

## 🚀 Mulai Cepat

```bash
# Check subscription quotas
az vm list-usage --location eastus --output table

# Preview infrastructure changes (inspect template hooks before running)
azd provision --preview

# Validate Bicep syntax
az bicep build --file infra/main.bicep

# Check environment configuration
azd env get-values
```

---

## ☑️ Daftar Periksa Pra-Penerapan

### Sebelum `azd provision`

- [ ] Kuota telah diverifikasi untuk wilayah tersebut
- [ ] SKU telah dipilih dengan tepat
- [ ] Estimasi biaya telah ditinjau
- [ ] Konvensi penamaan konsisten
- [ ] Keamanan/RBAC dikonfigurasi

### Sebelum `azd deploy`

- [ ] Variabel lingkungan telah diatur
- [ ] Rahasia disimpan di Key Vault
- [ ] String koneksi telah diverifikasi
- [ ] Pemeriksaan kesehatan telah dikonfigurasi

---

## 💰 Panduan Pemilihan SKU

| Beban kerja | Pengembangan | Produksi |
|----------|-------------|------------|
| Container Apps | Konsumsi | Konsumsi atau profil beban kerja khusus, berdasarkan beban yang terukur |
| App Service | B1/B2 | P1v3+ |
| Model Azure OpenAI | Jenis penerapan bayar sesuai pemakaian yang didukung | Bayar sesuai pemakaian atau throughput yang disediakan; model/bergantung pada wilayah |
| AI Search | Gratis/Basic dalam batas yang ditentukan | Tingkat Basic atau Standard dengan ukuran yang disesuaikan untuk indeks, replika, dan beban kueri |

---

## 🔗 Navigasi

| Arah | Bab |
|-----------|---------|
| **Sebelumnya** | [Bab 5: Multi-Agen](../chapter-05-multi-agent/README.md) |
| **Berikutnya** | [Bab 7: Pemecahan Masalah](../chapter-07-troubleshooting/README.md) |

---

## 📖 Sumber Terkait

- [Panduan Konfigurasi](../chapter-03-configuration/configuration.md)
- [Panduan Penerapan](../chapter-04-infrastructure/deployment-guide.md)
- [Masalah Umum](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->