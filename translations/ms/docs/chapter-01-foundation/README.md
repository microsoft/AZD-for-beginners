# Bab 1: Asas & Mula Pantas

**📚 Kursus**: [AZD untuk Pemula](../../README.md) | **⏱️ Tempoh**: 75–120 minit termasuk penggunaan pertama; latihan tambahan mengambil masa lebih lama | **⭐ Tahap kesukaran**: Pemula

---

## Gambaran keseluruhan

Bab ini memperkenalkan Azure Developer CLI (azd) dan asas-asasnya. Anda akan mempelajari konsep teras, memasang alatan dan menggunakan aplikasi pertama anda ke Azure.

> **Skop semakan:** Perintah bab ini telah disemak berdasarkan `azd 1.37.2` pada bulan November.
> Proses berasingan [pengesahan sampel Disember](../../examples/VALIDATION.md) menggunakan
> `azd 1.40.2` dan merangkumi semakan Azure langsung terpilih, bukan setiap fragmen pelajaran.

## Objektif Pembelajaran

Dengan melengkapkan bab ini, anda akan dapat:
- Memahami Azure Developer CLI dan perbezaannya daripada Azure CLI
- Memasang dan mengkonfigurasi AZD pada platform anda
- Menggunakan aplikasi pertama anda ke Azure dengan `azd up`
- Membersihkan sumber menggunakan `azd down`

---

## 📚 Pelajaran

| # | Pelajaran | Penerangan | Masa |
|---|--------|-------------|------|
| 1 | [Asas AZD](azd-basics.md) | Konsep teras, istilah dan struktur projek | 15 minit |
| 2 | [Pemasangan & Persediaan](installation.md) | Panduan pemasangan khusus platform | 10 minit |
| 3 | [Projek Pertama Anda](first-project.md) | Amali: Gunakan aplikasi web ke Azure | 20 minit |
| 4 | [Bawa Aplikasi Anda Sendiri](bring-your-own-app.md) | Tambahkan azd pada projek sedia ada anda | 15 minit |
| 5 | [Bekas Pembangunan & Codespaces](dev-containers.md) | Persekitaran azd yang boleh dihasilkan semula dengan bekas pembangunan | 15 minit |

---

## ✅ Mulakan Di Sini: Sahkan Persediaan Anda

Sebelum bermula, pastikan mesin tempatan anda sedia untuk templat Bab 1:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Jika skrip melaporkan alatan yang tiada, pasang alatan tersebut dahulu sebelum meneruskan bab ini.

---

## 🚀 Mula Pantas

Jalankan perintah Bash ini dari akar repositori semasa Docker sedang berjalan. Gunakan
sampel Flask tempatan yang diselenggara; templat todo yang lebih lama telah diarkibkan.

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

Respons kesihatan yang dijangka: HTTP 200 dengan `"status": "healthy"`. Ikuti
[panduan sampel](../../../../examples/container-app/simple-flask-api) untuk semakan CRUD.
Sahkan pengalihan keluar sumber di Azure; jangan gunakan force atau purge sebagai pilihan lalai.

---

## ✅ Kriteria Kejayaan

Selepas melengkapkan bab ini, anda sepatutnya dapat:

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
| **Seterusnya** | [Bab 2: Pembangunan Berteraskan AI](../chapter-02-ai-development/README.md) |
| **Langkau ke** | [Bab 3: Konfigurasi](../chapter-03-configuration/README.md) |

---

## 📖 Sumber Berkaitan

- [Ringkasan Perintah](../../resources/cheat-sheet.md)
- [Soalan Lazim](../../resources/faq.md)
- [Glosari](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->