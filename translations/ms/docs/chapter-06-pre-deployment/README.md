# Bab 6: Perancangan & Pengesahan Sebelum Pelaksanaan

**📚 Kursus**: [AZD Untuk Pemula](../../README.md) | **⏱Tempoh**: 2–4 jam membaca; masa tambahan untuk makmal yang disesuaikan | **⭐ Kerumitan**: Pertengahan–Lanjutan

---

## Gambaran Keseluruhan

Bab ini merangkumi langkah perancangan dan pengesahan penting sebelum melaksanakan aplikasi anda. Ketahui cara mengelakkan kesilapan yang merugikan melalui perancangan kapasiti, pemilihan SKU dan pemeriksaan prapelaksanaan yang betul.

> **Skop semakan:** Panduan arahan bab telah disemak berdasarkan `azd 1.37.2`
> pada bulan November. Pengesahan sampel berasingan pada bulan [pengesahan sampel Disember](../../examples/VALIDATION.md)
> menggunakan `azd 1.40.2` dan menunjukkan bahawa pratonton dan kuota bukanlah tempahan kapasiti
> Petikan pelajaran yang lebih panjang bukanlah projek pelaksanaan yang lengkap.

## Objektif Pembelajaran

Selepas melengkapkan bab ini, anda akan dapat:
- Jalankan pemeriksaan prapelaksanaan sebelum pelaksanaan
- Rancang kapasiti dan anggarkan keperluan sumber
- Pilih SKU yang sesuai untuk pengoptimuman kos
- Konfigurasikan Application Insights untuk pemantauan
- Fahami corak penyelarasan berbilang ejen dan keperluan pelaksanaannya

---

## 📚 Pelajaran

| # | Pelajaran | Penerangan | Masa |
|---|--------|-------------|------|
| 1 | [Pemeriksaan Prapelaksanaan](preflight-checks.md) | Sahkan konfigurasi sebelum pelaksanaan | 15 minit |
| 2 | [Perancangan Kapasiti](capacity-planning.md) | Anggarkan keperluan sumber | 20 minit |
| 3 | [Pemilihan SKU](sku-selection.md) | Pilih peringkat harga yang sesuai | 15 minit |
| 4 | [Application Insights](application-insights.md) | Konfigurasikan pemantauan | 20 minit |
| 5 | [Corak Penyelarasan](coordination-patterns.md) | Reka bentuk orkestrasi berbilang ejen lanjutan | 60–75 minit |

---

## 🚀 Mula Pantas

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

## ☑️ Senarai Semak Sebelum Pelaksanaan

### Sebelum `azd provision`

- [ ] Kuota disahkan untuk rantau
- [ ] SKU dipilih dengan sewajarnya
- [ ] Anggaran kos telah disemak
- [ ] Konvensyen penamaan adalah konsisten
- [ ] Keselamatan/RBAC dikonfigurasikan

### Sebelum `azd deploy`

- [ ] Pemboleh ubah persekitaran ditetapkan
- [ ] Rahsia disimpan dalam Key Vault
- [ ] Rentetan sambungan disahkan
- [ ] Pemeriksaan kesihatan dikonfigurasikan

---

## 💰 Panduan Pemilihan SKU

| Beban kerja | Pembangunan | Pengeluaran |
|----------|-------------|------------|
| Container Apps | Consumption | Consumption atau profil beban kerja khusus, berdasarkan beban yang diukur |
| App Service | B1/B2 | P1v3+ |
| Model Azure OpenAI | Jenis pelaksanaan bayar mengikut penggunaan yang disokong | Bayar mengikut penggunaan atau daya pemprosesan yang diperuntukkan; model/bergantung pada rantau |
| AI Search | Percuma/Basic dalam had yang ditetapkan | Peringkat Basic atau Standard yang disesuaikan untuk indeks, replika dan beban pertanyaan |

---

## 🔗 Navigasi

| Arah | Bab |
|-----------|---------|
| **Sebelumnya** | [Bab 5: Berbilang Ejen](../chapter-05-multi-agent/README.md) |
| **Seterusnya** | [Bab 7: Penyelesaian Masalah](../chapter-07-troubleshooting/README.md) |

---

## 📖 Sumber Berkaitan

- [Panduan Konfigurasi](../chapter-03-configuration/configuration.md)
- [Panduan Pelaksanaan](../chapter-04-infrastructure/deployment-guide.md)
- [Isu Lazim](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->