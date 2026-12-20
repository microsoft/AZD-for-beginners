# Dev Containers & GitHub Codespaces untuk azd

**Navigasi Bab:**
- **📚 Laman Utama Kursus**: [AZD Untuk Pemula](../../README.md)
- **📖 Bab Semasa**: Bab 1 - Asas & Mula Pantas
- **⬅️ Sebelumnya**: [Bawa Aplikasi Anda Sendiri](bring-your-own-app.md)
- **🚀 Bab Seterusnya**: [Bab 2: Pembangunan Berteraskan AI](../chapter-02-ai-development/README.md)

> Sasaran semakan arahan dan konfigurasi: `azd 1.37.2` (November 2026). Pembinaan bekas dan penggunaan Azure tidak dilaksanakan sebagai sebahagian daripada semakan ini.

## Pengenalan

Memasang azd, masa jalan bahasa yang betul, Docker dan Azure CLI pada setiap mesin memang leceh—dan inilah sebab nombor satu tutorial yang "berfungsi pada mesin saya" gagal untuk orang lain. Sebuah **bekas pembangunan** menyelesaikan masalah ini dengan menerangkan seluruh rantaian alat anda dalam satu fail. Sesiapa sahaja yang membuka projek dalam VS Code atau GitHub Codespaces akan mendapat persekitaran yang sama persis, dengan azd sudah dipasang. Pelajaran ini menunjukkan cara menambahkannya.

## Matlamat Pembelajaran

Pada akhir pelajaran ini, anda akan dapat:
- Memahami maksud bekas pembangunan dan sebab ia membantu penggunaan azd
- Menambah `.devcontainer/devcontainer.json` yang minimum pada projek
- Menyertakan azd, Azure CLI dan Docker melalui ciri Dev Container *ciri*
- Membuka projek dalam GitHub Codespaces atau VS Code

## Hasil Pembelajaran

Selepas menamatkan pelajaran ini, anda akan dapat:
- Mengarang `devcontainer.json` untuk projek azd
- Menambah azd dan alat Azure tanpa pemasangan manual
- Menjalankan `azd up` dari dalam bekas atau Codespace

---

## Apakah Itu Bekas Pembangunan?

Bekas pembangunan ialah persekitaran pembangunan berasaskan Docker yang ditakrifkan oleh fail `.devcontainer/devcontainer.json` dalam repositori anda. Apabila anda membuka projek:

- **VS Code** (dengan sambungan Dev Containers) membina bekas dan menyambungkannya.
- **GitHub Codespaces** membina bekas yang sama dalam awan dan menyediakan editor berasaskan pelayar.

Walau apa pun caranya, setiap penyumbang mendapat alat yang serupa—tanpa perlu menyelesaikan masalah seperti "adakah anda memasang azd?".

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## Langkah 1: Cipta Fail devcontainer

Cipta `.devcontainer/devcontainer.json` di akar projek anda:

```json
{
  "name": "azd-project",
  "image": "mcr.microsoft.com/devcontainers/base:bookworm",
  "features": {
    "ghcr.io/devcontainers/features/azure-cli:1": {},
    "ghcr.io/azure/azure-dev/azd:0": { "version": "1.40.2" },
    "ghcr.io/devcontainers/features/docker-in-docker:2": {},
    "ghcr.io/devcontainers/features/node:1": {}
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-azuretools.azure-dev",
        "ms-azuretools.vscode-bicep"
      ]
    }
  },
  "forwardPorts": [3000],
  "postCreateCommand": "azd version"
}
```

Fungsi setiap bahagian:

| Kunci | Tujuan |
|-----|---------|
| `image` | OS asas untuk bekas |
| `features` | Pemasang prabina—di sini: Azure CLI, **azd**, Docker dan Node.js |
| `customizations.vscode.extensions` | Memasang sambungan azd dan Bicep untuk VS Code secara automatik |
| `forwardPorts` | Mendedahkan port aplikasi anda kepada pelayar |
| `postCreateCommand` | Dijalankan sekali selepas bekas dibina (di sini, pemeriksaan kewarasan) |

> Versi ciri (`azd:0`) dan versi CLI yang dipasang adalah berbeza. Tetapkan pilihan `version` ciri itu kepada `"1.40.2"` untuk menetapkan versi CLI; jangan gunakan versi CLI sebagai teg ciri. Pin ini dikemas kini pada 10 Disember 2026; semakan November di atas kekal sebagai rekod sejarah.

