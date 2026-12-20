# Bab 4: Infrastruktur sebagai Kode & Penerapan

**📚 Kursus**: [AZD untuk Pemula](../../README.md) | **⏱️ Durasi**: 2–3 jam membaca; sediakan waktu tambahan untuk latihan penerapan | **⭐ Tingkat kesulitan**: Menengah

---

## Ikhtisar

Bab ini membahas Infrastruktur sebagai Kode (IaC) dengan pola templat Bicep, penyediaan sumber daya, dan strategi penerapan menggunakan Azure Developer CLI.

> **Cakupan tinjauan:** Perintah dalam bab ini ditinjau berdasarkan `azd 1.37.2` pada bulan November.
> Validasi sampel terpisah pada bulan [Desember](../../examples/VALIDATION.md) menggunakan
> `azd 1.40.2` dan mencakup pemeriksaan langsung Azure yang dipilih, bukan setiap fragmen pelajaran.

## Tujuan Pembelajaran

Setelah menyelesaikan bab ini, Anda akan dapat:
- Memahami struktur dan sintaks templat Bicep
- Menyediakan sumber daya Azure dengan `azd provision`
- Menerapkan aplikasi dengan `azd deploy`
- Menerapkan strategi penerapan blue-green dan bergulir

---

## 📚 Pelajaran

| # | Pelajaran | Deskripsi | Waktu |
|---|--------|-------------|------|
| 1 | [Menyediakan Sumber Daya](provisioning.md) | Mengelola sumber daya Azure dengan AZD | 45 menit |
| 2 | [Panduan Penerapan](deployment-guide.md) | Strategi penerapan aplikasi | 45 menit |
| 3 | [Menulis Templat Anda Sendiri](custom-templates.md) | Membuat dan menerbitkan templat azd yang dapat digunakan kembali | 30 menit |

---

## 🚀 Mulai Cepat

Dari direktori root repositori, gunakan sampel Flask yang dipelihara dengan Docker berjalan.
Lakukan pratinjau terlebih dahulu, lalu sediakan dan terapkan hanya di lingkungan pembelajaran pilihan Anda.

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new infrastructure-practice

# Preview what will be created
azd provision --preview

# Provision infrastructure only
azd provision

# Deploy code only
azd deploy

# Verify the application, not just provisioning
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Sebagai alternatif, `azd up` menggabungkan penyediaan dan penerapan; jangan jalankan sebagai
langkah tambahan yang wajib. Setelah verifikasi, tinjau `azd down` dan pastikan
penghapusan sumber daya lingkungan yang dipilih.

---

## 📁 Struktur Proyek AZD

```
my-project/
├── azure.yaml            # ← Project definition
├── infra/                # ← Infrastructure as Code
│   ├── main.bicep        # Entry point
│   ├── main.parameters.json
│   └── modules/          # Reusable components
│       ├── web.bicep
│       └── database.bicep
└── src/                  # Application code
    └── api/
```

---

## 🔧 Perintah Penting

| Perintah | Deskripsi |
|---------|-------------|
| `azd init` | Inisialisasi proyek |
| `azd provision` | Buat sumber daya Azure |
| `azd deploy` | Terapkan kode aplikasi |
| `azd up` | sediakan + terapkan |
| `azd down` | Tinjau dan hapus sumber daya terkelola milik lingkungan yang dipilih |

---

## 🔗 Navigasi

| Arah | Bab |
|-----------|---------|
| **Sebelumnya** | [Bab 3: Konfigurasi](../chapter-03-configuration/README.md) |
| **Berikutnya** | [Bab 5: Solusi Multi-Agen](../chapter-05-multi-agent/README.md) |

---

## 📖 Sumber Daya Terkait

- [Pemeriksaan Sebelum Penerapan](../chapter-06-pre-deployment/README.md)
- [Contoh Container App](../../examples/container-app/README.md)
- [Contoh Aplikasi Basis Data](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->