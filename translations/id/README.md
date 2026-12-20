# AZD untuk Pemula: Perjalanan Belajar Terstruktur

![AZD-untuk-pemula](../../translated_images/id/azdbeginners.5527441dd9f74068.webp) 

[![Pengikut GitHub](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![Fork GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![Bintang GitHub](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Discord Azure](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Terjemahan Otomatis (Selalu Terkini)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arab](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgaria](../bg/README.md) | [Burma (Myanmar)](../my/README.md) | [Tionghoa (Sederhana)](../zh-CN/README.md) | [Tionghoa (Tradisional, Hong Kong)](../zh-HK/README.md) | [Tionghoa (Tradisional, Makau)](../zh-MO/README.md) | [Tionghoa (Tradisional, Taiwan)](../zh-TW/README.md) | [Kroasia](../hr/README.md) | [Ceko](../cs/README.md) | [Denmark](../da/README.md) | [Belanda](../nl/README.md) | [Estonia](../et/README.md) | [Finlandia](../fi/README.md) | [Prancis](../fr/README.md) | [Jerman](../de/README.md) | [Yunani](../el/README.md) | [Ibrani](../he/README.md) | [Hindi](../hi/README.md) | [Hungaria](../hu/README.md) | [Indonesia](./README.md) | [Italia](../it/README.md) | [Jepang](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korea](../ko/README.md) | [Lituania](../lt/README.md) | [Melayu](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepal](../ne/README.md) | [Pidgin Nigeria](../pcm/README.md) | [Norwegia](../no/README.md) | [Persia (Farsi)](../fa/README.md) | [Polandia](../pl/README.md) | [Portugis (Brasil)](../pt-BR/README.md) | [Portugis (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumania](../ro/README.md) | [Rusia](../ru/README.md) | [Serbia (Sirilik)](../sr/README.md) | [Slovakia](../sk/README.md) | [Slovenia](../sl/README.md) | [Spanyol](../es/README.md) | [Swahili](../sw/README.md) | [Swedia](../sv/README.md) | [Tagalog (Filipina)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turki](../tr/README.md) | [Ukraina](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnam](../vi/README.md)

> **Lebih Baik Kloning Secara Lokal?**
>
> Repositori ini mencakup terjemahan ke lebih dari 50 bahasa sehingga ukuran unduhannya jauh lebih besar. Untuk mengkloning tanpa terjemahan, gunakan sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Dengan cara ini, Anda mendapatkan semua yang diperlukan untuk menyelesaikan kursus dengan unduhan yang jauh lebih cepat.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Apa yang Baru di azd Hari Ini

> **Tolok ukur validasi sampel (2026-12-10):** Rilis inti stabil terbaru adalah
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> Rilis ini mengubah substitusi lingkungan agar mempertahankan tanda kutip, garis miring terbalik,
> dan baris baru dalam parameter Bicep/Terraform. Pipeline yang sudah ada sebaiknya dijalankan ulang
> `azd pipeline config` dan meninjau perubahan yang dihasilkan. Dukungan extension-provider yang baru masih dalam
> `azd infra generate` tahap pratinjau **pratinjau**.
> Lihat [catatan validasi sampel](examples/VALIDATION.md) untuk mengetahui hal yang benar-benar
> telah diperiksa; tinjauan rilis bukan bukti keberhasilan deployment cloud.

### Makna hasil pemeriksaan sampel Desember untuk pembelajaran Anda

Mulailah dengan [empat sampel aplikasi lokal](examples/README.md), yang memiliki
bukti verifikasi berbasis Azure bertanggal. Inventaris ritel dan panggilan embedding
juga lolos, tetapi deployment ritel multiwilayah secara lengkap masih terhambat;
kontainernya hanyalah placeholder, bukan aplikasi multiagen yang berfungsi.

Bookworm lengkap [image dev-container](docs/chapter-01-foundation/dev-containers.md)
berhasil dibuat. Langkah post-create bawaan mengalami kegagalan TLS PyPI publik di jaringan validasi;
mirror terverifikasi sertifikat yang ditentukan secara eksplisit berhasil menyelesaikan penyiapan. Di antara sepuluh
repositori eksternal yang versinya dikunci, 11 dari 20 pemeriksaan uji build komponen/berhasil diselesaikan dan sembilan
masih terhambat. Hasil ini tidak mengesahkan deployment Azure eksternal.
Gunakan [panduan belajar](resources/study-guide.md) untuk jalur latihan dan
[catatan validasi](examples/VALIDATION.md) untuk bukti serta batasan yang tepat.

> 📌 **Pembaruan GA Foundry (2026-11-09):** Bundel **`microsoft.foundry` 1.0 telah tersedia secara umum**, diumumkan pada [5 November 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Gunakan **`azd >= 1.37.0`** dan instal dengan `azd ext install microsoft.foundry`. Ikuti [panduan agen ter-host](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) untuk penyiapan, pengujian lokal, dan deployment. Pembaruan ini berdasarkan panduan yang dipublikasikan, bukan deployment Azure langsung; status GA bundel tidak berarti setiap fitur opsional, ekstensi, atau SDK telah tersedia secara umum.

Azure Developer CLI mendukung banyak jenis aplikasi, termasuk aplikasi web, API, dan agen AI, melalui host, templat, dan ekstensi yang didukung.

Berikut artinya bagi Anda:

- **Bundel GA untuk pengembangan Foundry.** `microsoft.foundry` memasang tujuh ekstensi inti, termasuk agents, projects, dan Agent Inspector. Kode agen dan pengaturan deployment tetap disatukan dalam `azure.yaml`.
- **Uji secara lokal, lalu deploy kode Anda.** Gunakan `azd ai agent init --deploy-mode code`, `azd provision`, dan `azd ai agent run` untuk memeriksa permintaan dan respons lokal. Kemudian gunakan `azd deploy` untuk build jarak jauh di Foundry, tanpa build kontainer lokal.
- **Ukur kualitas secara terpisah.** Instal **`azure.ai.evaluations`** untuk `azd ai eval generate`, `init`, dan `run start`; ini tidak disertakan dalam bundel. Simpan set data dan rubrik yang telah ditinjau bersama kode Anda. Proyek lama sebaiknya mengikuti [panduan migrasi evaluasi dan pengoptimalan](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Gunakan kembali konfigurasi di CI/CD.** Setelah `azd up`berhasil, konfigurasi pipeline dengan `azd pipeline config`. Instal bundel di runner dan pertahankan pengaturan autentikasi serta lingkungan yang dihasilkan.
- **Penyempurnaan untuk penggunaan sehari-hari.** Rilis terbaru menjadikan `azd init` idempoten (aman untuk dijalankan ulang), membuat `azd auth login` token kedaluwarsa dihapus secara otomatis, dan menambahkan perintah penyiapan awal yang `azd tool` ramah pengguna.
- **Alur kerja inti tidak berubah.** Baik Anda men-deploy aplikasi todo, mikrolayanan, maupun solusi AI multiagen, perintahnya tetap sama.

> **Catatan untuk pengguna Aspire:** Microsoft kini menyebut produk ini hanya sebagai **Aspire** (sebelumnya “.NET Aspire”). Dukungan azd untuk Aspire tidak berubah—hanya namanya yang diperbarui.

Jika Anda pernah menggunakan azd, dukungan AI adalah pengembangan alami—bukan alat terpisah atau jalur tingkat lanjut. Jika Anda baru memulai, Anda akan mempelajari satu alur kerja yang dapat digunakan untuk semuanya.

---

## 🚀 Apa Itu Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** adalah alat baris perintah yang ramah bagi pengembang dan memudahkan deployment aplikasi ke Azure. Alih-alih membuat dan menghubungkan puluhan sumber daya Azure secara manual, Anda dapat men-deploy seluruh aplikasi dengan satu perintah.

### Keajaiban `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

Templat menyediakan konfigurasi aplikasi dan infrastruktur. Deployment yang berhasil tetap memerlukan layanan yang didukung/model, kuota dan izin yang memadai, input yang benar, serta verifikasi aplikasi yang telah di-deploy. `azd up` tidak otomatis menjadikan templat aman, patuh, atau siap produksi.

---

## ❓ Azure Developer CLI vs Azure CLI: Apa Perbedaannya?

Ini adalah pertanyaan yang paling sering diajukan pemula. Berikut jawaban singkatnya:

| Fitur | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Tujuan** | Mengelola sumber daya Azure secara satu per satu | Men-deploy aplikasi lengkap |
| **Fokus** | Berfokus pada infrastruktur | Berfokus pada aplikasi |
| **Contoh** | `az webapp create --name myapp...` | `azd up` |
| **Kurva Pembelajaran** | Harus memahami layanan Azure | Cukup memahami aplikasi Anda |
| **Terbaik Untuk** | DevOps, Infrastruktur | Pengembang, Pembuatan Prototipe |

### Analogi Sederhana

- **Azure CLI** ibarat memiliki semua alat untuk membangun rumah—palu, gergaji, paku. Anda bisa membangun apa saja, tetapi perlu memahami konstruksi.
- **Azure Developer CLI** ibarat menyewa kontraktor—Anda menjelaskan apa yang diinginkan, lalu mereka yang mengurus pembangunannya.

### Kapan Menggunakan Masing-Masing

| Skenario | Gunakan Ini |
|----------|----------|
| “Saya ingin men-deploy aplikasi web dengan cepat” | `azd up` |
| “Saya hanya perlu membuat akun penyimpanan” | `az storage account create` |
| “Saya sedang membangun aplikasi AI lengkap” | `azd init --template azure-search-openai-demo` |
| “Saya perlu men-debug sumber daya Azure tertentu” | `az resource show` |
| “Saya ingin men-deploy ke lingkungan produksi yang telah dikonfigurasi” | Tinjau konfigurasi, akses, biaya, dan gerbang operasional sebelum `azd up --environment production` |

### Keduanya Bekerja Bersama!

AZD dan Azure CLI memiliki autentikasi dan konfigurasi yang terpisah. Gunakan `azd auth login` untuk AZD, dan `az login` saat hook atau perintah diagnostik secara eksplisit memerlukan Azure CLI. Anda dapat menggunakan keduanya:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Temukan Templat di Awesome AZD

Jangan mulai dari awal! **Awesome AZD** adalah kumpulan templat siap deploy dari komunitas:

| Sumber Daya | Deskripsi |
|----------|-------------|
| 🔗 [**Galeri Awesome AZD**](https://azure.github.io/awesome-azd/) | Jelajahi lebih dari 200 templat dengan deployment sekali klik |
| 🔗 [**Kirim Templat**](https://github.com/Azure/awesome-azd/issues) | Kontribusikan templat Anda ke komunitas |
| 🔗 [**Repositori GitHub**](https://github.com/Azure/awesome-azd) | Beri bintang dan jelajahi sumbernya |

### Templat AI Populer dari Awesome AZD

Pilih satu templat di direktori kosongnya sendiri; perintah di bawah ini adalah pilihan alternatif. Argumen di akhir `.` menginisialisasi direktori tersebut.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Memulai dalam 3 Langkah

Sebelum memulai, pastikan komputer Anda siap untuk templat yang ingin di-deploy:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Jika pemeriksaan yang diwajibkan gagal, perbaiki terlebih dahulu, lalu lanjutkan dengan langkah cepat.

### Langkah 1: Instal AZD (2 menit)

**Windows:**
```powershell
winget install microsoft.azd
```

**macOS:**
```bash
brew tap azure/azd && brew install azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

### Langkah 2: Lakukan Autentikasi untuk AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Jika Anda tidak yakin mana yang diperlukan, ikuti seluruh alur penyiapan di [Instalasi & Penyiapan](docs/chapter-01-foundation/installation.md#authentication-setup).

### Langkah 3: Terapkan Aplikasi Pertama Anda

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Hasil yang diharapkan: HTTP 200 dengan `"status": "healthy"`. Pesan penyelesaian deployment
saja bukan bukti bahwa aplikasi berfungsi. Template lama `todo-nodejs-mongo`
telah diarsipkan; gunakan sampel lokal yang masih dipelihara untuk panduan mulai cepat ini.

### Bersihkan Sumber Daya (Jangan Lupa!)

```bash
# Review the resources before confirming their removal
azd down
```

Jalankan pembersihan dari direktori sampel yang dipilih dan periksa lingkungan
serta grup sumber daya yang tepat sebelum mengonfirmasi. Verifikasi penghapusan di Azure; pengajuan
penghapusan belum berarti penghapusan selesai. Sumber daya Foundry yang digunakan kembali dan ARM retail
deployment memerlukan peninjauan pembersihan [tersendiri](examples/README.md#cleanup).
Jangan sertakan kredensial, pengidentifikasi akun privat/sumber daya, dan dump lingkungan
dalam commit, issue, atau pull request.

---

## 📚 Cara Menggunakan Kursus Ini

Kursus ini dirancang untuk **pembelajaran bertahap** - mulai dari bagian yang sesuai dengan kemampuan Anda, lalu tingkatkan secara bertahap:

| Pengalaman Anda | Mulai di Sini |
|-----------------|------------|
| **Benar-benar baru mengenal Azure** | [Bab 1: Dasar-Dasar](#-chapter-1-foundation--quick-start) |
| **Mengenal Azure, baru mengenal AZD** | [Bab 1: Dasar-Dasar](#-chapter-1-foundation--quick-start) |
| **Ingin men-deploy aplikasi AI** | [Bab 2: Pengembangan yang Mengutamakan AI](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Ingin berlatih langsung** | [🎓 Lokakarya Interaktif](workshop/README.md) - lab terpandu 3–4 jam |
| **Membutuhkan pola produksi** | [Bab 8: Produksi & Enterprise](#-chapter-8-production--enterprise-patterns) |

### Penyiapan Cepat

1. **Fork Repositori Ini**: [![fork GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Klon Repositori**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Dapatkan Bantuan**: [Komunitas Azure Discord](https://discord.com/invite/ByRwuEEgH4)

> **Lebih Suka Mengklon Secara Lokal?**

> Repositori ini menyertakan lebih dari 50 terjemahan bahasa yang secara signifikan meningkatkan ukuran unduhan. Untuk mengklon tanpa terjemahan, gunakan sparse checkout:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Dengan ini, Anda mendapatkan semua yang diperlukan untuk menyelesaikan kursus dengan unduhan yang jauh lebih cepat.


## Ringkasan Kursus

Kuasai Azure Developer CLI (azd) melalui bab-bab terstruktur yang dirancang untuk pembelajaran bertahap. **Berfokus khusus pada deployment aplikasi AI dengan integrasi Microsoft Foundry.**

### Mengapa Kursus Ini Penting bagi Developer Modern

Developer yang men-deploy beban kerja AI biasanya membutuhkan panduan tentang:
- Arsitektur AI multi-layanan yang kompleks
- Praktik terbaik deployment AI untuk produksi  
- Integrasi dan konfigurasi layanan Azure AI
- Optimalisasi biaya untuk beban kerja AI
- Pemecahan masalah deployment khusus AI

### Tujuan Pembelajaran

Setelah menyelesaikan kursus terstruktur ini, Anda akan dapat:
- **Menguasai Dasar-Dasar AZD**: Konsep inti, instalasi, dan konfigurasi
- **Men-deploy Aplikasi AI**: Menggunakan AZD dengan layanan Microsoft Foundry
- **Menerapkan Infrastructure as Code**: Mengelola sumber daya Azure dengan template Bicep
- **Memecahkan Masalah Deployment**: Mengatasi masalah umum dan men-debug kendala
- **Mengoptimalkan untuk Produksi**: Keamanan, penskalaan, pemantauan, dan manajemen biaya
- **Membangun Solusi Multi-Agen**: Men-deploy arsitektur AI yang kompleks

## Sebelum Memulai: Akun, Akses, dan Asumsi

Sebelum memulai Bab 1, pastikan hal-hal berikut sudah tersedia. Langkah instalasi selanjutnya dalam panduan ini mengasumsikan bahwa kebutuhan dasar ini sudah dipenuhi.

- **Langganan Azure**: Anda dapat menggunakan langganan yang sudah ada dari tempat kerja atau akun pribadi, atau membuat [uji coba gratis](https://aka.ms/azurefreetrial) untuk memulai.
- **Izin untuk membuat sumber daya Azure**: Untuk sebagian besar latihan, Anda perlu memiliki setidaknya akses **Kontributor** pada langganan atau grup sumber daya target. Beberapa bab juga mengasumsikan bahwa Anda dapat membuat grup sumber daya, identitas terkelola, dan penetapan RBAC.
- [**Akun GitHub**](https://github.com): Ini berguna untuk melakukan fork repositori, melacak perubahan Anda sendiri, dan menggunakan GitHub Codespaces untuk lokakarya.
- **Prasyarat runtime template**: Beberapa template memerlukan alat lokal seperti Node.js, Python, Java, atau Docker. Jalankan validator penyiapan sebelum memulai agar Anda dapat menemukan alat yang belum tersedia lebih awal.
- **Pemahaman dasar tentang terminal**: Anda tidak perlu menjadi ahli, tetapi sebaiknya nyaman menjalankan perintah seperti `git clone`, `azd auth login`, dan `azd up`.

> **Bekerja dengan langganan enterprise?**
> Jika lingkungan Azure Anda dikelola oleh administrator, pastikan sebelumnya bahwa Anda dapat men-deploy sumber daya di langganan atau grup sumber daya yang akan digunakan. Jika tidak, mintalah langganan sandbox atau akses Kontributor sebelum memulai.

> **Baru mengenal Azure?**
> Mulailah dengan uji coba Azure atau langganan bayar sesuai pemakaian Anda di https://aka.ms/azurefreetrial agar Anda dapat menyelesaikan latihan dari awal hingga akhir tanpa menunggu persetujuan di tingkat tenant.

## 🗺️ Peta Kursus: Navigasi Cepat per Bab

Setiap bab memiliki README khusus yang berisi tujuan pembelajaran, panduan mulai cepat, dan latihan:

| Bab | Topik | Materi | Durasi | Tingkat Kesulitan |
|---------|-------|---------|----------|------------|
| **[Bab 1: Dasar-Dasar](docs/chapter-01-foundation/README.md)** | Memulai | [Dasar-Dasar AZD](docs/chapter-01-foundation/azd-basics.md) &#124; [Instalasi](docs/chapter-01-foundation/installation.md) &#124; [Proyek Pertama](docs/chapter-01-foundation/first-project.md) | 30–45 menit | ⭐ |
| **[Bab 2: Pengembangan AI](docs/chapter-02-ai-development/README.md)** | Aplikasi yang Mengutamakan AI | [Integrasi Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [Agen AI](docs/chapter-02-ai-development/agents.md) &#124; [Deployment Model](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Lokakarya](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1–2 jam | ⭐⭐ |
| **[Bab 3: Konfigurasi](docs/chapter-03-configuration/README.md)** | Autentikasi & Keamanan | [Konfigurasi](docs/chapter-03-configuration/configuration.md) &#124; [Autentikasi & Keamanan](docs/chapter-03-configuration/authsecurity.md) | 45–60 menit | ⭐⭐ |
| **[Bab 4: Infrastruktur](docs/chapter-04-infrastructure/README.md)** | IaC & Deployment | [Panduan Deployment](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Penyediaan](docs/chapter-04-infrastructure/provisioning.md) | 1–1,5 jam | ⭐⭐⭐ |
| **[Bab 5: Multi-Agen](docs/chapter-05-multi-agent/README.md)** | Solusi Agen AI | [Skenario Retail](examples/retail-scenario.md) &#124; [Pola Koordinasi](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2–3 jam | ⭐⭐⭐⭐ |
| **[Bab 6: Pra-Deployment](docs/chapter-06-pre-deployment/README.md)** | Perencanaan & Validasi | [Pemeriksaan Pra-Penerbangan](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Perencanaan Kapasitas](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [Pemilihan SKU](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 jam | ⭐⭐ |
| **[Bab 7: Pemecahan Masalah](docs/chapter-07-troubleshooting/README.md)** | Debug & Perbaikan | [Masalah Umum](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Debugging](docs/chapter-07-troubleshooting/debugging.md) &#124; [Masalah AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1–1,5 jam | ⭐⭐ |
| **[Bab 8: Produksi](docs/chapter-08-production/README.md)** | Pola Enterprise | [Praktik Produksi](docs/chapter-08-production/production-ai-practices.md) | 2–3 jam | ⭐⭐⭐⭐ |
| **[🎓 Lokakarya](workshop/README.md)** | Lab Praktik Langsung | [Pendahuluan](workshop/docs/instructions/0-Introduction.md) &#124; [Pemilihan](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Validasi](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Pembongkaran](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Konfigurasi](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Kustomisasi](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Penghentian](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Penutup](workshop/docs/instructions/7-Wrap-up.md) | 3–4 jam | ⭐⭐ |

**Total Durasi Kursus:** ~10–14 jam | **Perkembangan Keterampilan:** Pemula → Siap Produksi

---

## 📚 Bab Pembelajaran

*Pilih jalur pembelajaran berdasarkan tingkat pengalaman dan tujuan Anda*

### 🚀 Bab 1: Dasar-Dasar & Mulai Cepat
**Prasyarat**: Langganan Azure, pengetahuan dasar tentang baris perintah  
**Durasi**: 30–45 menit  
**Tingkat Kesulitan**: ⭐

#### Yang Akan Anda Pelajari
- Memahami dasar-dasar Azure Developer CLI
- Menginstal AZD di platform Anda
- Deployment pertama Anda yang berhasil

#### Sumber Pembelajaran
- **🎯 Mulai di Sini**: [Apa itu Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Teori**: [Dasar-Dasar AZD](docs/chapter-01-foundation/azd-basics.md) - Konsep dan terminologi inti
- **⚙️ Penyiapan**: [Instalasi & Penyiapan](docs/chapter-01-foundation/installation.md) - Panduan khusus platform
- **🛠️ Praktik Langsung**: [Proyek Pertama Anda](docs/chapter-01-foundation/first-project.md) - Tutorial langkah demi langkah
- **📋 Referensi Cepat**: [Ringkasan Perintah](resources/cheat-sheet.md)

#### Latihan Praktis
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Hasil Bab**: Berhasil men-deploy aplikasi web sederhana ke Azure menggunakan AZD

**✅ Validasi Keberhasilan:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Waktu yang Dibutuhkan:** 30–45 menit  
**📈 Tingkat Keterampilan Setelahnya:** Dapat men-deploy aplikasi dasar secara mandiri

---

### 🤖 Bab 2: Pengembangan yang Mengutamakan AI (Direkomendasikan untuk Developer AI)
**Prasyarat**: Bab 1 telah diselesaikan  
**Durasi**: 1–2 jam  
**Tingkat Kesulitan**: ⭐⭐

#### Yang Akan Anda Pelajari
- Integrasi Microsoft Foundry dengan AZD
- Men-deploy aplikasi bertenaga AI
- Memahami konfigurasi layanan AI

#### Sumber Pembelajaran
- **🎯 Mulai di Sini**: [Integrasi Microsoft Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 Agen AI**: [Panduan Agen AI](docs/chapter-02-ai-development/agents.md) - Men-deploy agen cerdas dengan AZD
- **📖 Pola**: [Deployment Model AI](docs/chapter-02-ai-development/ai-model-deployment.md) - Men-deploy dan mengelola model AI
- **🛠️ Lokakarya**: [Lab Lokakarya AI](docs/chapter-02-ai-development/ai-workshop-lab.md) - Menyiapkan solusi AI Anda agar kompatibel dengan AZD
- **🎥 Panduan Interaktif**: [Materi Lokakarya](workshop/README.md) - Pembelajaran berbasis browser dengan MkDocs * Lingkungan DevContainer
- **📋 Template**: [Template Microsoft Foundry](#featured-microsoft-foundry-templates)
- **📝 Contoh**: [Contoh Deployment AZD](examples/README.md)

#### Latihan Praktis
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Hasil Bab**: Men-deploy dan mengonfigurasi aplikasi obrolan bertenaga AI dengan kemampuan RAG

**✅ Validasi Keberhasilan:**
```bash
# After Chapter 2, you should be able to:
azd init --template azure-search-openai-demo .
azd up
# Test the AI chat interface
# Ask questions and get AI-powered responses with sources
# Verify search integration works
azd monitor  # Check Application Insights shows telemetry
azd down --force --purge
```

**📊 Waktu yang Dibutuhkan:** 1–2 jam  
**📈 Tingkat Keterampilan Setelahnya:** Dapat men-deploy aplikasi pembelajaran AI dan mengidentifikasi persyaratan tambahan untuk kesiapan produksi
**💰 Kesadaran Biaya:** Pahami biaya pengembangan per bulan sebesar $80-150/dan biaya produksi per bulan sebesar $300-3500/per bulan

#### 💰 Pertimbangan Biaya untuk Deployment AI

**Lingkungan Pengembangan (Perkiraan $80-150/per bulan):**
- Model Microsoft Foundry (Bayar sesuai pemakaian): $0-50/per bulan (berdasarkan penggunaan token)
- AI Search (Tingkat Basic): $75/per bulan
- Container Apps (Konsumsi): $0-20/per bulan
- Penyimpanan (Standar): $1-5/per bulan

**Lingkungan Produksi (Perkiraan $300-3,500+/per bulan):**
- Model Microsoft Foundry (PTU untuk performa yang konsisten): $3,000+/per bulan ATAU bayar sesuai pemakaian dengan volume tinggi
- AI Search (Tingkat Standard): $250/per bulan
- Container Apps (Khusus): $50-100/per bulan
- Application Insights: $5-50/per bulan
- Penyimpanan (Premium): $10-50/per bulan

**💡 Tips Optimalisasi Biaya:**
- Periksa harga inferensi model dan kredit khusus akun; Azure OpenAI tidak menyediakan kuota gratis bulanan universal sebesar 50.000 token
- Jalankan `azd down` untuk menghapus sumber daya setelah tidak lagi diperlukan, sesudah memeriksa lingkungan yang dipilih
- Mulai dengan tagihan berbasis konsumsi, lalu tingkatkan ke PTU hanya untuk produksi
- Gunakan `azd provision --preview` untuk memeriksa infrastruktur yang direncanakan, lalu hitung harga sumber daya yang dihasilkan dengan Azure Pricing Calculator
- Aktifkan penskalaan otomatis: bayar hanya untuk penggunaan aktual

**Pemantauan Biaya:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Bab 3: Konfigurasi & Autentikasi
**Prasyarat**: Bab 1 telah diselesaikan  
**Durasi**: 45–60 menit  
**Tingkat Kesulitan**: ⭐⭐

#### Yang Akan Anda Pelajari
- Konfigurasi dan pengelolaan lingkungan
- Praktik terbaik autentikasi dan keamanan
- Penamaan dan pengorganisasian sumber daya

#### Sumber Pembelajaran
- **📖 Konfigurasi**: [Panduan Konfigurasi](docs/chapter-03-configuration/configuration.md) - Penyiapan lingkungan
- **🔐 Keamanan**: [Pola autentikasi dan identitas terkelola](docs/chapter-03-configuration/authsecurity.md) - Pola autentikasi
- **📝 Contoh**: [Contoh Aplikasi Database](examples/database-app/README.md) - Contoh Database AZD

#### Latihan Praktis
- Konfigurasikan beberapa lingkungan (dev, staging, prod)
- Siapkan autentikasi identitas terkelola
- Terapkan konfigurasi khusus untuk setiap lingkungan

**💡 Hasil Bab**: Kelola beberapa lingkungan dengan autentikasi dan keamanan yang tepat

---

### 🏗️ Bab 4: Infrastruktur sebagai Kode & Deployment
**Prasyarat**: Bab 1–3 telah diselesaikan  
**Durasi**: 1–1,5 jam  
**Tingkat Kesulitan**: ⭐⭐⭐

#### Yang Akan Anda Pelajari
- Pola deployment tingkat lanjut
- Infrastruktur sebagai Kode dengan Bicep
- Strategi penyediaan sumber daya

#### Sumber Pembelajaran
- **📖 Deployment**: [Panduan Deployment](docs/chapter-04-infrastructure/deployment-guide.md) - Alur kerja lengkap
- **🏗️ Penyediaan**: [Menyediakan Sumber Daya](docs/chapter-04-infrastructure/provisioning.md) - Pengelolaan sumber daya Azure
- **📝 Contoh**: [Contoh Container App](../../examples/container-app) - Deployment dalam kontainer

#### Latihan Praktis
- Buat templat Bicep khusus
- Deploy aplikasi dengan beberapa layanan
- Terapkan strategi deployment blue-green

**💡 Hasil Bab**: Deploy aplikasi kompleks dengan beberapa layanan menggunakan templat infrastruktur khusus

---

### 🎯 Bab 5: Solusi AI Multi-Agen (Lanjutan)
**Prasyarat**: Bab 1–2 telah diselesaikan  
**Durasi**: 2–3 jam  
**Tingkat Kesulitan**: ⭐⭐⭐⭐

#### Yang Akan Anda Pelajari
- Pola arsitektur multi-agen
- Orkestrasi dan koordinasi agen
- Deployment AI siap produksi

#### Sumber Pembelajaran
- **🤖 Desain Unggulan**: [Solusi Multi-Agen Ritel](examples/retail-scenario.md) - Cetak biru arsitektur, bukan aplikasi lengkap
- **🛠️ Templat ARM**: [Paket Templat ARM](../../examples/retail-multiagent-arm-template) - Kerangka infrastruktur; tinjau prasyarat dan komponen aplikasi yang belum tersedia
- **📖 Arsitektur**: [Pola koordinasi multi-agen](docs/chapter-06-pre-deployment/coordination-patterns.md) - Pola

#### Latihan Praktis
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Hasil Bab**: Pahami desain multi-agen dan identifikasi pekerjaan implementasi, validasi, serta operasional yang diperlukan di luar kerangka infrastruktur

---

### 🔍 Bab 6: Validasi & Perencanaan Sebelum Deployment
**Prasyarat**: Bab 4 telah diselesaikan  
**Durasi**: 1 jam  
**Tingkat Kesulitan**: ⭐⭐

#### Yang Akan Anda Pelajari
- Perencanaan kapasitas dan validasi sumber daya
- Strategi pemilihan SKU
- Pemeriksaan awal dan otomatisasi

#### Sumber Pembelajaran
- **📊 Perencanaan**: [Perencanaan Kapasitas](docs/chapter-06-pre-deployment/capacity-planning.md) - Validasi sumber daya
- **💰 Pemilihan**: [Pemilihan SKU](docs/chapter-06-pre-deployment/sku-selection.md) - Pilihan hemat biaya
- **✅ Validasi**: [Pemeriksaan Awal](docs/chapter-06-pre-deployment/preflight-checks.md) - Skrip otomatis

#### Latihan Praktis
- Jalankan skrip validasi kapasitas
- Optimalkan pemilihan SKU demi menghemat biaya
- Terapkan pemeriksaan otomatis sebelum deployment

**💡 Hasil Bab**: Validasi dan optimalkan deployment sebelum dijalankan

---

### 🚨 Bab 7: Pemecahan Masalah & Debugging
**Prasyarat**: Salah satu bab deployment telah diselesaikan  
**Durasi**: 1–1,5 jam  
**Tingkat Kesulitan**: ⭐⭐

#### Yang Akan Anda Pelajari
- Pendekatan debugging sistematis
- Masalah umum dan solusinya
- Pemecahan masalah khusus AI

#### Sumber Pembelajaran
- **🔧 Masalah Umum**: [Masalah Umum](docs/chapter-07-troubleshooting/common-issues.md) - FAQ dan solusi
- **🕵️ Debugging**: [Panduan Debugging](docs/chapter-07-troubleshooting/debugging.md) - Strategi langkah demi langkah
- **🤖 Masalah AI**: [Pemecahan Masalah Khusus AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Masalah layanan AI

#### Latihan Praktis
- Diagnosis kegagalan deployment
- Atasi masalah autentikasi
- Debug konektivitas layanan AI

**💡 Hasil Bab**: Diagnosis dan atasi masalah deployment umum secara mandiri

---

### 🏢 Bab 8: Pola Produksi & Perusahaan
**Prasyarat**: Bab 1–4 telah diselesaikan  
**Durasi**: 2–3 jam  
**Tingkat Kesulitan**: ⭐⭐⭐⭐

#### Yang Akan Anda Pelajari
- Strategi deployment produksi
- Pola keamanan perusahaan
- Pemantauan dan optimalisasi biaya

#### Sumber Pembelajaran
- **🏭 Produksi**: [Praktik Terbaik AI untuk Produksi](docs/chapter-08-production/production-ai-practices.md) - Pola perusahaan
- **📝 Contoh**: [Contoh Microservices](../../examples/microservices) - Arsitektur kompleks
- **📊 Pemantauan**: [Integrasi Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Pemantauan

#### Latihan Praktis
- Terapkan pola keamanan perusahaan
- Siapkan pemantauan menyeluruh
- Deploy ke produksi dengan tata kelola yang tepat

**💡 Hasil Bab**: Deploy aplikasi siap perusahaan dengan kemampuan produksi yang lengkap

---

## 🎓 Ikhtisar Lokakarya: Pengalaman Belajar Langsung

> **⚠️ STATUS LOKAKARYA: Sedang Dikembangkan**  
> Materi lokakarya saat ini sedang dikembangkan dan disempurnakan. Modul inti berfungsi, tetapi beberapa bagian tingkat lanjut belum lengkap. Kami terus berupaya menyelesaikan semua konten. [Lihat progres →](workshop/README.md)

### Materi Lokakarya Interaktif
**Pembelajaran langsung yang menyeluruh dengan alat berbasis browser dan latihan terpandu**

Materi lokakarya kami menyediakan pengalaman belajar interaktif yang terstruktur untuk melengkapi kurikulum berbasis bab di atas. Lokakarya ini dirancang untuk pembelajaran mandiri maupun sesi yang dipandu instruktur.

#### 🛠️ Fitur Lokakarya
- **Antarmuka Berbasis Browser**: Lokakarya lengkap berbasis MkDocs dengan fitur pencarian, penyalinan, dan tema
- **Integrasi GitHub Codespaces**: Penyiapan lingkungan pengembangan dengan satu klik
- **Jalur Pembelajaran Terstruktur**: Latihan terpandu dalam 8 modul (Total 3–4 jam)
- **Metodologi Bertahap**: Pengenalan → Pemilihan → Validasi → Penguraian → Konfigurasi → Penyesuaian → Pembongkaran → Penutup
- **Lingkungan DevContainer Interaktif**: Alat dan dependensi yang telah dikonfigurasi sebelumnya

#### 📚 Struktur Modul Lokakarya
Lokakarya ini mengikuti **metodologi bertahap 8 modul** yang memandu Anda dari tahap penemuan hingga mahir melakukan deployment:

| Modul | Topik | Yang Akan Anda Lakukan | Durasi |
|--------|-------|----------------|----------|
| **0. Pengenalan** | Ikhtisar Lokakarya | Pahami tujuan pembelajaran, prasyarat, dan struktur lokakarya | 15 menit |
| **1. Pemilihan** | Penemuan Templat | Jelajahi templat AZD dan pilih templat AI yang tepat untuk skenario Anda | 20 menit |
| **2. Validasi** | Deploy & Verifikasi | Deploy templat dengan `azd up` dan validasi bahwa infrastrukturnya berfungsi | 30 menit |
| **3. Penguraian** | Pahami Strukturnya | Gunakan GitHub Copilot untuk menjelajahi arsitektur templat, file Bicep, dan pengorganisasian kode | 30 menit |
| **4. Konfigurasi** | Pendalaman azure.yaml | Kuasai `azure.yaml` konfigurasi, hook siklus hidup, dan variabel lingkungan | 30 menit |
| **5. Penyesuaian** | Jadikan Milik Anda | Aktifkan AI Search, pelacakan, evaluasi, dan sesuaikan untuk skenario Anda | 45 menit |
| **6. Pembongkaran** | Bersihkan | Hapus penyediaan sumber daya dengan aman menggunakan `azd down --purge` | 15 menit |
| **7. Penutup** | Langkah Berikutnya | Tinjau pencapaian dan konsep utama, lalu lanjutkan perjalanan belajar Anda | 15 menit |

**Alur Lokakarya:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Memulai Lokakarya
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Hasil Pembelajaran Lokakarya
Setelah menyelesaikan lokakarya, peserta akan dapat:
- **Deploy Aplikasi AI Produksi**: Menggunakan AZD dengan layanan Microsoft Foundry
- **Menguasai Arsitektur Multi-Agen**: Menerapkan solusi agen AI yang terkoordinasi
- **Menerapkan Praktik Terbaik Keamanan**: Mengonfigurasi autentikasi dan kontrol akses
- **Mengoptimalkan untuk Skala**: Merancang deployment yang hemat biaya dan berkinerja tinggi
- **Memecahkan Masalah Deployment**: Mengatasi masalah umum secara mandiri

#### 📖 Sumber Daya Lokakarya
- **🎥 Panduan Interaktif**: [Materi Lokakarya](workshop/README.md) - Lingkungan belajar berbasis browser
- **📋 Petunjuk untuk Setiap Modul**:
  - [0. Pengenalan](workshop/docs/instructions/0-Introduction.md) - Ikhtisar dan tujuan lokakarya
  - [1. Pemilihan](workshop/docs/instructions/1-Select-AI-Template.md) - Temukan dan pilih templat AI
  - [2. Validasi](workshop/docs/instructions/2-Validate-AI-Template.md) - Deploy dan verifikasi templat
  - [3. Penguraian](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Jelajahi arsitektur templat
  - [4. Konfigurasi](workshop/docs/instructions/4-Configure-AI-Template.md) - Kuasai azure.yaml
  - [5. Penyesuaian](workshop/docs/instructions/5-Customize-AI-Template.md) - Sesuaikan dengan skenario Anda
  - [6. Pembongkaran](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Bersihkan sumber daya
  - [7. Penutup](workshop/docs/instructions/7-Wrap-up.md) - Tinjauan dan langkah berikutnya
- **🛠️ Lab Lokakarya AI**: [Lab Lokakarya AI](docs/chapter-02-ai-development/ai-workshop-lab.md) - Latihan yang berfokus pada AI
- **💡 Mulai Cepat**: [Panduan Penyiapan Lokakarya](workshop/README.md#browser-based-guide) - Konfigurasi lingkungan

**Cocok untuk**: Pelatihan perusahaan, mata kuliah universitas, pembelajaran mandiri, dan program pelatihan intensif bagi pengembang.

---

## 📖 Pendalaman: Kemampuan AZD

Selain dasar-dasarnya, AZD menyediakan fitur canggih untuk deployment produksi:

- **Deployment berbasis templat** - Gunakan templat siap pakai untuk pola aplikasi umum
- **Infrastruktur sebagai Kode** - Kelola sumber daya Azure menggunakan Bicep atau Terraform  
- **Alur kerja terintegrasi** - Sediakan, deploy, dan pantau aplikasi dengan lancar
- **Ramah bagi pengembang** - Dioptimalkan untuk produktivitas dan pengalaman pengembang

### **AZD + Microsoft Foundry: Sempurna untuk Deployment AI**

**Mengapa Menggunakan AZD untuk Solusi AI?** AZD mengatasi tantangan utama yang dihadapi pengembang AI:

- **Templat Siap AI** - Templat yang telah dikonfigurasi sebelumnya untuk Microsoft Foundry Models, Azure AI Services, dan beban kerja ML
- **Deployment AI yang Aman** - Pola keamanan bawaan untuk layanan AI, kunci API, dan endpoint model  
- **Pola AI Produksi** - Praktik terbaik untuk deployment aplikasi AI yang dapat diskalakan dan hemat biaya
- **Alur Kerja AI Menyeluruh** - Dari pengembangan model hingga deployment produksi dengan pemantauan yang tepat
- **Optimalisasi Biaya** - Strategi alokasi dan penskalaan sumber daya yang cerdas untuk beban kerja AI
- **Integrasi Microsoft Foundry** - Koneksi lancar ke katalog model dan endpoint Microsoft Foundry

---

## 🎯 Pustaka Templat & Contoh

### Unggulan: Templat Microsoft Foundry
**Mulailah di sini jika Anda men-deploy aplikasi AI!**

> **Catatan:** Templat ini menunjukkan beragam pola AI. Sebagiannya merupakan Azure Samples eksternal, sementara yang lain adalah implementasi lokal.

| Templat | Bab | Tingkat Kesulitan | Layanan | Jenis |
|----------|---------|------------|----------|------|
| [**Mulai menggunakan obrolan AI**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Bab 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Eksternal |
| [**Mulai menggunakan agen AI**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Bab 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Eksternal |
| [**Demo Azure Search + OpenAI**](https://github.com/Azure-Samples/azure-search-openai-demo) | Bab 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (default) + Storage | Eksternal |
| [**Panduan Memulai Cepat Aplikasi Obrolan OpenAI**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Bab 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Eksternal |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Bab 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Eksternal |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Bab 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Eksternal |
| [**Solusi Multi-Agen Ritel**](examples/retail-scenario.md) | Bab 5 | ⭐⭐⭐⭐ | Arsitektur yang diusulkan dan kerangka infrastruktur; implementasi aplikasi diperlukan | **Cetak biru lokal** |

### Unggulan: Skenario Pembelajaran Lengkap
**Templat pembelajaran yang dipetakan ke bab; verifikasi status setiap proyek upstream**

Repositori `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, dan `contoso-chat` telah **diarsipkan**
saat diperiksa pada 10 Desember 2026. Tautan di bawah ini merupakan referensi historis,
bukan rekomendasi deployment yang masih dipelihara. Gunakan
[aplikasi lokal](examples/README.md) atau templat aktif yang prasyaratnya
telah Anda tinjau. Tidak ada templat eksternal yang disertifikasi siap produksi di sini.

| Templat | Bab Pembelajaran | Tingkat Kesulitan | Pembelajaran Utama |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Bab 2 | ⭐ | Pola dasar penerapan AI |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Bab 2 | ⭐⭐ | Implementasi RAG dengan Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Bab 2 | ⭐⭐ | Chat berbasis agen dan pengujian evaluasi khusus sampel |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Bab 5 | ⭐⭐⭐ | Kerangka kerja agen dan pemanggilan fungsi |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Bab 8 | ⭐⭐⭐ | Orkestrasi AI perusahaan |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Bab 5 | ⭐⭐⭐⭐ | Arsitektur multi-agen dengan agen Pelanggan dan Inventaris |

### Jenis Pembelajaran melalui Contoh

> **📌 Contoh Lokal vs. Eksternal:**  
> **Contoh Lokal** (di repositori ini) = Periksa README contoh untuk mengetahui status implementasi dan prasyarat
> **Contoh Eksternal** (Azure Samples) = Klon dari repositori yang ditautkan

#### Contoh Lokal (Siap Digunakan)
- [**Solusi Multi-Agen Ritel**](examples/retail-scenario.md) - Cetak biru arsitektur dengan kerangka infrastruktur ARM
  - Peran agen Pelanggan dan Inventaris yang diusulkan
  - Pemantauan, evaluasi, dan kode aplikasi harus diterapkan dan diverifikasi
  - Penyediaan sumber daya saja tidak menghasilkan aplikasi ritel yang berfungsi

#### Contoh Lokal - Aplikasi Kontainer (Bab 2-5)
**Contoh penerapan kontainer yang komprehensif dalam repositori ini:**
- [**Contoh Container App**](examples/container-app/README.md) - Panduan lengkap untuk penerapan berbasis kontainer
  - [API Flask Sederhana](../../examples/container-app/simple-flask-api) - API REST dasar dengan penskalaan hingga nol
  - [Arsitektur Layanan Mikro](../../examples/container-app/microservices) - Contoh pembelajaran dua layanan; penguatan untuk produksi memerlukan pekerjaan tambahan
  - Pola penerapan Mulai Cepat, Produksi, dan Lanjutan
  - Panduan pemantauan, keamanan, dan pengoptimalan biaya

#### Contoh Eksternal - Aplikasi Sederhana (Bab 1-2)
**Referensi historis dan contoh kontainer aktif (periksa status sebelum digunakan):**
- [Aplikasi Web Sederhana - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Pola penerapan dasar
- [Situs Web Statis - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Penerapan konten statis
- [Container App - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - Penerapan API REST

#### Contoh Eksternal - Integrasi Database (Bab 3-4)  
- [Aplikasi Database - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Pola konektivitas database
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Alur kerja data tanpa server

#### Contoh Eksternal - Pola Lanjutan (Bab 4-8)
- [Layanan Mikro Java](https://github.com/Azure-Samples/java-microservices-aca-lab) - Arsitektur multi-layanan
- [Pekerjaan Container Apps](https://github.com/Azure-Samples/container-apps-jobs) - Pemrosesan latar belakang  
- [Pipeline ML Perusahaan](https://github.com/Azure/mlops-v2) - Pola referensi MLOps; bukan templat AZD siap pakai

### Kumpulan Templat Eksternal
- [**Galeri Templat AZD Resmi**](https://azure.github.io/awesome-azd/) - Kumpulan pilihan templat resmi dan komunitas
- [**Templat Azure Developer CLI**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Dokumentasi templat Microsoft Learn
- [**Direktori Contoh**](examples/README.md) - Contoh pembelajaran lokal dengan penjelasan terperinci

---

## 📚 Sumber Daya & Referensi Pembelajaran

### Referensi Singkat
- [**Lembar Contekan Perintah**](resources/cheat-sheet.md) - Perintah azd penting yang dikelompokkan berdasarkan bab
- [**Glosarium**](resources/glossary.md) - Terminologi Azure dan azd  
- [**FAQ**](resources/faq.md) - Pertanyaan umum yang dikelompokkan berdasarkan bab pembelajaran
- [**Panduan Belajar**](resources/study-guide.md) - Latihan praktik yang komprehensif

### Lokakarya Praktik Langsung
- [**Lab Lokakarya AI**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Jadikan solusi AI Anda dapat diterapkan dengan AZD (2-3 jam)
- [**Lokakarya Interaktif**](workshop/README.md) - Latihan terpandu 8 modul dengan MkDocs dan GitHub Codespaces
  - Mengikuti: Pengantar → Pemilihan → Validasi → Penguraian → Konfigurasi → Penyesuaian → Pembongkaran → Penutup

### Sumber Daya Pembelajaran Eksternal
- [Dokumentasi Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Pusat Arsitektur Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Kalkulator Harga Azure](https://azure.microsoft.com/pricing/calculator/)
- [Status Azure](https://status.azure.com/)

### Keterampilan Agen AI untuk Editor Anda
- [**Keterampilan Microsoft Azure di skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 keterampilan agen terbuka untuk Azure AI, Foundry, penerapan, diagnostik, pengoptimalan biaya, dan lainnya. Instal di GitHub Copilot, Cursor, Claude Code, atau agen lain yang didukung:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Panduan Pemecahan Masalah Cepat

**Masalah umum yang dihadapi pemula dan solusi langsung:**

<details>
<summary><strong>❌ "azd: command not found"</strong></summary>

```bash
# Install AZD first
# Windows (PowerShell):
winget install microsoft.azd

# macOS:
brew tap azure/azd && brew install azd

# Linux:
curl -fsSL https://aka.ms/install-azd.sh | bash

# Verify installation
azd version
```
</details>

<details>
<summary><strong>❌ "No subscription found" atau "Subscription not set"</strong></summary>

```bash
# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id-or-name>"

# Set for AZD environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# Verify
az account show
```
</details>

<details>
<summary><strong>❌ "InsufficientQuota" atau "Quota exceeded"</strong></summary>

```bash
# Try different Azure region
azd env set AZURE_LOCATION "westus2"
azd up

# Or use smaller SKUs in development
# Edit infra/main.parameters.json:
{
  "sku": "B1"  // Instead of "P1V2"
}
```
</details>

<details>
<summary><strong>❌ "azd up" gagal di tengah proses</strong></summary>

```bash
# Option 1: Inspect the error and retry after correcting its cause
azd show
azd up --debug

# Option 2: Just fix infrastructure
azd provision

# Option 3: Check detailed status
azd show

# Option 4: Check logs in Azure Monitor
azd monitor --logs
```
</details>

<details>
<summary><strong>❌ "Authentication failed" atau "Token expired"</strong></summary>

```bash
# Re-authenticate for AZD
azd auth logout
azd auth login

# Optional: refresh Azure CLI too if you are running az commands
az logout
az login

# Verify authentication
az account show
```
</details>

<details>
<summary><strong>❌ "Resource already exists" atau konflik penamaan</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ Penerapan templat memakan waktu terlalu lama</strong></summary>

**Waktu tunggu normal:**
- Aplikasi web sederhana: 5-10 menit
- Aplikasi dengan database: 10-15 menit
- Aplikasi AI: 15-25 menit (Penyediaan OpenAI lambat)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ "Permission denied" atau "Forbidden"</strong></summary>

```bash
# Check your Azure role
az role assignment list --assignee $(az account show --query user.name -o tsv)

# You need at least "Contributor" role
# Ask your Azure admin to grant:
# - Contributor (for resources)
# - User Access Administrator (for role assignments)
```
</details>

<details>
<summary><strong>❌ Tidak dapat menemukan URL aplikasi yang diterapkan</strong></summary>

```bash
# Show all service endpoints
azd show

# Or open Azure Portal
azd monitor

# Check specific service
azd env get-values
# Look for *_URL variables
```
</details>

### 📚 Sumber Daya Pemecahan Masalah Lengkap

- **Panduan Masalah Umum:** [Solusi Terperinci](docs/chapter-07-troubleshooting/common-issues.md)
- **Masalah Khusus AI:** [Pemecahan Masalah AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Panduan Debugging:** [Debugging Langkah demi Langkah](docs/chapter-07-troubleshooting/debugging.md)
- **Dapatkan Bantuan:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Penyelesaian Kursus & Sertifikasi

### Pelacakan Kemajuan
Lacak kemajuan pembelajaran Anda di setiap bab:

- [ ] **Bab 1**: Dasar & Mulai Cepat ✅
- [ ] **Bab 2**: Pengembangan yang Mengutamakan AI ✅  
- [ ] **Bab 3**: Konfigurasi & Autentikasi ✅
- [ ] **Bab 4**: Infrastruktur sebagai Kode & Penerapan ✅
- [ ] **Bab 5**: Solusi AI Multi-Agen ✅
- [ ] **Bab 6**: Validasi & Perencanaan Sebelum Penerapan ✅
- [ ] **Bab 7**: Pemecahan Masalah & Debugging ✅
- [ ] **Bab 8**: Pola Produksi & Perusahaan ✅

### Verifikasi Pembelajaran
Setelah menyelesaikan setiap bab, verifikasi pengetahuan Anda dengan:
1. **Latihan Praktik**: Selesaikan penerapan praktik langsung pada bab tersebut
2. **Pemeriksaan Pengetahuan**: Tinjau bagian FAQ untuk bab Anda
3. **Diskusi Komunitas**: Bagikan pengalaman Anda di Azure Discord
4. **Bab Berikutnya**: Lanjutkan ke tingkat kompleksitas berikutnya

### Manfaat Penyelesaian Kursus
Setelah menyelesaikan semua bab, Anda akan memiliki:
- **Pengalaman Produksi**: Menerapkan aplikasi AI nyata ke Azure
- **Keterampilan Profesional**: Kemampuan penerapan siap perusahaan  
- **Pengakuan Komunitas**: Anggota aktif komunitas pengembang Azure
- **Kemajuan Karier**: Keahlian penerapan AZD dan AI yang banyak diminati

---

## 🤝 Komunitas & Dukungan

### Dapatkan Bantuan & Dukungan
- **Masalah Teknis**: [Laporkan bug dan ajukan permintaan fitur](https://github.com/microsoft/azd-for-beginners/issues)
- **Pertanyaan Pembelajaran**: [Komunitas Microsoft Azure Discord](https://discord.gg/microsoft-azure) dan [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Bantuan Khusus AI**: Bergabunglah dengan [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Dokumentasi**: [Dokumentasi resmi Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Wawasan Komunitas dari Microsoft Foundry Discord

**Topik yang dibahas komunitas:**
- Penerapan multi-layanan, pengelolaan kredensial, dan kesiapan produksi
- Templat khusus AI, panduan pemecahan masalah, dan praktik terbaik

**Bergabunglah dengan komunitas kami untuk:**
- Berbagi pengalaman AZD + AI dan mendapatkan bantuan
- Mengakses pratinjau awal templat AI baru
- Berkontribusi pada praktik terbaik penerapan AI
- Memengaruhi pengembangan fitur AI + AZD di masa mendatang

### Berkontribusi pada Kursus
Kami menyambut kontribusi! Silakan baca [Panduan Kontribusi](CONTRIBUTING.md) untuk mengetahui detail tentang:
- **Peningkatan Konten**: Sempurnakan bab dan contoh yang ada
- **Contoh Baru**: Tambahkan skenario dan templat dunia nyata  
- **Terjemahan**: Bantu mempertahankan dukungan multibahasa
- **Laporan Bug**: Tingkatkan akurasi dan kejelasan
- **Standar Komunitas**: Ikuti pedoman komunitas inklusif kami

---

## 📄 Informasi Kursus

### Lisensi
Proyek ini dilisensikan berdasarkan MIT License - lihat [LICENSE](../../LICENSE) untuk mengetahui detailnya.

### Sumber Daya Pembelajaran Microsoft Terkait

Tim kami membuat kursus pembelajaran komprehensif lainnya:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j untuk Pemula](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js untuk Pemula](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain untuk Pemula](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agen
[![AZD untuk Pemula](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI untuk Pemula](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP untuk Pemula](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agen AI untuk Pemula](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Seri AI Generatif
[![AI Generatif untuk Pemula](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI Generatif (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![AI Generatif (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![AI Generatif (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Pembelajaran Inti
[![ML untuk Pemula](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Ilmu Data untuk Pemula](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI untuk Pemula](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Keamanan Siber untuk Pemula](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Pengembangan Web untuk Pemula](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT untuk Pemula](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Pengembangan XR untuk Pemula](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Seri Copilot
[![Copilot untuk Pemrograman Berpasangan dengan AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot untuk C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Petualangan Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Navigasi Kursus

**🚀 Siap untuk Mulai Belajar?**

**Pemula**: Mulailah dengan [Bab 1: Dasar-Dasar & Mulai Cepat](#-chapter-1-foundation--quick-start)  
**Pengembang AI**: Langsung ke [Bab 2: Pengembangan yang Mengutamakan AI](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Pengembang Berpengalaman**: Mulailah dengan [Bab 3: Konfigurasi & Autentikasi](#️-chapter-3-configuration--authentication)

**Langkah Selanjutnya**: [Mulai Bab 1 - Dasar-Dasar AZD](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->