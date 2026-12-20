# Dev Containers & GitHub Codespaces untuk azd

**Navigasi Bab:**
- **📚 Beranda Kursus**: [AZD untuk Pemula](../../README.md)
- **📖 Bab Saat Ini**: Bab 1 - Dasar & Mulai Cepat
- **⬅️ Sebelumnya**: [Bawa Aplikasi Anda Sendiri](bring-your-own-app.md)
- **🚀 Berikutnya**: [Bab 2: Pengembangan yang Mengutamakan AI](../chapter-02-ai-development/README.md)

> Target tinjauan perintah dan konfigurasi: `azd 1.37.2` (November 2026). Pembuatan container dan deployment Azure tidak dijalankan sebagai bagian dari tinjauan ini.

## Pendahuluan

Memasang azd, runtime bahasa yang tepat, Docker, dan Azure CLI di setiap mesin merepotkan—dan inilah alasan utama tutorial yang "berfungsi di mesin saya" gagal bagi orang lain. Sebuah **dev container** mengatasi masalah ini dengan mendeskripsikan seluruh toolchain Anda dalam sebuah file. Siapa pun yang membuka proyek di VS Code atau GitHub Codespaces akan mendapatkan lingkungan yang persis sama, dengan azd yang sudah terpasang. Pelajaran ini menunjukkan cara menambahkannya.

## Tujuan Pembelajaran

Di akhir pelajaran ini, Anda akan dapat:
- Memahami apa itu dev container dan mengapa bermanfaat untuk azd
- Menambahkan `.devcontainer/devcontainer.json` minimal ke sebuah proyek
- Menyertakan azd, Azure CLI, dan Docker melalui fitur Dev Container *fitur*
- Membuka proyek di GitHub Codespaces atau VS Code

## Hasil Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan dapat:
- Menulis `devcontainer.json` untuk proyek azd
- Menambahkan azd dan tool Azure tanpa instalasi manual
- Menjalankan `azd up` dari dalam container atau Codespace

---

## Apa Itu Dev Container?

Dev container adalah lingkungan pengembangan berbasis Docker yang didefinisikan oleh sebuah `.devcontainer/devcontainer.json` file di repositori Anda. Saat Anda membuka proyek:

- **VS Code** (dengan ekstensi Dev Containers) membangun container dan menghubungkan Anda ke dalamnya.
- **GitHub Codespaces** membangun container yang sama di cloud dan menyediakan editor berbasis browser.

Bagaimanapun, setiap kontributor mendapatkan alat yang identik—tanpa pemecahan masalah "apakah Anda sudah memasang azd?".

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## Langkah 1: Buat File devcontainer

Buat `.devcontainer/devcontainer.json` di root proyek Anda:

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

Fungsi setiap bagian:

| Kunci | Tujuan |
|-----|---------|
| `image` | OS dasar untuk container |
| `features` | Penginstal siap pakai—di sini: Azure CLI, **azd**, Docker, dan Node.js |
| `customizations.vscode.extensions` | Memasang ekstensi VS Code azd dan Bicep secara otomatis |
| `forwardPorts` | Mengekspos port aplikasi Anda ke browser |
| `postCreateCommand` | Dijalankan sekali setelah container dibangun (di sini, pemeriksaan kewajaran) |

> Versi fitur (`azd:0`) dan versi CLI yang terpasang berbeda. Atur opsi `version` fitur ke `"1.40.2"` untuk menetapkan versi CLI; jangan gunakan versi CLI sebagai tag fitur. Pin ini diperbarui pada 10 Desember 2026; tinjauan November di atas tetap merupakan catatan historis.

Repositori kursus menggunakan citra pengembangan Debian Bookworm/Python 3.15 yang dipublikasikan
dan Node.js 26 LTS. Citra aplikasi diuji secara terpisah;
ini tidak menyatakan bahwa build fitur Codespaces atau Dev Containers lengkap telah terverifikasi.

---

## Langkah 2: Sesuaikan Fitur dengan Bahasa Aplikasi Anda

Ganti fitur `node` dengan fitur yang sesuai untuk aplikasi Anda:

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

Pertahankan `docker-in-docker` saat membangun citra secara lokal. Build ACR jarak jauh yang dikonfigurasi (`docker.remoteBuild: true`) adalah alternatif; jenis host saja tidak selalu mengharuskan Docker lokal.

---

## Langkah 3: Buka

**Di VS Code:**
1. Pasang ekstensi **Dev Containers** .
2. Buka folder proyek.
3. Klik **Buka Kembali dalam Container** saat diminta (atau jalankan *Dev Containers: Buka Kembali dalam Container*).

**Di GitHub Codespaces:**
1. Dorong repositori ke GitHub.
2. Klik **Code → Codespaces → Create codespace on main**.
3. Tunggu hingga container selesai dibangun—azd siap digunakan di terminal.

Jika perintah pascapembuatan repositori tidak dapat mengunduh paket Python karena
kegagalan jabat tangan TLS, periksa jaringan dan panduan organisasi Anda terlebih dahulu.
Jika Anda memercayai dan diizinkan menggunakan mirror PyPI publik Tsinghua, Anda dapat
mencoba kembali perintah tersebut sekali di terminal container tanpa mengubah
konfigurasi container:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Tindakan ini mengirim permintaan paket ke mirror pihak ketiga tersebut dan tetap mengaktifkan
verifikasi TLS. Ini adalah solusi sementara opsional, bukan keharusan.

---

## Langkah 4: Deploy dari Dalam Container

azd sudah terpasang di container, jadi alur kerja normal langsung berfungsi:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **Mengapa `--use-device-code`?** Dalam container jarak jauh atau Codespace, tidak ada browser lokal untuk dialihkan, jadi login dengan kode perangkat adalah cara yang andal. Anda akan menempelkan kode ke tab browser untuk menyelesaikan proses masuk.

---

## Masalah Umum

| Masalah | Perbaikan |
|---------|-----|
| `azd up` tidak dapat membangun citra | Tambahkan fitur `docker-in-docker` fitur |
| Login browser macet di Codespaces | Gunakan `azd auth login --use-device-code` |
| Alat yang digunakan berbeda antaranggota tim | Tetapkan versi CLI melalui opsi `version` fitur azd dan tetapkan versi runtime bahasa |
| Aplikasi tidak dapat diakses di browser | Tambahkan port ke `forwardPorts` |

---

## Ringkasan

- Dev container membuat toolchain azd Anda dapat direproduksi oleh semua orang.
- Tambahkan azd, Azure CLI, dan Docker melalui fitur Dev Container *fitur*.
- Sesuaikan fitur bahasa dengan aplikasi Anda dan pertahankan `docker-in-docker` untuk host container.
- Gunakan login dengan kode perangkat saat berjalan di dalam Codespaces.

---

## 🔗 Navigasi

| Arah | Sumber daya |
|-----------|----------|
| **Sebelumnya** | [Bawa Aplikasi Anda Sendiri](bring-your-own-app.md) |
| **Beranda Bab** | [Bab 1: Dasar & Mulai Cepat](README.md) |
| **Bab Berikutnya** | [Bab 2: Pengembangan yang Mengutamakan AI](../chapter-02-ai-development/README.md) |

## 📖 Sumber Daya Terkait

- [Instalasi & Penyiapan](installation.md)
- [Contekan Perintah](../../resources/cheat-sheet.md)
- [Spesifikasi Resmi Dev Containers](https://containers.dev/)
- [Fitur Dev Container azd](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->