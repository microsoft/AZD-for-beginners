# AZD untuk Pemula: Perjalanan Pembelajaran Berstruktur

![AZD-untuk-pemula](../../translated_images/ms/azdbeginners.5527441dd9f74068.webp) 

[![Pengikut GitHub](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![Fork GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![Bintang GitHub](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Discord Azure](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Terjemahan Automatik (Sentiasa Terkini)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arab](../ar/README.md) | [Benggali](../bn/README.md) | [Bulgaria](../bg/README.md) | [Burma (Myanmar)](../my/README.md) | [Cina (Ringkas)](../zh-CN/README.md) | [Cina (Tradisional, Hong Kong)](../zh-HK/README.md) | [Cina (Tradisional, Macau)](../zh-MO/README.md) | [Cina (Tradisional, Taiwan)](../zh-TW/README.md) | [Croatia](../hr/README.md) | [Czech](../cs/README.md) | [Denmark](../da/README.md) | [Belanda](../nl/README.md) | [Estonia](../et/README.md) | [Finland](../fi/README.md) | [Perancis](../fr/README.md) | [Jerman](../de/README.md) | [Yunani](../el/README.md) | [Ibrani](../he/README.md) | [Hindi](../hi/README.md) | [Hungary](../hu/README.md) | [Indonesia](../id/README.md) | [Itali](../it/README.md) | [Jepun](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korea](../ko/README.md) | [Lithuania](../lt/README.md) | [Melayu](./README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepal](../ne/README.md) | [Pidgin Nigeria](../pcm/README.md) | [Norway](../no/README.md) | [Parsi (Farsi)](../fa/README.md) | [Poland](../pl/README.md) | [Portugis (Brazil)](../pt-BR/README.md) | [Portugis (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romania](../ro/README.md) | [Rusia](../ru/README.md) | [Serbia (Siril)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenia](../sl/README.md) | [Sepanyol](../es/README.md) | [Swahili](../sw/README.md) | [Sweden](../sv/README.md) | [Tagalog (Filipina)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turki](../tr/README.md) | [Ukraine](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnam](../vi/README.md)

> **Lebih suka mengklon secara setempat?**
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
> Ini menyediakan semua yang anda perlukan untuk menamatkan kursus dengan muat turun yang jauh lebih pantas.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Perkara Baharu dalam azd Hari Ini

> **Garis dasar pengesahan sampel (2026-12-10):** Keluaran teras stabil terkini ialah
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> Keluaran ini mengubah penggantian persekitaran supaya tanda petik dan garis sendeng terbalik dikekalkan,
> serta baris baharu dalam parameter Bicep/Terraform. Saluran paip sedia ada patut dijalankan semula
> `azd pipeline config` dan menyemak perubahan yang dijana. Sokongan penyedia sambungan yang baharu
> `azd infra generate` kekal dalam **pratonton**.
> Lihat [rekod pengesahan sampel](examples/VALIDATION.md) untuk mengetahui perkara yang benar-benar
> telah disemak; semakan keluaran bukan bukti bahawa penggunaan awan berjaya.

### Maksud semakan sampel bulan Disember untuk pembelajaran anda

Mulakan dengan [empat sampel aplikasi setempat](examples/README.md), yang mempunyai
bukti pengesahan berasaskan Azure yang bertarikh. Panggilan inventori runcit dan penyematan
juga lulus, tetapi penggunaan runcit berbilang rantau yang lengkap masih disekat;
kontenanya hanyalah pemegang tempat, bukannya aplikasi berbilang ejen yang berfungsi.

Imej bekas pembangunan Bookworm yang lengkap [bekas pembangunan](docs/chapter-01-foundation/dev-containers.md)
berjaya dibina. Proses selepas penciptaan lalai mengalami kegagalan TLS PyPI awam pada rangkaian pengesahan;
cermin yang mengesahkan sijil secara jelas berjaya menyelesaikan persediaan. Daripada sepuluh repositori
luaran yang dipinkan, 11 daripada 20 semakan ujian binaan komponen/selesai dan sembilan
masih disekat. Keputusan ini tidak mengesahkan penggunaan Azure luaran.
Gunakan [panduan pembelajaran](resources/study-guide.md) untuk laluan latihan dan
[rekod pengesahan](examples/VALIDATION.md) untuk bukti dan batasan yang tepat.

> 📌 **Kemas kini GA Foundry (2026-11-09):** Himpunan **`microsoft.foundry` 1.0 kini tersedia secara umum**, yang diumumkan pada [5 November 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Gunakan **`azd >= 1.37.0`** dan pasangkannya dengan `azd ext install microsoft.foundry`. Ikuti [panduan langkah demi langkah ejen terhos](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) untuk persediaan, ujian setempat dan penggunaan. Kemas kini ini berdasarkan panduan yang diterbitkan, bukannya penggunaan Azure secara langsung; status GA himpunan ini tidak menjadikan setiap ciri pilihan, sambungan atau SDK tersedia secara umum.

Azure Developer CLI menyokong pelbagai jenis aplikasi, termasuk aplikasi web, API dan ejen AI, melalui hos, templat dan sambungan yang disokong.

Maksudnya untuk anda:

- **Himpunan GA untuk pembangunan Foundry.** `microsoft.foundry` memasang tujuh sambungan teras, termasuk ejen, projek dan Agent Inspector. Kod ejen dan tetapan penggunaan kekal bersama dalam `azure.yaml`.
- **Uji secara setempat, kemudian gunakan kod anda.** Gunakan `azd ai agent init --deploy-mode code`, `azd provision`, dan `azd ai agent run` untuk memeriksa permintaan dan respons setempat. Kemudian gunakan `azd deploy` untuk binaan jauh dalam Foundry, tanpa binaan bekas setempat.
- **Ukur kualiti secara berasingan.** Pasang **`azure.ai.evaluations`** untuk `azd ai eval generate`, `init`, dan `run start`; ia tidak disertakan dalam himpunan. Simpan set data dan rubrik yang telah disemak bersama kod anda. Projek lama patut mengikuti [panduan migrasi penilaian dan pengoptimuman](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Gunakan semula konfigurasi dalam CI/CD.** Selepas `azd up`yang berjaya, konfigurasikan saluran paip dengan `azd pipeline config`. Pasang himpunan pada pelaksana dan kekalkan tetapan pengesahan serta persekitaran yang dijana.
- **Asas harian yang lebih lancar.** Keluaran terkini menjadikan `azd init` idempoten (selamat untuk dijalankan semula), menjadikan `azd auth login` token lapuk dikosongkan secara automatik, dan menambahkan gesaan persediaan `azd tool` kali pertama yang mesra pengguna.
- **Aliran kerja teras tidak berubah.** Sama ada anda menggunakan aplikasi todo, mikropengkhidmatan atau penyelesaian AI berbilang ejen, arahannya tetap sama.

> **Nota untuk pengguna Aspire:** Microsoft kini merujuk produk ini hanya sebagai **Aspire** (dahulunya “.NET Aspire”). Sokongan Aspire dalam azd tidak berubah—hanya namanya dikemas kini.

Jika anda pernah menggunakan azd, sokongan AI ialah peluasan semula jadi—bukan alat berasingan atau laluan lanjutan. Jika anda baru bermula, anda akan mempelajari satu aliran kerja yang berfungsi untuk semua perkara.

---

## 🚀 Apakah Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** ialah alat baris perintah mesra pembangun yang memudahkan penggunaan aplikasi ke Azure. Daripada mencipta dan menyambungkan berpuluh-puluh sumber Azure secara manual, anda boleh menggunakan seluruh aplikasi dengan satu arahan.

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

Templat menyediakan aplikasi dan konfigurasi infrastruktur. Penggunaan yang berjaya tetap memerlukan perkhidmatan yang disokong,/model, kuota dan kebenaran yang mencukupi, input yang betul serta pengesahan aplikasi yang telah digunakan. `azd up` tidak secara automatik menjadikan templat selamat, mematuhi peraturan atau sedia untuk pengeluaran.

---

## ❓ Azure Developer CLI berbanding Azure CLI: Apakah Perbezaannya?

Inilah soalan paling lazim yang ditanya oleh pemula. Jawapan mudahnya:

| Ciri | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Tujuan** | Mengurus sumber Azure secara individu | Menggunakan aplikasi lengkap |
| **Pendekatan** | Berfokus pada infrastruktur | Berfokus pada aplikasi |
| **Contoh** | `az webapp create --name myapp...` | `azd up` |
| **Keluk Pembelajaran** | Perlu mengetahui perkhidmatan Azure | Cukup mengetahui aplikasi anda |
| **Paling Sesuai Untuk** | DevOps, Infrastruktur | Pembangun, Prototaip |

### Analogi Mudah

- **Azure CLI** ibarat memiliki semua alat untuk membina rumah - tukul, gergaji, paku. Anda boleh membina apa-apa sahaja, tetapi anda perlu tahu tentang pembinaan.
- **Azure Developer CLI** ibarat mengupah kontraktor - anda terangkan perkara yang diingini, dan mereka menguruskan pembinaannya.

### Bila Perlu Menggunakan Setiap Satu

| Situasi | Gunakan Ini |
|----------|----------|
| “Saya mahu menggunakan aplikasi web dengan cepat” | `azd up` |
| “Saya hanya perlu mencipta akaun storan” | `az storage account create` |
| “Saya sedang membina aplikasi AI yang lengkap” | `azd init --template azure-search-openai-demo` |
| “Saya perlu menyahpepijat sumber Azure tertentu” | `az resource show` |
| “Saya mahu menggunakan aplikasi ke persekitaran pengeluaran yang telah dikonfigurasikan” | Semak konfigurasi, akses, kos dan kawalan operasi sebelum `azd up --environment production` |

### Kedua-duanya Berfungsi Bersama!

AZD dan Azure CLI mempunyai pengesahan dan konfigurasi yang berasingan. Gunakan `azd auth login` untuk AZD, dan `az login` apabila cangkuk atau arahan diagnostik secara jelas memerlukan Azure CLI. Anda boleh menggunakan kedua-duanya:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Cari Templat dalam Awesome AZD

Jangan mulakan dari kosong! **Awesome AZD** ialah himpunan templat sedia guna daripada komuniti:

| Sumber | Penerangan |
|----------|-------------|
| 🔗 [**Galeri Awesome AZD**](https://azure.github.io/awesome-azd/) | Layari lebih 200 templat dengan penggunaan sekali klik |
| 🔗 [**Hantar Templat**](https://github.com/Azure/awesome-azd/issues) | Sumbangkan templat anda kepada komuniti |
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

Jika mana-mana semakan yang diperlukan gagal, selesaikan isu itu dahulu sebelum meneruskan langkah mula pantas.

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

Jika anda tidak pasti yang mana satu diperlukan, ikuti keseluruhan aliran persediaan dalam [Pemasangan & Persediaan](docs/chapter-01-foundation/installation.md#authentication-setup).

### Langkah 3: Sebarkan Aplikasi Pertama Anda

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Dijangka: HTTP 200 dengan `"status": "healthy"`. Mesej penyebaran selesai
sahaja bukan bukti bahawa aplikasi berfungsi. Templat lama `todo-nodejs-mongo`
telah diarkibkan; gunakan sampel setempat yang diselenggarakan untuk permulaan pantas ini.

### Pembersihan (Jangan Lupa!)

```bash
# Review the resources before confirming their removal
azd down
```

Jalankan pembersihan daripada direktori sampel yang dipilih dan semak persekitaran serta kumpulan sumber yang tepat
sebelum mengesahkan. Sahkan penyingkiran dalam Azure; penghantaran permintaan
pemadaman tidak bermakna pemadaman telah selesai. Sumber Foundry yang digunakan semula dan ARM runcit
memerlukan semakan pembersihan [tersendiri](examples/README.md#cleanup).
Simpan bukti kelayakan, pengecam sumber akaun peribadi/dan lambakan persekitaran
di luar komit, isu dan permintaan tarik.

---

## 📚 Cara Menggunakan Kursus Ini

Kursus ini direka untuk **pembelajaran berperingkat** - mulakan pada tahap yang anda selesa dan tingkatkan kemahiran secara beransur-ansur:

| Pengalaman Anda | Mulakan Di Sini |
|-----------------|------------|
| **Baharu sepenuhnya kepada Azure** | [Bab 1: Asas](#-chapter-1-foundation--quick-start) |
| **Kenal Azure, baharu kepada AZD** | [Bab 1: Asas](#-chapter-1-foundation--quick-start) |
| **Ingin menyebarkan aplikasi AI** | [Bab 2: Pembangunan yang Mengutamakan AI](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Ingin latihan amali** | [🎓 Bengkel Interaktif](workshop/README.md) - makmal berpandu selama 3-4 jam |
| **Perlukan corak pengeluaran** | [Bab 8: Pengeluaran & Perusahaan](#-chapter-8-production--enterprise-patterns) |

### Persediaan Pantas

1. **Fork Repositori Ini**: [![fork GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Klonkannya**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Dapatkan Bantuan**: [Komuniti Discord Azure](https://discord.com/invite/ByRwuEEgH4)

> **Lebih Suka Mengklon Secara Setempat?**

> Repositori ini mengandungi lebih daripada 50 terjemahan bahasa, yang meningkatkan saiz muat turun dengan ketara. Untuk mengklon tanpa terjemahan, gunakan sparse checkout:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Ini memberikan semua yang anda perlukan untuk melengkapkan kursus dengan muat turun yang jauh lebih pantas.


## Gambaran Keseluruhan Kursus

Kuasai Azure Developer CLI (azd) melalui bab berstruktur yang direka untuk pembelajaran berperingkat. **Fokus khusus pada penyebaran aplikasi AI dengan penyepaduan Microsoft Foundry.**

### Mengapa Kursus Ini Penting untuk Pembangun Moden

Pembangun yang menyebarkan beban kerja AI lazimnya memerlukan panduan tentang:
- Seni bina AI berbilang perkhidmatan yang kompleks
- Amalan terbaik penyebaran AI untuk pengeluaran  
- Penyepaduan dan konfigurasi perkhidmatan Azure AI
- Pengoptimuman kos untuk beban kerja AI
- Penyelesaian masalah penyebaran khusus AI

### Objektif Pembelajaran

Dengan melengkapkan kursus berstruktur ini, anda akan dapat:
- **Menguasai Asas AZD**: Konsep teras, pemasangan dan konfigurasi
- **Menyebarkan Aplikasi AI**: Menggunakan AZD dengan perkhidmatan Microsoft Foundry
- **Melaksanakan Infrastruktur sebagai Kod**: Mengurus sumber Azure dengan templat Bicep
- **Menyelesaikan Masalah Penyebaran**: Menyelesaikan isu lazim dan menyahpepijat masalah
- **Mengoptimumkan untuk Pengeluaran**: Keselamatan, penskalaan, pemantauan dan pengurusan kos
- **Membina Penyelesaian Berbilang Ejen**: Menyebarkan seni bina AI yang kompleks

## Sebelum Bermula: Akaun, Akses dan Andaian

Sebelum memulakan Bab 1, pastikan perkara berikut telah tersedia. Langkah pemasangan dalam panduan ini mengandaikan asas ini telah disediakan.

- **Langganan Azure**: Anda boleh menggunakan langganan sedia ada daripada tempat kerja atau akaun sendiri, atau membuat [percubaan percuma](https://aka.ms/azurefreetrial) untuk bermula.
- **Kebenaran untuk mencipta sumber Azure**: Bagi kebanyakan latihan, anda hendaklah mempunyai sekurang-kurangnya akses **Penyumbang** pada langganan atau kumpulan sumber sasaran. Sesetengah bab juga mungkin mengandaikan bahawa anda boleh mencipta kumpulan sumber, identiti terurus dan tugasan RBAC.
- [**Akaun GitHub**](https://github.com): Ini berguna untuk memfork repositori, menjejaki perubahan sendiri dan menggunakan GitHub Codespaces untuk bengkel.
- **Prasyarat masa jalan templat**: Sesetengah templat memerlukan alatan setempat seperti Node.js, Python, Java atau Docker. Jalankan pengesah persediaan sebelum bermula supaya alatan yang tiada dapat dikenal pasti lebih awal.
- **Asas penggunaan terminal**: Anda tidak perlu menjadi pakar, tetapi anda harus selesa menjalankan arahan seperti `git clone`, `azd auth login`dan `azd up`.

> **Bekerja dalam langganan perusahaan?**
> Jika persekitaran Azure anda diurus oleh pentadbir, sahkan lebih awal bahawa anda boleh menyebarkan sumber dalam langganan atau kumpulan sumber yang ingin digunakan. Jika tidak, minta langganan kotak pasir atau akses Penyumbang sebelum bermula.

> **Baharu kepada Azure?**
> Mulakan dengan langganan percubaan Azure sendiri atau langganan bayar mengikut penggunaan di https://aka.ms/azurefreetrial supaya anda boleh melengkapkan latihan dari awal hingga akhir tanpa menunggu kelulusan peringkat penyewa.

## 🗺️ Peta Kursus: Navigasi Pantas Mengikut Bab

Setiap bab mempunyai README khusus yang mengandungi objektif pembelajaran, panduan mula pantas dan latihan:

| Bab | Topik | Pelajaran | Tempoh | Kerumitan |
|---------|-------|---------|----------|------------|
| **[Bab 1: Asas](docs/chapter-01-foundation/README.md)** | Bermula | [Asas AZD](docs/chapter-01-foundation/azd-basics.md) &#124; [Pemasangan](docs/chapter-01-foundation/installation.md) &#124; [Projek Pertama](docs/chapter-01-foundation/first-project.md) | 30-45 minit | ⭐ |
| **[Bab 2: Pembangunan AI](docs/chapter-02-ai-development/README.md)** | Aplikasi yang Mengutamakan AI | [Penyepaduan Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [Ejen AI](docs/chapter-02-ai-development/agents.md) &#124; [Penyebaran Model](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Bengkel](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1-2 jam | ⭐⭐ |
| **[Bab 3: Konfigurasi](docs/chapter-03-configuration/README.md)** | Pengesahan & Keselamatan | [Konfigurasi](docs/chapter-03-configuration/configuration.md) &#124; [Pengesahan & Keselamatan](docs/chapter-03-configuration/authsecurity.md) | 45-60 minit | ⭐⭐ |
| **[Bab 4: Infrastruktur](docs/chapter-04-infrastructure/README.md)** | IaC & Penyebaran | [Panduan Penyebaran](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Peruntukan](docs/chapter-04-infrastructure/provisioning.md) | 1-1.5 jam | ⭐⭐⭐ |
| **[Bab 5: Berbilang Ejen](docs/chapter-05-multi-agent/README.md)** | Penyelesaian Ejen AI | [Senario Runcit](examples/retail-scenario.md) &#124; [Corak Penyelarasan](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2-3 jam | ⭐⭐⭐⭐ |
| **[Bab 6: Pra-Penyebaran](docs/chapter-06-pre-deployment/README.md)** | Perancangan & Pengesahan | [Semakan Prajalankan](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Perancangan Kapasiti](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [Pemilihan SKU](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 jam | ⭐⭐ |
| **[Bab 7: Penyelesaian Masalah](docs/chapter-07-troubleshooting/README.md)** | Nyahpepijat & Baiki | [Isu Lazim](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Penyahpepijatan](docs/chapter-07-troubleshooting/debugging.md) &#124; [Isu AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1-1.5 jam | ⭐⭐ |
| **[Bab 8: Pengeluaran](docs/chapter-08-production/README.md)** | Corak Perusahaan | [Amalan Pengeluaran](docs/chapter-08-production/production-ai-practices.md) | 2-3 jam | ⭐⭐⭐⭐ |
| **[🎓 Bengkel](workshop/README.md)** | Makmal Amali | [Pengenalan](workshop/docs/instructions/0-Introduction.md) &#124; [Pemilihan](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Pengesahan](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Pembongkaran](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Konfigurasi](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Penyesuaian](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Penyahgunaan](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Rumusan](workshop/docs/instructions/7-Wrap-up.md) | 3-4 jam | ⭐⭐ |

**Jumlah Tempoh Kursus:** ~10-14 jam | **Perkembangan Kemahiran:** Pemula → Bersedia untuk Pengeluaran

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
- Penyebaran pertama anda yang berjaya

#### Sumber Pembelajaran
- **🎯 Mulakan Di Sini**: [Apakah itu Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Teori**: [Asas AZD](docs/chapter-01-foundation/azd-basics.md) - Konsep teras dan istilah
- **⚙Persediaan**: [Pemasangan & Persediaan](docs/chapter-01-foundation/installation.md) - Panduan khusus platform
- **🛠Amali**: [Projek Pertama Anda](docs/chapter-01-foundation/first-project.md) - Tutorial langkah demi langkah
- **📋 Rujukan Pantas**: [Ringkasan Arahan](resources/cheat-sheet.md)

#### Latihan Amali
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Hasil Bab**: Berjaya menyebarkan aplikasi web ringkas ke Azure menggunakan AZD

**✅ Pengesahan Kejayaan:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Masa Diperlukan:** 30-45 minit  
**📈 Tahap Kemahiran Selepas Ini:** Boleh menyebarkan aplikasi asas secara kendiri

---

### 🤖 Bab 2: Pembangunan yang Mengutamakan AI (Disyorkan untuk Pembangun AI)
**Prasyarat**: Bab 1 telah selesai  
**Tempoh**: 1-2 jam  
**Kerumitan**: ⭐⭐

#### Perkara yang Akan Dipelajari
- Penyepaduan Microsoft Foundry dengan AZD
- Menyebarkan aplikasi berkuasa AI
- Memahami konfigurasi perkhidmatan AI

#### Sumber Pembelajaran
- **🎯 Mulakan Di Sini**: [Penyepaduan Microsoft Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 Ejen AI**: [Panduan Ejen AI](docs/chapter-02-ai-development/agents.md) - Sebarkan ejen pintar dengan AZD
- **📖 Corak**: [Penyebaran Model AI](docs/chapter-02-ai-development/ai-model-deployment.md) - Sebarkan dan urus model AI
- **🛠Bengkel**: [Makmal Bengkel AI](docs/chapter-02-ai-development/ai-workshop-lab.md) - Jadikan penyelesaian AI anda sedia untuk AZD
- **🎥 Panduan Interaktif**: [Bahan Bengkel](workshop/README.md) - Pembelajaran berasaskan pelayar dengan MkDocs * Persekitaran DevContainer
- **📋 Templat**: [Templat Microsoft Foundry](#featured-microsoft-foundry-templates)
- **📝 Contoh**: [Contoh Penyebaran AZD](examples/README.md)

#### Latihan Amali
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Hasil Bab**: Sebarkan dan konfigurasikan aplikasi sembang berkuasa AI dengan keupayaan RAG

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

**📊 Masa Diperlukan:** 1-2 jam  
**📈 Tahap Kemahiran Selepas Ini:** Boleh menyebarkan aplikasi pembelajaran AI dan mengenal pasti keperluan tambahan untuk kesediaan pengeluaran
**💰 Kesedaran Kos:** Fahami kos pembangunan bulanan sebanyak $80-150/sebulan, kos pengeluaran sebanyak $300-3500/sebulan

#### 💰 Pertimbangan Kos untuk Penyebaran AI

**Persekitaran Pembangunan (Anggaran $80-150/sebulan):**
- Model Microsoft Foundry (Bayar mengikut penggunaan): $0-50/sebulan (berdasarkan penggunaan token)
- Carian AI (Peringkat Asas): $75/sebulan
- Container Apps (Penggunaan): $0-20/sebulan
- Storan (Standard): $1-5/sebulan

**Persekitaran Pengeluaran (Anggaran $300-3,500+/sebulan):**
- Model Microsoft Foundry (PTU untuk prestasi yang konsisten): $3,000+/sebulan ATAU bayar mengikut penggunaan dengan volum tinggi
- Carian AI (Peringkat Standard): $250/sebulan
- Container Apps (Khusus): $50-100/sebulan
- Application Insights: $5-50/sebulan
- Storan (Premium): $10-50/sebulan

**💡 Petua Pengoptimuman Kos:**
- Semak harga inferens model dan kredit khusus akaun; Azure OpenAI tidak menyediakan elaun percuma bulanan sejagat sebanyak 50,000 token
- Jalankan `azd down` untuk memadam sumber apabila tidak lagi diperlukan, selepas menyemak persekitaran yang dipilih
- Mulakan dengan pengebilan berasaskan penggunaan, kemudian naik taraf kepada PTU hanya untuk pengeluaran
- Gunakan `azd provision --preview` untuk memeriksa infrastruktur yang dirancang, kemudian kira harga sumber yang terhasil menggunakan Azure Pricing Calculator
- Dayakan penskalaan automatik: bayar hanya untuk penggunaan sebenar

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
- Penamaan dan pengaturan sumber

#### Sumber Pembelajaran
- **📖 Konfigurasi**: [Panduan Konfigurasi](docs/chapter-03-configuration/configuration.md) - Persediaan persekitaran
- **🔐 Keselamatan**: [Corak pengesahan dan identiti terurus](docs/chapter-03-configuration/authsecurity.md) - Corak pengesahan
- **📝 Contoh**: [Contoh Aplikasi Pangkalan Data](examples/database-app/README.md) - Contoh Pangkalan Data AZD

#### Latihan Praktikal
- Konfigurasikan berbilang persekitaran (pembangunan, pementasan, produksi)
- Sediakan pengesahan identiti terurus
- Laksanakan konfigurasi khusus persekitaran

**💡 Hasil Bab**: Urus berbilang persekitaran dengan pengesahan dan keselamatan yang sewajarnya

---

### 🏗️ Bab 4: Infrastruktur sebagai Kod & Penggunaan
**Prasyarat**: Bab 1–3 telah diselesaikan  
**Tempoh**: 1–1.5 jam  
**Kerumitan**: ⭐⭐⭐

#### Perkara yang Akan Dipelajari
- Corak penggunaan lanjutan
- Infrastruktur sebagai Kod dengan Bicep
- Strategi penyediaan sumber

#### Sumber Pembelajaran
- **📖 Penggunaan**: [Panduan Penggunaan](docs/chapter-04-infrastructure/deployment-guide.md) - Aliran kerja lengkap
- **🏗️ Penyediaan**: [Menyediakan Sumber](docs/chapter-04-infrastructure/provisioning.md) - Pengurusan sumber Azure
- **📝 Contoh**: [Contoh Aplikasi Kontena](../../examples/container-app) - Penggunaan berasaskan kontena

#### Latihan Praktikal
- Cipta templat Bicep tersuai
- Gunakan aplikasi berbilang perkhidmatan
- Laksanakan strategi penggunaan biru-hijau

**💡 Hasil Bab**: Gunakan aplikasi kompleks berbilang perkhidmatan menggunakan templat infrastruktur tersuai

---

### 🎯 Bab 5: Penyelesaian AI Berbilang Ejen (Lanjutan)
**Prasyarat**: Bab 1–2 telah diselesaikan  
**Tempoh**: 2–3 jam  
**Kerumitan**: ⭐⭐⭐⭐

#### Perkara yang Akan Dipelajari
- Corak seni bina berbilang ejen
- Pengorkestrasian dan penyelarasan ejen
- Penggunaan AI sedia untuk produksi

#### Sumber Pembelajaran
- **🤖 Reka Bentuk Pilihan**: [Penyelesaian Berbilang Ejen Runcit](examples/retail-scenario.md) - Rangka tindakan seni bina, bukan aplikasi lengkap
- **🛠️ Templat ARM**: [Pakej Templat ARM](../../examples/retail-multiagent-arm-template) - Rangka asas infrastruktur; semak prasyarat dan komponen aplikasi yang tiada
- **📖 Seni Bina**: [Corak penyelarasan berbilang ejen](docs/chapter-06-pre-deployment/coordination-patterns.md) - Corak

#### Latihan Praktikal
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Hasil Bab**: Fahami reka bentuk berbilang ejen dan kenal pasti kerja pelaksanaan, pengesahan dan operasi yang diperlukan di luar rangka asas infrastruktur

---

### 🔍 Bab 6: Pengesahan & Perancangan Sebelum Penggunaan
**Prasyarat**: Bab 4 telah diselesaikan  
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
- Optimumkan pilihan SKU untuk mengurangkan kos
- Laksanakan semakan automatik sebelum penggunaan

**💡 Hasil Bab**: Sahkan dan optimumkan penggunaan sebelum pelaksanaan

---

### 🚨 Bab 7: Penyelesaian Masalah & Penyahpepijatan
**Prasyarat**: Mana-mana bab penggunaan telah diselesaikan  
**Tempoh**: 1–1.5 jam  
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

**💡 Hasil Bab**: Kenal pasti dan selesaikan masalah penggunaan lazim secara kendiri

---

### 🏢 Bab 8: Corak Produksi & Perusahaan
**Prasyarat**: Bab 1–4 telah diselesaikan  
**Tempoh**: 2–3 jam  
**Kerumitan**: ⭐⭐⭐⭐

#### Perkara yang Akan Dipelajari
- Strategi penggunaan produksi
- Corak keselamatan perusahaan
- Pemantauan dan pengoptimuman kos

#### Sumber Pembelajaran
- **🏭 Produksi**: [Amalan Terbaik AI Produksi](docs/chapter-08-production/production-ai-practices.md) - Corak perusahaan
- **📝 Contoh**: [Contoh Perkhidmatan Mikro](../../examples/microservices) - Seni bina kompleks
- **📊 Pemantauan**: [Penyepaduan Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Pemantauan

#### Latihan Praktikal
- Laksanakan corak keselamatan perusahaan
- Sediakan pemantauan menyeluruh
- Gunakan ke produksi dengan tadbir urus yang sewajarnya

**💡 Hasil Bab**: Gunakan aplikasi sedia untuk perusahaan dengan keupayaan produksi yang lengkap

---

## 🎓 Gambaran Keseluruhan Bengkel: Pengalaman Pembelajaran Amali

> **⚠️ STATUS BENGKEL: Sedang Dibangunkan**  
> Bahan bengkel sedang dibangunkan dan diperhalus. Modul teras berfungsi, tetapi beberapa bahagian lanjutan belum lengkap. Kami sedang berusaha untuk melengkapkan semua kandungan. [Jejaki kemajuan →](workshop/README.md)

### Bahan Bengkel Interaktif
**Pembelajaran amali menyeluruh dengan alatan berasaskan pelayar dan latihan berpandu**

Bahan bengkel kami menyediakan pengalaman pembelajaran interaktif yang tersusun sebagai pelengkap kepada kurikulum berasaskan bab di atas. Bengkel ini direka untuk pembelajaran kendiri mahupun sesi yang dikendalikan oleh pengajar.

#### 🛠️ Ciri-ciri Bengkel
- **Antara Muka Berasaskan Pelayar**: Bengkel lengkap berasaskan MkDocs dengan ciri carian, penyalinan dan tema
- **Penyepaduan GitHub Codespaces**: Persediaan persekitaran pembangunan dengan satu klik
- **Laluan Pembelajaran Berstruktur**: Latihan berpandu 8 modul (Jumlah 3–4 jam)
- **Metodologi Berperingkat**: Pengenalan → Pemilihan → Pengesahan → Penguraian → Konfigurasi → Penyesuaian → Pembersihan → Rumusan
- **Persekitaran DevContainer Interaktif**: Alatan dan kebergantungan yang telah diprakonfigurasikan

#### 📚 Struktur Modul Bengkel
Bengkel ini mengikuti **metodologi berperingkat 8 modul** yang membawa anda daripada penerokaan hingga mahir menggunakan:

| Modul | Topik | Perkara yang Akan Dilakukan | Tempoh |
|--------|-------|----------------|----------|
| **0. Pengenalan** | Gambaran Keseluruhan Bengkel | Fahami objektif pembelajaran, prasyarat dan struktur bengkel | 15 min |
| **1. Pemilihan** | Penemuan Templat | Terokai templat AZD dan pilih templat AI yang sesuai untuk senario anda | 20 min |
| **2. Pengesahan** | Gunakan & Sahkan | Gunakan templat dengan `azd up` dan sahkan bahawa infrastruktur berfungsi | 30 min |
| **3. Penguraian** | Fahami Struktur | Gunakan GitHub Copilot untuk meneroka seni bina templat, fail Bicep dan pengaturan kod | 30 min |
| **4. Konfigurasi** | Penerokaan Mendalam azure.yaml | Kuasai `azure.yaml` konfigurasi, cangkuk kitar hayat dan pemboleh ubah persekitaran | 30 min |
| **5. Penyesuaian** | Jadikannya Milik Anda | Dayakan AI Search, penjejakan dan penilaian, serta sesuaikan untuk senario anda | 45 min |
| **6. Pembersihan** | Bersihkan | Nyahperuntukkan sumber dengan selamat menggunakan `azd down --purge` | 15 min |
| **7. Rumusan** | Langkah Seterusnya | Semak pencapaian dan konsep utama, kemudian teruskan perjalanan pembelajaran anda | 15 min |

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
- **Gunakan Aplikasi AI Produksi**: Gunakan AZD dengan perkhidmatan Microsoft Foundry
- **Kuasai Seni Bina Berbilang Ejen**: Laksanakan penyelesaian ejen AI yang diselaraskan
- **Laksanakan Amalan Terbaik Keselamatan**: Konfigurasikan pengesahan dan kawalan akses
- **Optimumkan untuk Skala**: Reka bentuk penggunaan yang menjimatkan kos dan berprestasi tinggi
- **Selesaikan Masalah Penggunaan**: Selesaikan masalah lazim secara kendiri

#### 📖 Sumber Bengkel
- **🎥 Panduan Interaktif**: [Bahan Bengkel](workshop/README.md) - Persekitaran pembelajaran berasaskan pelayar
- **📋 Arahan Mengikut Modul**:
  - [0. Pengenalan](workshop/docs/instructions/0-Introduction.md) - Gambaran keseluruhan dan objektif bengkel
  - [1. Pemilihan](workshop/docs/instructions/1-Select-AI-Template.md) - Cari dan pilih templat AI
  - [2. Pengesahan](workshop/docs/instructions/2-Validate-AI-Template.md) - Gunakan dan sahkan templat
  - [3. Penguraian](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Terokai seni bina templat
  - [4. Konfigurasi](workshop/docs/instructions/4-Configure-AI-Template.md) - Kuasai azure.yaml
  - [5. Penyesuaian](workshop/docs/instructions/5-Customize-AI-Template.md) - Sesuaikan untuk senario anda
  - [6. Pembersihan](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Bersihkan sumber
  - [7. Rumusan](workshop/docs/instructions/7-Wrap-up.md) - Semakan dan langkah seterusnya
- **🛠️ Makmal Bengkel AI**: [Makmal Bengkel AI](docs/chapter-02-ai-development/ai-workshop-lab.md) - Latihan berfokuskan AI
- **💡 Mula Pantas**: [Panduan Persediaan Bengkel](workshop/README.md#browser-based-guide) - Konfigurasi persekitaran

**Sesuai untuk**: Latihan korporat, kursus universiti, pembelajaran kendiri dan kem latihan pembangun.

---

## 📖 Penerokaan Mendalam: Keupayaan AZD

Selain asas, AZD menyediakan ciri berkuasa untuk penggunaan produksi:

- **Penggunaan berasaskan templat** - Gunakan templat sedia bina untuk corak aplikasi lazim
- **Infrastruktur sebagai Kod** - Urus sumber Azure menggunakan Bicep atau Terraform  
- **Aliran kerja bersepadu** - Sediakan, gunakan dan pantau aplikasi dengan lancar
- **Mesra pembangun** - Dioptimumkan untuk produktiviti dan pengalaman pembangun

### **AZD + Microsoft Foundry: Sempurna untuk Penggunaan AI**

**Mengapa AZD untuk Penyelesaian AI?** AZD menangani cabaran utama yang dihadapi oleh pembangun AI:

- **Templat Sedia AI** - Templat yang diprakonfigurasikan untuk Model Microsoft Foundry, Azure AI Services dan beban kerja ML
- **Penggunaan AI yang Selamat** - Corak keselamatan terbina dalam untuk perkhidmatan AI, kunci API dan titik akhir model  
- **Corak AI Produksi** - Amalan terbaik untuk penggunaan aplikasi AI yang boleh diskala dan menjimatkan kos
- **Aliran Kerja AI Hujung ke Hujung** - Daripada pembangunan model hingga penggunaan produksi dengan pemantauan yang sewajarnya
- **Pengoptimuman Kos** - Strategi peruntukan sumber dan penskalaan pintar untuk beban kerja AI
- **Penyepaduan Microsoft Foundry** - Sambungan lancar kepada katalog model dan titik akhir Microsoft Foundry

---

## 🎯 Pustaka Templat & Contoh

### Pilihan: Templat Microsoft Foundry
**Mulakan di sini jika anda menggunakan aplikasi AI!**

> **Nota:** Templat ini menunjukkan pelbagai corak AI. Sesetengahnya ialah Azure Samples luaran, manakala yang lain ialah pelaksanaan setempat.

| Templat | Bab | Kerumitan | Perkhidmatan | Jenis |
|----------|---------|------------|----------|------|
| [**Mulakan dengan sembang AI**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Bab 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Luaran |
| [**Mulakan dengan ejen AI**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Bab 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Luaran |
| [**Demo Azure Search + OpenAI**](https://github.com/Azure-Samples/azure-search-openai-demo) | Bab 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (lalai) + Storage | Luaran |
| [**Permulaan Pantas Aplikasi Sembang OpenAI**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Bab 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Luaran |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Bab 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Luaran |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Bab 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Luaran |
| [**Penyelesaian Berbilang Ejen Runcit**](examples/retail-scenario.md) | Bab 5 | ⭐⭐⭐⭐ | Seni bina yang dicadangkan dan rangka asas infrastruktur; pelaksanaan aplikasi diperlukan | **Rangka tindakan setempat** |

### Pilihan: Senario Pembelajaran Lengkap
**Templat pembelajaran dipadankan dengan bab; sahkan status setiap projek huluan**

Repositori `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, dan `contoso-chat` telah **diarkibkan**
semasa disemak pada 10 Disember 2026. Pautan di bawah ialah rujukan sejarah,
bukan saranan penggunaan yang diselenggarakan. Gunakan
[aplikasi setempat](examples/README.md) atau templat aktif yang prasyaratnya telah
anda semak. Tiada templat luaran di sini yang diperakui sedia untuk produksi.

| Templat | Bab Pembelajaran | Kerumitan | Pembelajaran Utama |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Bab 2 | ⭐ | Corak penggunaan AI asas |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Bab 2 | ⭐⭐ | Pelaksanaan RAG dengan Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Bab 2 | ⭐⭐ | Sembang berasaskan ejen dan ujian penilaian khusus sampel |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Bab 5 | ⭐⭐⭐ | Rangka kerja ejen dan panggilan fungsi |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Bab 8 | ⭐⭐⭐ | Orkestrasi AI perusahaan |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Bab 5 | ⭐⭐⭐⭐ | Seni bina berbilang ejen dengan ejen Pelanggan dan Inventori |

### Jenis Pembelajaran Melalui Contoh

> **📌 Contoh Setempat berbanding Luaran:**  
> **Contoh Setempat** (dalam repositori ini) = Periksa README contoh untuk mengetahui status pelaksanaan dan prasyarat
> **Contoh Luaran** (Sampel Azure) = Klon daripada repositori yang dipautkan

#### Contoh Setempat (Sedia untuk Digunakan)
- [**Penyelesaian Berbilang Ejen Runcit**](examples/retail-scenario.md) - Pelan tindakan seni bina dengan rangka infrastruktur ARM
  - Peranan ejen Pelanggan dan Inventori yang dicadangkan
  - Pemantauan, penilaian dan kod aplikasi perlu dilaksanakan dan disahkan
  - Peruntukan sumber sahaja tidak menghasilkan aplikasi runcit yang berfungsi

#### Contoh Setempat - Aplikasi Kontena (Bab 2-5)
**Contoh penggunaan kontena yang menyeluruh dalam repositori ini:**
- [**Contoh Aplikasi Kontena**](examples/container-app/README.md) - Panduan lengkap untuk penggunaan berkontena
  - [API Flask Ringkas](../../examples/container-app/simple-flask-api) - API REST asas dengan penskalaan kepada sifar
  - [Seni Bina Perkhidmatan Mikro](../../examples/container-app/microservices) - Sampel pembelajaran dua perkhidmatan; pengukuhan untuk kegunaan produksi memerlukan kerja tambahan
  - Corak penggunaan Mula Pantas, Produksi dan Lanjutan
  - Panduan pemantauan, keselamatan dan pengoptimuman kos

#### Contoh Luaran - Aplikasi Ringkas (Bab 1-2)
**Rujukan terdahulu dan contoh kontena yang aktif (semak status sebelum digunakan):**
- [Aplikasi Web Ringkas - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Corak penggunaan asas
- [Laman Web Statik - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Penggunaan kandungan statik
- [Aplikasi Kontena - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - Penggunaan API REST

#### Contoh Luaran - Penyepaduan Pangkalan Data (Bab 3-4)  
- [Aplikasi Pangkalan Data - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Corak kesambungan pangkalan data
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Aliran kerja data tanpa pelayan

#### Contoh Luaran - Corak Lanjutan (Bab 4-8)
- [Perkhidmatan Mikro Java](https://github.com/Azure-Samples/java-microservices-aca-lab) - Seni bina berbilang perkhidmatan
- [Kerja Aplikasi Kontena](https://github.com/Azure-Samples/container-apps-jobs) - Pemprosesan latar belakang  
- [Saluran Paip ML Perusahaan](https://github.com/Azure/mlops-v2) - Corak rujukan MLOps; bukan templat AZD sedia guna

### Koleksi Templat Luaran
- [**Galeri Templat AZD Rasmi**](https://azure.github.io/awesome-azd/) - Koleksi terpilih templat rasmi dan komuniti
- [**Templat Azure Developer CLI**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Dokumentasi templat Microsoft Learn
- [**Direktori Contoh**](examples/README.md) - Contoh pembelajaran setempat dengan penerangan terperinci

---

## 📚 Sumber Pembelajaran & Rujukan

### Rujukan Pantas
- [**Panduan Ringkas Perintah**](resources/cheat-sheet.md) - Perintah azd penting yang disusun mengikut bab
- [**Glosari**](resources/glossary.md) - Istilah Azure dan azd  
- [**Soalan Lazim**](resources/faq.md) - Soalan lazim yang disusun mengikut bab pembelajaran
- [**Panduan Pembelajaran**](resources/study-guide.md) - Latihan amali yang menyeluruh

### Bengkel Amali
- [**Makmal Bengkel AI**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Jadikan penyelesaian AI anda boleh digunakan dengan AZD (2-3 jam)
- [**Bengkel Interaktif**](workshop/README.md) - Latihan berpandu 8 modul dengan MkDocs dan GitHub Codespaces
  - Mengikuti: Pengenalan → Pemilihan → Pengesahan → Penguraian → Konfigurasi → Penyesuaian → Penamatan → Rumusan

### Sumber Pembelajaran Luaran
- [Dokumentasi Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Pusat Seni Bina Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Kalkulator Harga Azure](https://azure.microsoft.com/pricing/calculator/)
- [Status Azure](https://status.azure.com/)

### Kemahiran Ejen AI untuk Editor Anda
- [**Kemahiran Microsoft Azure di skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 kemahiran ejen terbuka untuk Azure AI, Foundry, penggunaan, diagnostik, pengoptimuman kos dan banyak lagi. Pasangkannya dalam GitHub Copilot, Cursor, Claude Code atau mana-mana ejen yang disokong:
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
<summary><strong>❌ "azd up" gagal di tengah jalan</strong></summary>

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
<summary><strong>❌ Penggunaan templat mengambil masa terlalu lama</strong></summary>

**Tempoh menunggu biasa:**
- Aplikasi web ringkas: 5-10 minit
- Aplikasi dengan pangkalan data: 10-15 minit
- Aplikasi AI: 15-25 minit (Peruntukan OpenAI mengambil masa lama)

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
<summary><strong>❌ Tidak dapat mencari URL aplikasi yang digunakan</strong></summary>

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

### 📚 Sumber Penyelesaian Masalah Lengkap

- **Panduan Masalah Lazim:** [Penyelesaian Terperinci](docs/chapter-07-troubleshooting/common-issues.md)
- **Masalah Khusus AI:** [Penyelesaian Masalah AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Panduan Penyahpepijatan:** [Penyahpepijatan Langkah demi Langkah](docs/chapter-07-troubleshooting/debugging.md)
- **Dapatkan Bantuan:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Tamat Kursus & Pensijilan

### Penjejakan Kemajuan
Jejaki kemajuan pembelajaran anda bagi setiap bab:

- [ ] **Bab 1**: Asas & Mula Pantas ✅
- [ ] **Bab 2**: Pembangunan Berteraskan AI ✅  
- [ ] **Bab 3**: Konfigurasi & Pengesahan ✅
- [ ] **Bab 4**: Infrastruktur sebagai Kod & Penggunaan ✅
- [ ] **Bab 5**: Penyelesaian AI Berbilang Ejen ✅
- [ ] **Bab 6**: Pengesahan & Perancangan Sebelum Penggunaan ✅
- [ ] **Bab 7**: Penyelesaian Masalah & Penyahpepijatan ✅
- [ ] **Bab 8**: Corak Produksi & Perusahaan ✅

### Pengesahan Pembelajaran
Selepas melengkapkan setiap bab, sahkan pengetahuan anda dengan:
1. **Latihan Praktikal**: Lengkapkan penggunaan amali bab tersebut
2. **Semakan Pengetahuan**: Semak bahagian Soalan Lazim untuk bab anda
3. **Perbincangan Komuniti**: Kongsikan pengalaman anda di Azure Discord
4. **Bab Seterusnya**: Beralih ke tahap kerumitan seterusnya

### Manfaat Tamat Kursus
Setelah melengkapkan semua bab, anda akan memperoleh:
- **Pengalaman Produksi**: Menggunakan aplikasi AI sebenar pada Azure
- **Kemahiran Profesional**: Keupayaan penggunaan yang sedia untuk perusahaan  
- **Pengiktirafan Komuniti**: Ahli aktif komuniti pembangun Azure
- **Kemajuan Kerjaya**: Kepakaran AZD dan penggunaan AI yang mendapat permintaan tinggi

---

## 🤝 Komuniti & Sokongan

### Dapatkan Bantuan & Sokongan
- **Masalah Teknikal**: [Laporkan pepijat dan minta ciri baharu](https://github.com/microsoft/azd-for-beginners/issues)
- **Soalan Pembelajaran**: [Komuniti Microsoft Azure Discord](https://discord.gg/microsoft-azure) dan [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Bantuan Khusus AI**: Sertai [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Dokumentasi**: [Dokumentasi rasmi Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Pandangan Komuniti daripada Microsoft Foundry Discord

**Topik yang dibincangkan oleh komuniti:**
- Penggunaan berbilang perkhidmatan, pengurusan kelayakan dan kesediaan produksi
- Templat khusus AI, panduan penyelesaian masalah dan amalan terbaik

**Sertai komuniti kami untuk:**
- Kongsikan pengalaman AZD + AI anda dan dapatkan bantuan
- Akses pratonton awal templat AI baharu
- Sumbang kepada amalan terbaik penggunaan AI
- Pengaruhi pembangunan ciri AI + AZD pada masa hadapan

### Menyumbang kepada Kursus
Kami mengalu-alukan sumbangan! Sila baca [Panduan Sumbangan](CONTRIBUTING.md) untuk mendapatkan butiran tentang:
- **Penambahbaikan Kandungan**: Perbaik bab dan contoh sedia ada
- **Contoh Baharu**: Tambahkan senario dan templat dunia sebenar  
- **Penterjemahan**: Bantu mengekalkan sokongan berbilang bahasa
- **Laporan Pepijat**: Tingkatkan ketepatan dan kejelasan
- **Piawaian Komuniti**: Patuhi garis panduan komuniti inklusif kami

---

## 📄 Maklumat Kursus

### Lesen
Projek ini dilesenkan di bawah Lesen MIT - lihat [LICENSE](../../LICENSE) untuk mendapatkan butiran.

### Sumber Pembelajaran Microsoft Berkaitan

Pasukan kami menghasilkan kursus pembelajaran komprehensif yang lain:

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
**Pembangun AI**: Lompat ke [Pembangunan Berteraskan AI](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Pembangun Berpengalaman**: Mulakan dengan [Bab 3: Konfigurasi & Pengesahan](#️-chapter-3-configuration--authentication)

**Langkah Seterusnya**: [Mulakan Bab 1 - Asas AZD](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->