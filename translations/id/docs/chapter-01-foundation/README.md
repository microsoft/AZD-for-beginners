# Bab 1: Fondasi & Mulai Cepat

**📚 Kursus**: [AZD Untuk Pemula](../../README.md) | **⏱Durasi**: 75–120 menit termasuk deployment pertama; latihan tambahan membutuhkan waktu lebih lama | **⭐ Tingkat Kesulitan**: Pemula

---

## Ikhtisar

Bab ini memperkenalkan Azure Developer CLI (azd) dasar-dasarnya. Anda akan mempelajari konsep inti, menginstal alat, dan men-deploy aplikasi pertama Anda ke Azure.

> **Cakupan peninjauan:** Perintah bab ini ditinjau berdasarkan `azd 1.37.2` pada bulan November.
> Proses validasi terpisah [sampel bulan Desember](../../examples/VALIDATION.md) menggunakan
> `azd 1.40.2` dan mencakup pemeriksaan langsung Azure yang dipilih, bukan setiap fragmen pelajaran.

## Tujuan Pembelajaran

Setelah menyelesaikan bab ini, Anda akan dapat:
- Memahami apa itu Azure Developer CLI dan perbedaannya dengan Azure CLI
- Menginstal dan mengonfigurasi AZD di platform Anda
- Men-deploy aplikasi pertama Anda ke Azure dengan `azd up`
- Membersihkan sumber daya dengan `azd down`

---

## 📚 Pelajaran

| # | Pelajaran | Deskripsi | Waktu |
|---|--------|-------------|------|
| 1 | [Dasar-Dasar AZD](azd-basics.md) | Konsep inti, terminologi, dan struktur proyek | 15 menit |
| 2 | [Instalasi & Penyiapan](installation.md) | Panduan instalasi khusus platform | 10 menit |
| 3 | [Proyek Pertama Anda](first-project.md) | Praktik langsung: Deploy aplikasi web ke Azure | 20 menit |
| 4 | [Gunakan Aplikasi Anda Sendiri](bring-your-own-app.md) | Tambahkan azd ke proyek yang sudah Anda miliki | 15 menit |
| 5 | [Kontainer Dev & Codespaces](dev-containers.md) | Lingkungan azd yang dapat direproduksi dengan kontainer dev | 15 menit |

---

## ✅ Mulai di Sini: Validasi Penyiapan Anda

Sebelum memulai, pastikan mesin lokal Anda siap untuk templat Bab 1:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Jika skrip melaporkan alat yang belum tersedia, perbaiki terlebih dahulu, lalu lanjutkan ke bab ini.

---

## 🚀 Mulai Cepat

Jalankan perintah Bash ini dari direktori root repositori dengan Docker berjalan. Gunakan
sampel Flask lokal yang dipelihara; templat todo yang lebih lama telah diarsipkan.

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

Respons health yang diharapkan: HTTP 200 dengan `"status": "healthy"`. Ikuti
[panduan sampel](../../../../examples/container-app/simple-flask-api) untuk pemeriksaan CRUD.
Pastikan sumber daya telah dihapus di Azure; jangan gunakan force atau purge sebagai pilihan bawaan.

---

## ✅ Kriteria Keberhasilan

Setelah menyelesaikan bab ini, Anda seharusnya dapat:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 Navigasi

| Arah | Bab |
|-----------|---------|
| **Berikutnya** | [Bab 2: Pengembangan yang Mengutamakan AI](../chapter-02-ai-development/README.md) |
| **Lewati ke** | [Bab 3: Konfigurasi](../chapter-03-configuration/README.md) |

---

## 📖 Sumber Daya Terkait

- [Ringkasan Perintah](../../resources/cheat-sheet.md)
- [FAQ](../../resources/faq.md)
- [Glosarium](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->