# Bab 7: Pemecahan Masalah & Debugging

**📚 Kursus**: [AZD untuk Pemula](../../README.md) | **⏱️ Durasi**: 1–1,5 jam | **⭐ Tingkat kesulitan**: Menengah

---

## Ringkasan

Bab ini membantu Anda mendiagnosis dan mengatasi masalah umum saat menggunakan Azure Developer CLI. Mulai dari kegagalan deployment hingga masalah khusus AI.

> **Cakupan tinjauan:** Panduan perintah bab ini ditinjau berdasarkan `azd 1.37.2`
> pada bulan November. Validasi sampel bulan [Desember yang terpisah](../../examples/VALIDATION.md)
> menggunakan `azd 1.40.2` dan mencatat kegagalan serta batas layanan yang sebenarnya.
> Ganti nama dan ID sumber daya contoh; jangan pernah memublikasikan diagnostik privat mentah.

## Tujuan Pembelajaran

Setelah menyelesaikan bab ini, Anda akan dapat:
- Mendiagnosis kegagalan deployment AZD yang umum
- Men-debug masalah autentikasi dan izin
- Mengatasi masalah konektivitas layanan AI
- Menggunakan Azure Portal dan CLI untuk pemecahan masalah

---

## 📚 Pelajaran

| # | Pelajaran | Deskripsi | Waktu |
|---|--------|-------------|------|
| 1 | [Masalah Umum](common-issues.md) | Masalah yang sering ditemui | 30 menit |
| 2 | [Panduan Debugging](debugging.md) | Strategi debugging langkah demi langkah | 45 menit |
| 3 | [Pemecahan Masalah AI](ai-troubleshooting.md) | Masalah khusus AI | 30 menit |

---

## 🚨 Perbaikan Cepat

### Masalah Autentikasi
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Kegagalan Penyediaan
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Konflik Sumber Daya
Periksa sumber daya yang ada dan kesalahan deployment terlebih dahulu. Jangan hapus lingkungan bersama atau produksi untuk mengatasi konflik penamaan. Untuk **lingkungan baru yang dapat dibuang**, gunakan nama yang unik:

```bash
azd env new different-name
azd up
```

### Kuota Terlampaui
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

Mengubah `AZURE_LOCATION` tidak memindahkan sumber daya yang sudah ada dan dapat menyebabkan konflik lokasi saat deployment ulang.

---

## 📋 Referensi Kode Kesalahan

| Kesalahan | Penyebab | Solusi |
|-------|-------|----------|
| `AuthenticationError` | Belum masuk | `azd auth login` |
| `ResourceNotFound` | Sumber daya tidak ditemukan | Periksa nama sumber daya |
| `QuotaExceeded` | Batas langganan | Ajukan permintaan peningkatan kuota |
| `InvalidTemplate` | Kesalahan sintaks Bicep | `az bicep build` |
| `Conflict` | Sumber daya sudah ada | Gunakan nama baru atau hapus sumber daya |
| `Forbidden` | Izin tidak memadai | Periksa peran RBAC |

---

## 🔄 Reset dan Pemulihan

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

Reset total akan menghapus data dan mungkin mengubah endpoint. Buat cadangan terlebih dahulu dan tinjau perintah penghapusan interaktif. `--force --purge` hanya sesuai untuk lingkungan yang dapat dibuang jika penghapusan permanen memang dimaksudkan.

---

## 🔗 Navigasi

| Arah | Bab |
|-----------|---------|
| **Sebelumnya** | [Bab 6: Pra-Deployment](../chapter-06-pre-deployment/README.md) |
| **Berikutnya** | [Bab 8: Produksi](../chapter-08-production/README.md) |

---

## 📖 Sumber Daya Terkait

- [Pemeriksaan Pra-Deployment](../chapter-06-pre-deployment/preflight-checks.md)
- [Panduan Konfigurasi](../chapter-03-configuration/configuration.md)
- [Isu AZD di GitHub](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->