Repositori kursus menggunakan imej pembangunan Python 3.15/Debian Bookworm yang diterbitkan
dan Node.js 26 LTS. Imej aplikasi diuji secara berasingan;
ini tidak mengesahkan keseluruhan binaan ciri Codespaces atau Dev Containers.

---

## Langkah 2: Padankan Ciri dengan Bahasa Aplikasi Anda

Gantikan ciri `node` dengan ciri yang digunakan oleh aplikasi anda:

```jsonc
// Python project
"ghcr.io/devcontainers/features/python:1": {},

// .NET project
"ghcr.io/devcontainers/features/dotnet:2": {},

// Java project
"ghcr.io/devcontainers/features/java:1": {},

// Go project
"ghcr.io/devcontainers/features/go:1": {}
```

Kekalkan `docker-in-docker` semasa membina imej secara setempat. Binaan ACR jauh yang dikonfigurasikan (`docker.remoteBuild: true`) ialah alternatif; jenis hos sahaja tidak semestinya memerlukan Docker setempat.

---

## Langkah 3: Bukanya

**Dalam VS Code:**
1. Pasang sambungan **Dev Containers** .
2. Buka folder projek.
3. Klik **Buka Semula dalam Bekas** apabila diminta (atau jalankan *Dev Containers: Buka Semula dalam Bekas*).

**Dalam GitHub Codespaces:**
1. Tolak repositori ke GitHub.
2. Klik **Kod → Codespaces → Cipta codespace pada main**.
3. Tunggu bekas selesai dibina—azd sedia digunakan dalam terminal.

Jika arahan selepas penciptaan repositori tidak dapat memuat turun pakej Python disebabkan
kegagalan jabat tangan TLS, semak rangkaian dan panduan organisasi anda terlebih dahulu.
Jika anda mempercayai dan dibenarkan menggunakan cermin PyPI awam Tsinghua, anda boleh
cuba semula arahan itu sekali dalam terminal bekas tanpa mengubah konfigurasi
bekas:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Ini menghantar permintaan pakej kepada cermin pihak ketiga itu dan memastikan pengesahan TLS
kekal diaktifkan. Ini ialah penyelesaian pilihan, bukan keperluan.

---

## Langkah 4: Buat Penggunaan dari Dalam Bekas

azd telah diprapasang dalam bekas, jadi aliran kerja biasa terus berfungsi:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **Mengapa `--use-device-code`?** Dalam bekas jauh atau Codespace, tiada pelayar setempat untuk diarahkan, jadi log masuk menggunakan kod peranti ialah cara yang boleh diharap. Anda akan menampal kod ke dalam tab pelayar untuk melengkapkan log masuk.

---

## Masalah Lazim

| Masalah | Penyelesaian |
|---------|-----|
| `azd up` tidak dapat membina imej | Tambah ciri `docker-in-docker` kepada |
| Log masuk pelayar tergantung dalam Codespaces | Gunakan `azd auth login --use-device-code` |
| Alat berbeza antara rakan sepasukan | Tetapkan pin CLI melalui pilihan `version` ciri azd dan tetapkan pin masa jalan bahasa |
| Aplikasi tidak dapat dicapai dalam pelayar | Tambah port pada `forwardPorts` |

---

## Ringkasan

- Bekas pembangunan menjadikan rantaian alat azd anda boleh dihasilkan semula untuk semua orang.
- Tambahkan azd, Azure CLI dan Docker melalui ciri Dev Container *ciri*.
- Padankan ciri bahasa dengan aplikasi anda dan kekalkan `docker-in-docker` untuk hos bekas.
- Gunakan log masuk kod peranti apabila berjalan dalam Codespaces.

---

## 🔗 Navigasi

| Arah | Sumber |
|-----------|----------|
| **Sebelumnya** | [Bawa Aplikasi Anda Sendiri](bring-your-own-app.md) |
| **Laman Utama Bab** | [Bab 1: Asas & Mula Pantas](README.md) |
| **Bab Seterusnya** | [Bab 2: Pembangunan Berteraskan AI](../chapter-02-ai-development/README.md) |

## 📖 Sumber Berkaitan

- [Pemasangan & Persediaan](installation.md)
- [Helaian Rujukan Pantas Arahan](../../resources/cheat-sheet.md)
- [Spesifikasi rasmi Dev Containers](https://containers.dev/)
- [Ciri Dev Container azd](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->