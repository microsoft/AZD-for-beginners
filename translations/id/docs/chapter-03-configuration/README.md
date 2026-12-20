# Bab 3: Konfigurasi & Autentikasi

**📚 Kursus**: [AZD For Beginners](../../README.md) | **⏱️ Durasi**: 90–150 menit termasuk praktik integrasi | **⭐ Tingkat kesulitan**: Menengah

---

## Ikhtisar

Bab ini membahas konfigurasi lingkungan, pola autentikasi, dan praktik terbaik keamanan untuk deployment Azure Developer CLI.

> **Cakupan tinjauan:** Perintah dalam bab ini telah ditinjau berdasarkan `azd 1.37.2` pada bulan November.
> Secara terpisah, [validasi sampel bulan Desember](../../examples/VALIDATION.md) menggunakan
> `azd 1.40.2` dan mencakup pemeriksaan Azure langsung tertentu, bukan setiap fragmen pelajaran.

## Tujuan Pembelajaran

Setelah menyelesaikan bab ini, Anda akan dapat:
- Menguasai hierarki konfigurasi AZD
- Mengelola beberapa lingkungan (dev, staging, prod)
- Menerapkan autentikasi aman dengan identitas terkelola
- Mengonfigurasi pengaturan khusus lingkungan

---

## 📚 Pelajaran

| # | Pelajaran | Deskripsi | Waktu |
|---|--------|-------------|------|
| 1 | [Panduan Konfigurasi](configuration.md) | Penyiapan dan pengelolaan lingkungan | 30 menit |
| 2 | [Autentikasi & Keamanan](authsecurity.md) | Pola identitas terkelola dan RBAC | 30 menit |

---

## 🚀 Mulai Cepat

Jalankan dari direktori akar sebuah **aplikasi azd yang sudah diinisialisasi**, bukan dari repositori kursus. Gunakan nama lingkungan yang belum digunakan jika nama-nama ini sudah ada.

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` bersifat ilustratif: ini hanya memengaruhi infrastruktur jika templat Anda secara eksplisit menggunakannya. Nilai `azd env set` disimpan secara lokal dalam teks biasa; nilai tersebut bukan penyimpanan rahasia yang aman.

---

## 🔧 Hierarki Konfigurasi

Pisahkan tiga area konfigurasi yang berbeda: preferensi global (`azd config`), struktur proyek (`azure.yaml`), dan nilai per lingkungan (`azd env`). Tanda opsi hanya mengesampingkan pengaturan yang memang didukungnya; tidak ada penerapan menyeluruh terhadap variabel lingkungan arbitrer pada `azure.yaml` atau Bicep.

---

## 🔐 Praktik Terbaik Keamanan

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## 🔗 Navigasi

| Arah | Bab |
|-----------|---------|
| **Sebelumnya** | [Bab 2: Pengembangan AI](../chapter-02-ai-development/README.md) |
| **Berikutnya** | [Bab 4: Infrastruktur](../chapter-04-infrastructure/README.md) |

---

## 📖 Sumber Terkait

- [Pemeriksaan Sebelum Deployment](../chapter-06-pre-deployment/README.md)
- [Pemecahan Masalah](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->