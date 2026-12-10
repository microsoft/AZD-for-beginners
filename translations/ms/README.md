# AZD untuk Pemula: Perjalanan Pembelajaran Berstruktur

![AZD-untuk-pemula](../../translated_images/ms/azdbeginners.5527441dd9f74068.webp) 

[![Pemerhati GitHub](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![Fork GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![Bintang GitHub](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Discord Azure](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Terjemahan Automatik (Sentiasa Terkini)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arab](../ar/README.md) | [Benggali](../bn/README.md) | [Bulgaria](../bg/README.md) | [Burma (Myanmar)](../my/README.md) | [Cina (Ringkas)](../zh-CN/README.md) | [Cina (Tradisional, Hong Kong)](../zh-HK/README.md) | [Cina (Tradisional, Macau)](../zh-MO/README.md) | [Cina (Tradisional, Taiwan)](../zh-TW/README.md) | [Croatia](../hr/README.md) | [Czech](../cs/README.md) | [Denmark](../da/README.md) | [Belanda](../nl/README.md) | [Estonia](../et/README.md) | [Finland](../fi/README.md) | [Perancis](../fr/README.md) | [Jerman](../de/README.md) | [Yunani](../el/README.md) | [Ibrani](../he/README.md) | [Hindi](../hi/README.md) | [Hungary](../hu/README.md) | [Indonesia](../id/README.md) | [Itali](../it/README.md) | [Jepun](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korea](../ko/README.md) | [Lithuania](../lt/README.md) | [Melayu](./README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepal](../ne/README.md) | [Pidgin Nigeria](../pcm/README.md) | [Norway](../no/README.md) | [Parsi (Parsi)](../fa/README.md) | [Poland](../pl/README.md) | [Portugis (Brazil)](../pt-BR/README.md) | [Portugis (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romania](../ro/README.md) | [Rusia](../ru/README.md) | [Serbia (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenia](../sl/README.md) | [Sepanyol](../es/README.md) | [Swahili](../sw/README.md) | [Sweden](../sv/README.md) | [Tagalog (Filipina)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turki](../tr/README.md) | [Ukraine](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnam](../vi/README.md)

> **Lebih Suka Mengklon Secara Setempat?**
>
> Repositori ini merangkumi terjemahan dalam lebih 50 bahasa, yang meningkatkan saiz muat turun dengan ketara. Untuk mengklon tanpa terjemahan, gunakan sparse checkout:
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
> Ini menyediakan semua yang anda perlukan untuk menyelesaikan kursus dengan muat turun yang jauh lebih pantas.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Perkara Baharu dalam azd Hari Ini

> 📌 **Kemas kini Foundry GA (2026-11-09):** Pakej **`microsoft.foundry` 1.0 kini tersedia secara umum**, diumumkan pada [5 November 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Gunakan **`azd >= 1.37.0`** dan pasangkannya dengan `azd ext install microsoft.foundry`. Ikuti panduan [ejen dihoskan](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) untuk persediaan, ujian setempat dan penggunaan. Kemas kini ini berdasarkan panduan yang diterbitkan, bukan penggunaan Azure secara langsung; ketersediaan umum pakej tidak bermakna setiap ciri pilihan, sambungan atau SDK turut tersedia secara umum.

Azure Developer CLI menyokong pelbagai jenis aplikasi, termasuk aplikasi web, API dan ejen AI, melalui hos, templat dan sambungan yang disokong.

Maksudnya untuk anda:

- **Pakej GA untuk pembangunan Foundry.** `microsoft.foundry` memasang tujuh sambungan teras, termasuk ejen, projek dan Agent Inspector. Kod ejen dan tetapan penggunaan kekal bersama dalam `azure.yaml`.
- **Uji secara setempat, kemudian gunakan kod anda.** Gunakan `azd ai agent init --deploy-mode code`, `azd provision`, dan `azd ai agent run` untuk memeriksa permintaan dan respons setempat. Kemudian gunakan `azd deploy` untuk binaan jauh dalam Foundry, tanpa binaan kontena setempat.
- **Ukur kualiti secara berasingan.** Pasang **`azure.ai.evaluations`** untuk `azd ai eval generate`, `init`, dan `run start`; ia tidak disertakan dalam pakej. Simpan set data dan rubrik yang telah disemak bersama kod anda. Projek lama perlu mengikuti panduan migrasi [penilaian dan pengoptimuman](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Guna semula konfigurasi dalam CI/CD.** Selepas `azd up`yang berjaya, konfigurasikan saluran paip dengan `azd pipeline config`. Pasang pakej pada pelaksana dan kekalkan tetapan pengesahan serta persekitaran yang dijana.
- **Perkara asas harian yang lebih lancar.** Keluaran terkini menjadikan `azd init` idempoten (selamat untuk dijalankan semula), menjadikan `azd auth login` token lapuk dibersihkan secara automatik, dan menambah gesaan persediaan kali pertama yang `azd tool` mesra pengguna.
- **Aliran kerja teras tidak berubah.** Sama ada anda menggunakan aplikasi todo, perkhidmatan mikro atau penyelesaian AI berbilang ejen, arahannya tetap sama.

> **Nota untuk pengguna Aspire:** Microsoft kini merujuk produk ini hanya sebagai **Aspire** (dahulunya ".NET Aspire"). Sokongan azd untuk Aspire tidak berubah—hanya namanya dikemas kini.

Jika anda pernah menggunakan azd, sokongan AI ialah peluasan semula jadi—bukan alat berasingan atau laluan lanjutan. Jika anda baru bermula, anda akan mempelajari satu aliran kerja yang sesuai untuk segala-galanya.

---

## 🚀 Apakah Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** ialah alat baris perintah mesra pembangun yang memudahkan penggunaan aplikasi ke Azure. Daripada mencipta dan menyambungkan berpuluh-puluh sumber Azure secara manual, anda boleh menggunakan keseluruhan aplikasi dengan satu arahan.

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

Templat membekalkan aplikasi dan konfigurasi infrastruktur. Penggunaan yang berjaya tetap memerlukan perkhidmatan yang disokong/model, kuota dan kebenaran yang mencukupi, input yang betul serta pengesahan aplikasi yang telah digunakan. `azd up` tidak secara automatik menjadikan templat selamat, patuh atau sedia untuk produksi.

---

## ❓ Azure Developer CLI berbanding Azure CLI: Apakah Perbezaannya?

Inilah soalan yang paling kerap ditanya oleh pemula. Jawapan ringkasnya:

| Ciri | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Tujuan** | Mengurus sumber Azure secara individu | Menggunakan aplikasi lengkap |
| **Pendekatan** | Berfokus pada infrastruktur | Berfokus pada aplikasi |
| **Contoh** | `az webapp create --name myapp...` | `azd up` |
| **Keluk Pembelajaran** | Perlu mengetahui perkhidmatan Azure | Cukup mengetahui aplikasi anda |
| **Paling Sesuai Untuk** | DevOps, Infrastruktur | Pembangun, Prototaip |

### Analogi Mudah

- **Azure CLI** ibarat mempunyai semua alatan untuk membina rumah—tukul, gergaji, paku. Anda boleh membina apa-apa sahaja, tetapi perlu tahu tentang pembinaan.
- **Azure Developer CLI** ibarat mengupah kontraktor—anda terangkan perkara yang diingini, lalu mereka menguruskan pembinaannya.

### Bila Perlu Menggunakan Setiap Alat

| Senario | Gunakan Ini |
|----------|----------|
| "Saya mahu menggunakan aplikasi web saya dengan pantas" | `azd up` |
| "Saya hanya perlu mencipta akaun storan" | `az storage account create` |
| "Saya sedang membina aplikasi AI yang lengkap" | `azd init --template azure-search-openai-demo` |
| "Saya perlu menyahpepijat sumber Azure tertentu" | `az resource show` |
| "Saya mahu menggunakan aplikasi ke persekitaran produksi yang telah dikonfigurasikan" | Semak konfigurasi, akses, kos dan kawalan operasi sebelum `azd up --environment production` |

### Kedua-duanya Berfungsi Bersama!

AZD dan Azure CLI mempunyai pengesahan dan konfigurasi yang berasingan. Gunakan `azd auth login` untuk AZD, dan `az login` apabila cangkuk atau arahan diagnostik memerlukan Azure CLI secara khusus. Anda boleh menggunakan kedua-duanya:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Cari Templat dalam Awesome AZD

Jangan bermula dari kosong! **Awesome AZD** ialah himpunan templat sedia untuk digunakan oleh komuniti:

| Sumber | Penerangan |
|----------|-------------|
| 🔗 [**Galeri Awesome AZD**](https://azure.github.io/awesome-azd/) | Lihat lebih 200 templat dengan penggunaan satu klik |
| 🔗 [**Serahkan Templat**](https://github.com/Azure/awesome-azd/issues) | Sumbangkan templat anda kepada komuniti |
| 🔗 [**Repositori GitHub**](https://github.com/Azure/awesome-azd) | Berikan bintang dan terokai sumbernya |

### Templat AI Popular daripada Awesome AZD

Pilih satu templat dalam direktori kosongnya sendiri; arahan di bawah ialah pilihan alternatif. Aksara `.` memulakan direktori itu.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Bermula dalam 3 Langkah

Sebelum bermula, pastikan mesin anda bersedia untuk templat yang ingin digunakan:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Jika mana-mana semakan yang diperlukan gagal, selesaikan dahulu sebelum meneruskan panduan mula pantas.

### Langkah 1: Pasang AZD (2 minit)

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

### Langkah 2: Sahkan untuk AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Jika anda tidak pasti yang mana diperlukan, ikuti keseluruhan aliran persediaan dalam [Pemasangan & Persediaan](docs/chapter-01-foundation/installation.md#authentication-setup).

### Langkah 3: Gunakan Aplikasi Pertama Anda

```bash
# Initialize from a template
azd init --template todo-nodejs-mongo .

# Deploy to Azure (creates everything!)
azd up
```

**🎉 Itu sahaja!** Aplikasi anda kini tersedia secara langsung di Azure.

### Bersihkan Sumber (Jangan Lupa!)

```bash
# Remove all resources when done experimenting
azd down --force --purge
```

---

## 📚 Cara Menggunakan Kursus Ini

Kursus ini direka untuk **pembelajaran berperingkat** - mulakan pada tahap yang anda selesa dan tingkatkan kemahiran secara beransur-ansur:

| Pengalaman Anda | Mulakan Di Sini |
|-----------------|------------|
| **Baharu sepenuhnya kepada Azure** | [Bab 1: Asas](#-chapter-1-foundation--quick-start) |
| **Mengenali Azure, baharu kepada AZD** | [Bab 1: Asas](#-chapter-1-foundation--quick-start) |
| **Mahu menggunakan aplikasi AI** | [Bab 2: Pembangunan Berteraskan AI](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Mahu latihan amali** | [🎓 Bengkel Interaktif](workshop/README.md) - makmal berpandu selama 3-4 jam |
| **Memerlukan corak produksi** | [Bab 8: Produksi & Perusahaan](#-chapter-8-production--enterprise-patterns) |

### Persediaan Pantas

1. **Fork Repositori Ini**: [![Fork GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Klonkannya**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Dapatkan Bantuan**: [Komuniti Azure Discord](https://discord.com/invite/ByRwuEEgH4)

> **Lebih Suka Mengklon Secara Setempat?**

> Repositori ini merangkumi lebih 50 terjemahan bahasa, yang meningkatkan saiz muat turun dengan ketara. Untuk mengklon tanpa terjemahan, gunakan sparse checkout:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Ini memberikan anda segala yang diperlukan untuk menamatkan kursus dengan muat turun yang jauh lebih pantas.


## Gambaran Keseluruhan Kursus

Kuasai Azure Developer CLI (azd) melalui bab berstruktur yang direka untuk pembelajaran secara berperingkat. **Fokus khusus pada penggunaan aplikasi AI dengan integrasi Microsoft Foundry.**

### Sebab Kursus Ini Penting untuk Pembangun Moden

Pembangun yang menggunakan beban kerja AI lazimnya memerlukan panduan tentang:
- Seni bina AI berbilang perkhidmatan yang kompleks
- Amalan terbaik penggunaan AI untuk produksi  
- Integrasi dan konfigurasi perkhidmatan Azure AI
- Pengoptimuman kos untuk beban kerja AI
- Penyelesaian masalah penggunaan khusus AI

### Objektif Pembelajaran

Dengan melengkapkan kursus berstruktur ini, anda akan dapat:
- **Menguasai Asas AZD**: Konsep teras, pemasangan dan konfigurasi
- **Menggunakan Aplikasi AI**: Menggunakan AZD dengan perkhidmatan Microsoft Foundry
- **Melaksanakan Infrastruktur sebagai Kod**: Mengurus sumber Azure dengan templat Bicep
- **Menyelesaikan Masalah Penggunaan**: Menyelesaikan isu lazim dan menyahpepijat masalah
- **Mengoptimumkan untuk Produksi**: Keselamatan, penskalaan, pemantauan dan pengurusan kos
- **Membina Penyelesaian Berbilang Ejen**: Menggunakan seni bina AI yang kompleks

## Sebelum Bermula: Akaun, Akses dan Andaian

Sebelum memulakan Bab 1, pastikan anda telah menyediakan perkara berikut. Langkah pemasangan dalam panduan ini mengandaikan asas-asas ini sudah tersedia.

- **Langganan Azure**: Anda boleh menggunakan langganan sedia ada daripada tempat kerja atau akaun sendiri, atau mencipta [percubaan percuma](https://aka.ms/azurefreetrial) untuk bermula.
- **Kebenaran untuk mencipta sumber Azure**: Untuk kebanyakan latihan, anda hendaklah mempunyai sekurang-kurangnya akses **Penyumbang** pada langganan atau kumpulan sumber sasaran. Sesetengah bab juga mungkin mengandaikan bahawa anda boleh mencipta kumpulan sumber, identiti terurus dan tugasan RBAC.
- [**Akaun GitHub**](https://github.com): Ini berguna untuk membuat fork repositori, menjejaki perubahan anda sendiri dan menggunakan GitHub Codespaces untuk bengkel.
- **Prasyarat masa jalan templat**: Sesetengah templat memerlukan alat setempat seperti Node.js, Python, Java atau Docker. Jalankan pengesah persediaan sebelum bermula supaya anda dapat mengesan alat yang tiada lebih awal.
- **Kebiasaan asas menggunakan terminal**: Anda tidak perlu menjadi pakar, tetapi anda harus selesa menjalankan arahan seperti `git clone`, `azd auth login`, dan `azd up`.

> **Bekerja dengan langganan perusahaan?**
> Jika persekitaran Azure anda diuruskan oleh pentadbir, sahkan terlebih dahulu bahawa anda boleh menggunakan sumber dalam langganan atau kumpulan sumber yang ingin digunakan. Jika tidak, minta langganan kotak pasir atau akses Penyumbang sebelum bermula.

> **Baharu menggunakan Azure?**
> Mulakan dengan percubaan Azure atau langganan bayar mengikut penggunaan anda sendiri di https://aka.ms/azurefreetrial supaya anda boleh menyelesaikan semua latihan dari awal hingga akhir tanpa menunggu kelulusan peringkat penyewa.

## 🗺️ Peta Kursus: Navigasi Pantas mengikut Bab

Setiap bab mempunyai README khusus yang mengandungi objektif pembelajaran, panduan mula pantas dan latihan:

| Bab | Topik | Pelajaran | Tempoh | Kerumitan |
|---------|-------|---------|----------|------------|
| **[Bab 1: Asas](docs/chapter-01-foundation/README.md)** | Bermula | [Asas AZD](docs/chapter-01-foundation/azd-basics.md) &#124; [Pemasangan](docs/chapter-01-foundation/installation.md) &#124; [Projek Pertama](docs/chapter-01-foundation/first-project.md) | 30-45 minit | ⭐ |
| **[Bab 2: Pembangunan AI](docs/chapter-02-ai-development/README.md)** | Aplikasi Berteraskan AI | [Integrasi Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [Ejen AI](docs/chapter-02-ai-development/agents.md) &#124; [Penggunaan Model](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Bengkel](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1-2 jam | ⭐⭐ |
| **[Bab 3: Konfigurasi](docs/chapter-03-configuration/README.md)** | Pengesahan & Keselamatan | [Konfigurasi](docs/chapter-03-configuration/configuration.md) &#124; [Pengesahan & Keselamatan](docs/chapter-03-configuration/authsecurity.md) | 45-60 minit | ⭐⭐ |
| **[Bab 4: Infrastruktur](docs/chapter-04-infrastructure/README.md)** | IaC & Penggunaan | [Panduan Penggunaan](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Peruntukan](docs/chapter-04-infrastructure/provisioning.md) | 1-1.5 jam | ⭐⭐⭐ |
| **[Bab 5: Berbilang Ejen](docs/chapter-05-multi-agent/README.md)** | Penyelesaian Ejen AI | [Senario Peruncitan](examples/retail-scenario.md) &#124; [Corak Penyelarasan](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2-3 jam | ⭐⭐⭐⭐ |
| **[Bab 6: Pra-Penggunaan](docs/chapter-06-pre-deployment/README.md)** | Perancangan & Pengesahan | [Semakan Awal](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Perancangan Kapasiti](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [Pemilihan SKU](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 jam | ⭐⭐ |
| **[Bab 7: Penyelesaian Masalah](docs/chapter-07-troubleshooting/README.md)** | Nyahpepijat & Baiki | [Isu Lazim](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Penyahpepijatan](docs/chapter-07-troubleshooting/debugging.md) &#124; [Isu AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1-1.5 jam | ⭐⭐ |
| **[Bab 8: Produksi](docs/chapter-08-production/README.md)** | Corak Perusahaan | [Amalan Produksi](docs/chapter-08-production/production-ai-practices.md) | 2-3 jam | ⭐⭐⭐⭐ |
| **[🎓 Bengkel](workshop/README.md)** | Makmal Amali | [Pengenalan](workshop/docs/instructions/0-Introduction.md) &#124; [Pemilihan](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Pengesahan](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Penyahbinaan](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Konfigurasi](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Penyesuaian](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Pemusnahan](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Rumusan](workshop/docs/instructions/7-Wrap-up.md) | 3-4 jam | ⭐⭐ |

**Jumlah Tempoh Kursus:** ~10-14 jam | **Perkembangan Kemahiran:** Pemula → Bersedia untuk Produksi

---

## 📚 Bab Pembelajaran

*Pilih laluan pembelajaran berdasarkan tahap pengalaman dan matlamat anda*

### 🚀 Bab 1: Asas & Mula Pantas
**Prasyarat**: Langganan Azure, pengetahuan asas baris perintah  
**Tempoh**: 30-45 minit  
**Kerumitan**: ⭐

#### Perkara yang Akan Dipelajari
- Memahami asas Azure Developer CLI
- Memasang AZD pada platform anda
- Penggunaan pertama anda yang berjaya

#### Sumber Pembelajaran
- **🎯 Mulakan Di Sini**: [Apakah Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Teori**: [Asas AZD](docs/chapter-01-foundation/azd-basics.md) - Konsep teras dan istilah
- **⚙️ Persediaan**: [Pemasangan & Persediaan](docs/chapter-01-foundation/installation.md) - Panduan khusus platform
- **🛠️ Amali**: [Projek Pertama Anda](docs/chapter-01-foundation/first-project.md) - Tutorial langkah demi langkah
- **📋 Rujukan Pantas**: [Lembaran Ringkas Arahan](resources/cheat-sheet.md)

#### Latihan Amali
```bash
# Quick installation check
azd version

# Deploy your first application
azd init --template todo-nodejs-mongo .
azd up
```

**💡 Hasil Bab**: Berjaya menggunakan aplikasi web ringkas ke Azure menggunakan AZD

**✅ Pengesahan Kejayaan:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd init --template todo-nodejs-mongo  # Initializes project
azd up                  # Deploys to Azure
azd show                # Displays running app URL
# Application opens in browser and works
azd down --force --purge  # Cleans up resources
```

**📊 Masa yang Diperuntukkan:** 30-45 minit  
**📈 Tahap Kemahiran Selepas Bab:** Boleh menggunakan aplikasi asas secara kendiri

---

### 🤖 Bab 2: Pembangunan Berteraskan AI (Disyorkan untuk Pembangun AI)
**Prasyarat**: Bab 1 telah selesai  
**Tempoh**: 1-2 jam  
**Kerumitan**: ⭐⭐

#### Perkara yang Akan Dipelajari
- Integrasi Microsoft Foundry dengan AZD
- Menggunakan aplikasi berkuasa AI
- Memahami konfigurasi perkhidmatan AI

#### Sumber Pembelajaran
- **🎯 Mulakan Di Sini**: [Integrasi Microsoft Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 Ejen AI**: [Panduan Ejen AI](docs/chapter-02-ai-development/agents.md) - Gunakan ejen pintar dengan AZD
- **📖 Corak**: [Penggunaan Model AI](docs/chapter-02-ai-development/ai-model-deployment.md) - Gunakan dan urus model AI
- **🛠️ Bengkel**: [Makmal Bengkel AI](docs/chapter-02-ai-development/ai-workshop-lab.md) - Sediakan penyelesaian AI anda untuk AZD
- **🎥 Panduan Interaktif**: [Bahan Bengkel](workshop/README.md) - Pembelajaran berasaskan pelayar dengan MkDocs * Persekitaran DevContainer
- **📋 Templat**: [Templat Microsoft Foundry](#featured-microsoft-foundry-templates)
- **📝 Contoh**: [Contoh Penggunaan AZD](examples/README.md)

#### Latihan Amali
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Hasil Bab**: Gunakan dan konfigurasikan aplikasi sembang berkuasa AI dengan keupayaan RAG

**✅ Pengesahan Kejayaan:**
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

**📊 Masa yang Diperuntukkan:** 1-2 jam  
**📈 Tahap Kemahiran Selepas Bab:** Boleh menggunakan aplikasi pembelajaran AI dan mengenal pasti keperluan tambahan untuk kesediaan produksi
**💰 Kesedaran Kos:** Fahami kos pembangunan $80-150/sebulan, kos produksi $300-3500/sebulan

#### 💰 Pertimbangan Kos untuk Penggunaan AI

**Persekitaran Pembangunan (Anggaran $80-150/sebulan):**
- Model Microsoft Foundry (Bayar mengikut penggunaan): $0-50/sebulan (berdasarkan penggunaan token)
- AI Search (Peringkat Asas): $75/sebulan
- Container Apps (Penggunaan): $0-20/sebulan
- Storan (Standard): $1-5/sebulan

**Persekitaran Produksi (Anggaran $300-3,500+/sebulan):**
- Model Microsoft Foundry (PTU untuk prestasi yang konsisten): $3,000+/sebulan ATAU bayar mengikut penggunaan dengan volum tinggi
- AI Search (Peringkat Standard): $250/sebulan
- Container Apps (Khusus): $50-100/sebulan
- Application Insights: $5-50/sebulan
- Storan (Premium): $10-50/sebulan

**💡 Petua Pengoptimuman Kos:**
- Semak harga inferens model dan kredit khusus akaun; Azure OpenAI tidak menyediakan elaun percuma bulanan sejagat sebanyak 50,000 token
- Jalankan `azd down` untuk memadam sumber apabila tidak lagi diperlukan, selepas menyemak persekitaran yang dipilih
- Mulakan dengan pengebilan berasaskan penggunaan, kemudian naik taraf kepada PTU untuk produksi sahaja
- Gunakan `azd provision --preview` untuk memeriksa infrastruktur yang dirancang, kemudian anggarkan harga sumber yang terhasil menggunakan Azure Pricing Calculator
- Aktifkan penskalaan automatik: bayar hanya untuk penggunaan sebenar

**Pemantauan Kos:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Bab 3: Konfigurasi & Pengesahan
**Prasyarat**: Bab 1 telah selesai  
**Tempoh**: 45-60 minit  
**Kerumitan**: ⭐⭐

#### Perkara yang Akan Dipelajari
- Konfigurasi dan pengurusan persekitaran
- Amalan terbaik pengesahan dan keselamatan
- Penamaan dan penyusunan sumber

#### Sumber Pembelajaran
- **📖 Konfigurasi**: [Panduan Konfigurasi](docs/chapter-03-configuration/configuration.md) - Persediaan persekitaran
- **🔐 Keselamatan**: [Corak pengesahan dan identiti terurus](docs/chapter-03-configuration/authsecurity.md) - Corak pengesahan
- **📝 Contoh**: [Contoh Aplikasi Pangkalan Data](examples/database-app/README.md) - Contoh Pangkalan Data AZD

#### Latihan Amali
- Konfigurasikan berbilang persekitaran (dev, staging, prod)
- Sediakan pengesahan identiti terurus
- Laksanakan konfigurasi khusus persekitaran

**💡 Hasil Bab**: Urus berbilang persekitaran dengan pengesahan dan keselamatan yang sewajarnya

---

### 🏗️ Bab 4: Infrastruktur sebagai Kod & Penggunaan
**Prasyarat**: Bab 1-3 telah selesai  
**Tempoh**: 1-1.5 jam  
**Kerumitan**: ⭐⭐⭐

#### Perkara yang Akan Dipelajari
- Corak penggunaan lanjutan
- Infrastruktur sebagai Kod dengan Bicep
- Strategi peruntukan sumber

#### Sumber Pembelajaran
- **📖 Penggunaan**: [Panduan Penggunaan](docs/chapter-04-infrastructure/deployment-guide.md) - Aliran kerja lengkap
- **🏗️ Peruntukan**: [Memperuntukkan Sumber](docs/chapter-04-infrastructure/provisioning.md) - Pengurusan sumber Azure
- **📝 Contoh**: [Contoh Container App](../../examples/container-app) - Penggunaan berasaskan kontena

#### Latihan Amali
- Cipta templat Bicep tersuai
- Gunakan aplikasi berbilang perkhidmatan
- Laksanakan strategi penggunaan blue-green

**💡 Hasil Bab**: Gunakan aplikasi berbilang perkhidmatan yang kompleks menggunakan templat infrastruktur tersuai

---

### 🎯 Bab 5: Penyelesaian AI Berbilang Ejen (Lanjutan)
**Prasyarat**: Bab 1-2 telah selesai  
**Tempoh**: 2-3 jam  
**Kerumitan**: ⭐⭐⭐⭐

#### Perkara yang Akan Dipelajari
- Corak seni bina berbilang ejen
- Orkestrasi dan penyelarasan ejen
- Penggunaan AI yang sedia untuk produksi

#### Sumber Pembelajaran
- **🤖 Reka Bentuk Pilihan**: [Retail Multi-Agent Solution](examples/retail-scenario.md) - Rangka tindakan seni bina, bukan aplikasi lengkap
- **🛠️ Templat ARM**: [Pakej Templat ARM](../../examples/retail-multiagent-arm-template) - Rangka infrastruktur; semak prasyarat dan komponen aplikasi yang tiada
- **📖 Seni bina**: [Corak penyelarasan berbilang ejen](docs/chapter-06-pre-deployment/coordination-patterns.md) - Corak

#### Latihan Praktikal
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Hasil Bab**: Fahami reka bentuk berbilang ejen dan kenal pasti kerja pelaksanaan, pengesahan dan operasi yang diperlukan selain rangka asas infrastruktur

---

### 🔍 Bab 6: Pengesahan & Perancangan Sebelum Penggunaan
**Prasyarat**: Bab 4 selesai  
**Tempoh**: 1 jam  
**Kerumitan**: ⭐⭐

#### Perkara yang Akan Dipelajari
- Perancangan kapasiti dan pengesahan sumber
- Strategi pemilihan SKU
- Semakan pra-penerbangan dan automasi

#### Sumber Pembelajaran
- **📊 Perancangan**: [Perancangan Kapasiti](docs/chapter-06-pre-deployment/capacity-planning.md) - Pengesahan sumber
- **💰 Pemilihan**: [Pemilihan SKU](docs/chapter-06-pre-deployment/sku-selection.md) - Pilihan yang menjimatkan kos
- **✅ Pengesahan**: [Semakan Pra-penerbangan](docs/chapter-06-pre-deployment/preflight-checks.md) - Skrip automatik

#### Latihan Praktikal
- Jalankan skrip pengesahan kapasiti
- Optimumkan pemilihan SKU untuk menjimatkan kos
- Laksanakan semakan automatik sebelum penggunaan

**💡 Hasil Bab**: Sahkan dan optimumkan penggunaan sebelum pelaksanaan

---

### 🚨 Bab 7: Penyelesaian Masalah & Penyahpepijatan
**Prasyarat**: Mana-mana bab penggunaan telah selesai  
**Tempoh**: 1-1.5 jam  
**Kerumitan**: ⭐⭐

#### Perkara yang Akan Dipelajari
- Pendekatan penyahpepijatan yang sistematik
- Masalah lazim dan penyelesaiannya
- Penyelesaian masalah khusus AI

#### Sumber Pembelajaran
- **🔧 Masalah Lazim**: [Masalah Lazim](docs/chapter-07-troubleshooting/common-issues.md) - Soalan lazim dan penyelesaian
- **🕵️ Penyahpepijatan**: [Panduan Penyahpepijatan](docs/chapter-07-troubleshooting/debugging.md) - Strategi langkah demi langkah
- **🤖 Masalah AI**: [Penyelesaian Masalah Khusus AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Masalah perkhidmatan AI

#### Latihan Praktikal
- Kenal pasti kegagalan penggunaan
- Selesaikan masalah pengesahan
- Nyahpepijat sambungan perkhidmatan AI

**💡 Hasil Bab**: Mendiagnosis dan menyelesaikan masalah penggunaan lazim secara kendiri

---

### 🏢 Bab 8: Corak Pengeluaran & Perusahaan
**Prasyarat**: Bab 1-4 selesai  
**Tempoh**: 2-3 jam  
**Kerumitan**: ⭐⭐⭐⭐

#### Perkara yang Akan Dipelajari
- Strategi penggunaan pengeluaran
- Corak keselamatan perusahaan
- Pemantauan dan pengoptimuman kos

#### Sumber Pembelajaran
- **🏭 Pengeluaran**: [Amalan Terbaik AI untuk Pengeluaran](docs/chapter-08-production/production-ai-practices.md) - Corak perusahaan
- **📝 Contoh**: [Contoh Microservices](../../examples/microservices) - Seni bina kompleks
- **📊 Pemantauan**: [Penyepaduan Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Pemantauan

#### Latihan Praktikal
- Laksanakan corak keselamatan perusahaan
- Sediakan pemantauan menyeluruh
- Gunakan ke persekitaran pengeluaran dengan tadbir urus yang sewajarnya

**💡 Hasil Bab**: Gunakan aplikasi sedia perusahaan dengan keupayaan pengeluaran sepenuhnya

---

## 🎓 Gambaran Keseluruhan Bengkel: Pengalaman Pembelajaran Amali

> **⚠️ STATUS BENGKEL: Sedang Dibangunkan**  
> Bahan bengkel sedang dibangunkan dan diperhalus. Modul teras berfungsi, tetapi beberapa bahagian lanjutan belum lengkap. Kami sedang berusaha untuk melengkapkan semua kandungan. [Jejak kemajuan →](workshop/README.md)

### Bahan Bengkel Interaktif
**Pembelajaran amali menyeluruh dengan alat berasaskan pelayar dan latihan berpandu**

Bahan bengkel kami menyediakan pengalaman pembelajaran interaktif yang tersusun untuk melengkapi kurikulum berasaskan bab di atas. Bengkel ini direka untuk pembelajaran kendiri dan sesi yang dikendalikan pengajar.

#### 🛠️ Ciri Bengkel
- **Antara Muka Berasaskan Pelayar**: Bengkel lengkap berkuasa MkDocs dengan ciri carian, penyalinan dan tema
- **Penyepaduan GitHub Codespaces**: Persediaan persekitaran pembangunan dengan satu klik
- **Laluan Pembelajaran Tersusun**: Latihan berpandu 8 modul (Jumlah 3-4 jam)
- **Kaedah Berperingkat**: Pengenalan → Pemilihan → Pengesahan → Pembongkaran → Konfigurasi → Penyesuaian → Perobohan → Rumusan
- **Persekitaran DevContainer Interaktif**: Alat dan kebergantungan yang telah diprakonfigurasi

#### 📚 Struktur Modul Bengkel
Bengkel ini mengikuti **kaedah berperingkat 8 modul** yang membawa anda daripada penerokaan hingga penguasaan penggunaan:

| Modul | Topik | Perkara yang Akan Dilakukan | Tempoh |
|--------|-------|----------------|----------|
| **0. Pengenalan** | Gambaran Keseluruhan Bengkel | Fahami objektif pembelajaran, prasyarat dan struktur bengkel | 15 min |
| **1. Pemilihan** | Penerokaan Templat | Terokai templat AZD dan pilih templat AI yang sesuai untuk senario anda | 20 min |
| **2. Pengesahan** | Gunakan & Sahkan | Gunakan templat dengan `azd up` dan sahkan infrastruktur berfungsi | 30 min |
| **3. Pembongkaran** | Fahami Struktur | Gunakan GitHub Copilot untuk meneroka seni bina templat, fail Bicep dan penyusunan kod | 30 min |
| **4. Konfigurasi** | Penerokaan Mendalam azure.yaml | Kuasai `azure.yaml` konfigurasi, cangkuk kitar hayat dan pemboleh ubah persekitaran | 30 min |
| **5. Penyesuaian** | Jadikan Milik Anda | Dayakan AI Search, pengesanan dan penilaian, serta sesuaikan untuk senario anda | 45 min |
| **6. Perobohan** | Pembersihan | Nyahperuntukkan sumber dengan selamat menggunakan `azd down --purge` | 15 min |
| **7. Rumusan** | Langkah Seterusnya | Semak pencapaian dan konsep utama, serta teruskan perjalanan pembelajaran anda | 15 min |

**Aliran Bengkel:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Bermula dengan Bengkel
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Hasil Pembelajaran Bengkel
Selepas melengkapkan bengkel, peserta akan dapat:
- **Gunakan Aplikasi AI untuk Pengeluaran**: Gunakan AZD dengan perkhidmatan Microsoft Foundry
- **Kuasai Seni B bina Berbilang Ejen**: Laksanakan penyelesaian ejen AI yang diselaraskan
- **Laksanakan Amalan Terbaik Keselamatan**: Konfigurasikan pengesahan dan kawalan akses
- **Optimumkan untuk Skala**: Reka penggunaan yang menjimatkan kos dan berprestasi tinggi
- **Selesaikan Masalah Penggunaan**: Selesaikan masalah lazim secara kendiri

#### 📖 Sumber Bengkel
- **🎥 Panduan Interaktif**: [Bahan Bengkel](workshop/README.md) - Persekitaran pembelajaran berasaskan pelayar
- **📋 Arahan Mengikut Modul**:
  - [0. Pengenalan](workshop/docs/instructions/0-Introduction.md) - Gambaran keseluruhan dan objektif bengkel
  - [1. Pemilihan](workshop/docs/instructions/1-Select-AI-Template.md) - Cari dan pilih templat AI
  - [2. Pengesahan](workshop/docs/instructions/2-Validate-AI-Template.md) - Gunakan dan sahkan templat
  - [3. Pembongkaran](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Terokai seni bina templat
  - [4. Konfigurasi](workshop/docs/instructions/4-Configure-AI-Template.md) - Kuasai azure.yaml
  - [5. Penyesuaian](workshop/docs/instructions/5-Customize-AI-Template.md) - Sesuaikan untuk senario anda
  - [6. Perobohan](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Bersihkan sumber
  - [7. Rumusan](workshop/docs/instructions/7-Wrap-up.md) - Semakan dan langkah seterusnya
- **🛠️ Makmal Bengkel AI**: [Makmal Bengkel AI](docs/chapter-02-ai-development/ai-workshop-lab.md) - Latihan berfokuskan AI
- **💡 Mula Pantas**: [Panduan Persediaan Bengkel](workshop/README.md#browser-based-guide) - Konfigurasi persekitaran

**Sesuai untuk**: Latihan korporat, kursus universiti, pembelajaran kendiri dan kem latihan pembangun.

---

## 📖 Penerokaan Mendalam: Keupayaan AZD

Selain asasnya, AZD menyediakan ciri hebat untuk penggunaan pengeluaran:

- **Penggunaan berasaskan templat** - Gunakan templat sedia bina untuk corak aplikasi lazim
- **Infrastruktur sebagai Kod** - Urus sumber Azure menggunakan Bicep atau Terraform  
- **Aliran kerja bersepadu** - Peruntukkan, gunakan dan pantau aplikasi dengan lancar
- **Mesra pembangun** - Dioptimumkan untuk produktiviti dan pengalaman pembangun

### **AZD + Microsoft Foundry: Pilihan Sempurna untuk Penggunaan AI**

**Mengapa AZD untuk Penyelesaian AI?** AZD menangani cabaran utama yang dihadapi pembangun AI:

- **Templat Sedia untuk AI** - Templat prakonfigurasi untuk Microsoft Foundry Models, Azure AI Services dan beban kerja ML
- **Penggunaan AI yang Selamat** - Corak keselamatan terbina dalam untuk perkhidmatan AI, kunci API dan titik akhir model  
- **Corak AI untuk Pengeluaran** - Amalan terbaik untuk penggunaan aplikasi AI yang boleh diskala dan menjimatkan kos
- **Aliran Kerja AI Hujung ke Hujung** - Daripada pembangunan model hingga penggunaan pengeluaran dengan pemantauan yang sewajarnya
- **Pengoptimuman Kos** - Strategi peruntukan sumber dan penskalaan pintar untuk beban kerja AI
- **Penyepaduan Microsoft Foundry** - Sambungan lancar ke katalog model dan titik akhir Microsoft Foundry

---

## 🎯 Pustaka Templat & Contoh

### Pilihan: Templat Microsoft Foundry
**Mulakan di sini jika anda menggunakan aplikasi AI!**

> **Nota:** Templat ini menunjukkan pelbagai corak AI. Ada yang merupakan Azure Samples luaran, manakala yang lain ialah pelaksanaan setempat.

| Templat | Bab | Kerumitan | Perkhidmatan | Jenis |
|----------|---------|------------|----------|------|
| [**Bermula dengan sembang AI**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Bab 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Luaran |
| [**Bermula dengan ejen AI**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Bab 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Luaran |
| [**Demo Azure Search + OpenAI**](https://github.com/Azure-Samples/azure-search-openai-demo) | Bab 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (lalai) + Storage | Luaran |
| [**Permulaan Pantas Aplikasi Sembang OpenAI**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Bab 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Luaran |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Bab 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Luaran |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Bab 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Luaran |
| [**Retail Multi-Agent Solution**](examples/retail-scenario.md) | Bab 5 | ⭐⭐⭐⭐ | Seni bina yang dicadangkan dan rangka infrastruktur; pelaksanaan aplikasi diperlukan | **Rangka tindakan setempat** |

### Pilihan: Senario Pembelajaran Lengkap
**Templat aplikasi sedia pengeluaran yang dipetakan kepada bab pembelajaran**

| Templat | Bab Pembelajaran | Kerumitan | Pembelajaran Utama |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Bab 2 | ⭐ | Corak asas penggunaan AI |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Bab 2 | ⭐⭐ | Pelaksanaan RAG dengan Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Bab 2 | ⭐⭐ | Sembang berasaskan ejen dan ujian penilaian khusus sampel |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Bab 5 | ⭐⭐⭐ | Rangka kerja ejen dan panggilan fungsi |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Bab 8 | ⭐⭐⭐ | Orkestrasi AI perusahaan |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Bab 5 | ⭐⭐⭐⭐ | Seni bina berbilang ejen dengan ejen Pelanggan dan Inventori |

### Jenis Contoh Pembelajaran melalui Contoh

> **📌 Contoh Setempat berbanding Luaran:**  
> **Contoh Setempat** (dalam repo ini) = Periksa README contoh untuk mengetahui status pelaksanaan dan prasyarat
> **Contoh Luaran** (Azure Samples) = Klon daripada repositori yang dipautkan

#### Contoh Setempat (Sedia Digunakan)
- [**Retail Multi-Agent Solution**](examples/retail-scenario.md) - Rangka tindakan seni bina dengan rangka infrastruktur ARM
  - Peranan ejen Pelanggan dan Inventori yang dicadangkan
  - Pemantauan, penilaian dan kod aplikasi mesti dilaksanakan dan disahkan
  - Memperuntukkan sumber sahaja tidak menghasilkan aplikasi runcit yang berfungsi

#### Contoh Setempat - Aplikasi Kontena (Bab 2-5)
**Contoh penggunaan kontena menyeluruh dalam repositori ini:**
- [**Contoh Container App**](examples/container-app/README.md) - Panduan lengkap untuk penggunaan berkontena
  - [API Flask Ringkas](../../examples/container-app/simple-flask-api) - API REST asas dengan penskalaan kepada sifar
  - [Seni Bina Microservices](../../examples/container-app/microservices) - Sampel pembelajaran dua perkhidmatan; pengukuhan untuk pengeluaran memerlukan kerja tambahan
  - Corak penggunaan Mula Pantas, Pengeluaran dan Lanjutan
  - Panduan pemantauan, keselamatan dan pengoptimuman kos

#### Contoh Luaran - Aplikasi Ringkas (Bab 1-2)
**Klon repositori Azure Samples ini untuk bermula:**
- [Aplikasi Web Ringkas - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Corak penggunaan asas
- [Laman Web Statik - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Penggunaan kandungan statik
- [Aplikasi Kontena - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - Pengerahan API REST

#### Contoh Luaran - Integrasi Pangkalan Data (Bab 3-4)  
- [Aplikasi Pangkalan Data - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Corak sambungan pangkalan data
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Aliran kerja data tanpa pelayan

#### Contoh Luaran - Corak Lanjutan (Bab 4-8)
- [Perkhidmatan Mikro Java](https://github.com/Azure-Samples/java-microservices-aca-lab) - Seni bina berbilang perkhidmatan
- [Tugas Container Apps](https://github.com/Azure-Samples/container-apps-jobs) - Pemprosesan latar belakang  
- [Saluran Paip ML Perusahaan](https://github.com/Azure/mlops-v2) - Corak rujukan MLOps; bukan templat AZD sedia guna

### Koleksi Templat Luaran
- [**Galeri Templat AZD Rasmi**](https://azure.github.io/awesome-azd/) - Koleksi terpilih templat rasmi dan komuniti
- [**Templat Azure Developer CLI**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Dokumentasi templat Microsoft Learn
- [**Direktori Contoh**](examples/README.md) - Contoh pembelajaran setempat dengan penerangan terperinci

---

## 📚 Sumber Pembelajaran & Rujukan

### Rujukan Pantas
- [**Helaian Ringkas Perintah**](resources/cheat-sheet.md) - Perintah azd penting yang disusun mengikut bab
- [**Glosari**](resources/glossary.md) - Istilah Azure dan azd  
- [**Soalan Lazim**](resources/faq.md) - Soalan lazim yang disusun mengikut bab pembelajaran
- [**Panduan Belajar**](resources/study-guide.md) - Latihan amali yang menyeluruh

### Bengkel Amali
- [**Makmal Bengkel AI**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Jadikan penyelesaian AI anda boleh dikerahkan dengan AZD (2-3 jam)
- [**Bengkel Interaktif**](workshop/README.md) - Latihan berpandu 8 modul menggunakan MkDocs dan GitHub Codespaces
  - Mengikuti: Pengenalan → Pemilihan → Pengesahan → Penguraian → Konfigurasi → Penyesuaian → Perobohan → Rumusan

### Sumber Pembelajaran Luaran
- [Dokumentasi Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Pusat Seni Bina Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Kalkulator Harga Azure](https://azure.microsoft.com/pricing/calculator/)
- [Status Azure](https://status.azure.com/)

### Kemahiran Ejen AI untuk Editor Anda
- [**Kemahiran Microsoft Azure di skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 kemahiran ejen terbuka untuk Azure AI, Foundry, pengerahan, diagnostik, pengoptimuman kos dan banyak lagi. Pasangkannya dalam GitHub Copilot, Cursor, Claude Code atau mana-mana ejen yang disokong:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Panduan Penyelesaian Masalah Pantas

**Masalah lazim yang dihadapi oleh pemula dan penyelesaian segera:**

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
<summary><strong>❌ "azd up" gagal di pertengahan proses</strong></summary>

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
<summary><strong>❌ "Resource already exists" atau konflik nama</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ Pengerahan templat mengambil masa terlalu lama</strong></summary>

**Tempoh menunggu biasa:**
- Aplikasi web ringkas: 5-10 minit
- Aplikasi dengan pangkalan data: 10-15 minit
- Aplikasi AI: 15-25 minit (Peruntukan OpenAI mengambil masa yang lama)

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
<summary><strong>❌ Tidak dapat mencari URL aplikasi yang dikerahkan</strong></summary>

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

### 📚 Sumber Penyelesaian Masalah Penuh

- **Panduan Isu Lazim:** [Penyelesaian Terperinci](docs/chapter-07-troubleshooting/common-issues.md)
- **Isu Khusus AI:** [Penyelesaian Masalah AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Panduan Penyahpepijatan:** [Penyahpepijatan Langkah demi Langkah](docs/chapter-07-troubleshooting/debugging.md)
- **Dapatkan Bantuan:** [Discord Azure](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Tamat Kursus & Pensijilan

### Penjejakan Kemajuan
Jejaki kemajuan pembelajaran anda bagi setiap bab:

- [ ] **Bab 1**: Asas & Mula Pantas ✅
- [ ] **Bab 2**: Pembangunan Berteraskan AI ✅  
- [ ] **Bab 3**: Konfigurasi & Pengesahan ✅
- [ ] **Bab 4**: Infrastruktur sebagai Kod & Pengerahan ✅
- [ ] **Bab 5**: Penyelesaian AI Berbilang Ejen ✅
- [ ] **Bab 6**: Pengesahan & Perancangan Sebelum Pengerahan ✅
- [ ] **Bab 7**: Penyelesaian Masalah & Penyahpepijatan ✅
- [ ] **Bab 8**: Corak Pengeluaran & Perusahaan ✅

### Pengesahan Pembelajaran
Selepas melengkapkan setiap bab, sahkan pengetahuan anda dengan:
1. **Latihan Amali**: Lengkapkan pengerahan amali bab tersebut
2. **Semakan Pengetahuan**: Semak bahagian Soalan Lazim untuk bab anda
3. **Perbincangan Komuniti**: Kongsi pengalaman anda di Discord Azure
4. **Bab Seterusnya**: Beralih ke tahap kerumitan seterusnya

### Manfaat Menamatkan Kursus
Selepas melengkapkan semua bab, anda akan memperoleh:
- **Pengalaman Pengeluaran**: Mengerahkan aplikasi AI sebenar ke Azure
- **Kemahiran Profesional**: Keupayaan pengerahan yang sedia untuk perusahaan  
- **Pengiktirafan Komuniti**: Menjadi ahli aktif komuniti pembangun Azure
- **Kemajuan Kerjaya**: Kepakaran AZD dan pengerahan AI yang mendapat permintaan tinggi

---

## 🤝 Komuniti & Sokongan

### Dapatkan Bantuan & Sokongan
- **Isu Teknikal**: [Laporkan pepijat dan minta ciri baharu](https://github.com/microsoft/azd-for-beginners/issues)
- **Soalan Pembelajaran**: [Komuniti Discord Microsoft Azure](https://discord.gg/microsoft-azure) dan [![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Bantuan Khusus AI**: Sertai [![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Dokumentasi**: [Dokumentasi rasmi Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Pandangan Komuniti daripada Discord Microsoft Foundry

**Topik yang dibincangkan oleh komuniti:**
- Pengerahan berbilang perkhidmatan, pengurusan kelayakan dan kesediaan pengeluaran
- Templat khusus AI, panduan penyelesaian masalah dan amalan terbaik

**Sertai komuniti kami untuk:**
- Kongsi pengalaman AZD + AI anda dan dapatkan bantuan
- Dapatkan pratonton awal templat AI baharu
- Sumbangkan kepada amalan terbaik pengerahan AI
- Pengaruhi pembangunan ciri AI + AZD pada masa hadapan

### Menyumbang kepada Kursus
Kami mengalu-alukan sumbangan! Sila baca [Panduan Sumbangan](CONTRIBUTING.md) kami untuk mengetahui butirannya tentang:
- **Penambahbaikan Kandungan**: Perbaik bab dan contoh sedia ada
- **Contoh Baharu**: Tambahkan senario dan templat dunia sebenar  
- **Terjemahan**: Bantu mengekalkan sokongan berbilang bahasa
- **Laporan Pepijat**: Tingkatkan ketepatan dan kejelasan
- **Piawaian Komuniti**: Patuhi garis panduan komuniti inklusif kami

---

## 📄 Maklumat Kursus

### Lesen
Projek ini dilesenkan di bawah Lesen MIT - lihat fail [LICENSE](../../LICENSE) untuk mendapatkan butirannya.

### Sumber Pembelajaran Microsoft Berkaitan

Pasukan kami menghasilkan kursus pembelajaran menyeluruh yang lain:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j untuk Pemula](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js untuk Pemula](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain untuk Pemula](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Ejen
[![AZD untuk Pemula](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI untuk Pemula](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP untuk Pemula](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Ejen AI untuk Pemula](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Siri AI Generatif
[![AI Generatif untuk Pemula](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI Generatif (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![AI Generatif (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![AI Generatif (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Pembelajaran Teras
[![ML untuk Pemula](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Sains Data untuk Pemula](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI untuk Pemula](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Keselamatan Siber untuk Pemula](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Pembangunan Web untuk Pemula](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT untuk Pemula](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Pembangunan XR untuk Pemula](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Siri Copilot
[![Copilot untuk Pengaturcaraan Berpasangan AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot untuk C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Pengembaraan Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Navigasi Kursus

**🚀 Bersedia untuk Mula Belajar?**

**Pemula**: Mulakan dengan [Bab 1: Asas & Mula Pantas](#-chapter-1-foundation--quick-start)  
**Pembangun AI**: Terus ke [Bab 2: Pembangunan Berteraskan AI](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Pembangun Berpengalaman**: Mulakan dengan [Bab 3: Konfigurasi & Pengesahan](#️-chapter-3-configuration--authentication)

**Langkah Seterusnya**: [Mulakan Bab 1 - Asas AZD](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->