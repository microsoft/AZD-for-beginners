# Proyek Pertama Anda - Tutorial Langsung

**Navigasi Bab:**
- **📚 Beranda Kursus**: [AZD untuk Pemula](../../README.md)
- **📖 Bab Saat Ini**: Bab 1 - Dasar & Mulai Cepat
- **⬅️ Sebelumnya**: [Instalasi & Penyiapan](installation.md)
- **➡️ Berikutnya**: [Gunakan Aplikasi Anda Sendiri](bring-your-own-app.md)
- **🚀 Bab Berikutnya**: [Bab 2: Pengembangan yang Mengutamakan AI](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Pendahuluan

Selamat datang di proyek Azure Developer CLI pertama Anda! Anda akan menerapkan aplikasi todo dengan frontend React, API Node.js, dan Azure Cosmos DB. Templat ini mempertahankan nama historisnya `todo-nodejs-mongo`; infrastrukturnya saat ini menggunakan Cosmos DB for NoSQL, jadi periksa README yang diunduh dan `infra/` alih-alih menyimpulkan API basis datanya dari nama tersebut.

> Ditinjau berdasarkan `azd 1.37.2` dan templat publik pada November 2026. Contoh di bawah menggunakan Bash; ekstraksi JSON juga memerlukan `jq`. Penerapan Azure menimbulkan biaya dan tidak dijalankan selama peninjauan ini.

> **Pemberitahuan templat yang diarsipkan (2026-12-10):** Repositori eksternal `todo-*` yang digunakan dalam panduan historis ini kini telah diarsipkan. Kompatibilitas dependensi
> runtime/tidak diverifikasi oleh pengujian sampel kursus ini saat ini. Untuk penerapan pertama yang
> dikelola, ikuti
> panduan API Flask lokal
> [Jangan anggap perintah templat lama di bawah ini sebagai jalur yang direkomendasikan saat ini.](../../examples/container-app/simple-flask-api/README.md).
> Jangan gunakan perintah templat lama di bawah ini sebagai jalur yang direkomendasikan saat ini.

## Tujuan Pembelajaran

Setelah menyelesaikan tutorial ini, Anda akan dapat:
- Menguasai alur kerja inisialisasi proyek azd menggunakan templat
- Memahami struktur proyek Azure Developer CLI dan file konfigurasinya
- Melakukan penerapan aplikasi lengkap ke Azure beserta penyediaan infrastrukturnya
- Menerapkan strategi pembaruan dan penerapan ulang aplikasi
- Mengelola beberapa lingkungan untuk pengembangan dan staging
- Menerapkan praktik pembersihan sumber daya dan pengelolaan biaya

## Hasil Pembelajaran

Setelah menyelesaikan tutorial ini, Anda akan dapat:
- Menginisialisasi dan mengonfigurasi proyek azd dari templat secara mandiri
- Menavigasi dan mengubah struktur proyek azd secara efektif
- Menerapkan aplikasi full-stack ke Azure menggunakan satu perintah
- Memecahkan masalah penerapan umum dan masalah autentikasi
- Mengelola beberapa lingkungan Azure untuk berbagai tahap penerapan
- Menerapkan alur kerja penerapan berkelanjutan untuk pembaruan aplikasi

## Memulai

### Daftar Periksa Prasyarat
- ✅ Azure Developer CLI telah terinstal ([Panduan Instalasi](installation.md))
- ✅ Autentikasi AZD telah diselesaikan dengan `azd auth login`
- ✅ Git telah terinstal di sistem Anda
- ✅ Node.js 22 LTS (atau versi yang didukung dan diwajibkan oleh templat yang diunduh)
- ✅ Visual Studio Code (direkomendasikan)

Sebelum melanjutkan, jalankan validator penyiapan dari direktori root repositori:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Verifikasi Penyiapan Anda
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Verifikasi autentikasi Azure CLI opsional

```bash
az account show
```

### Periksa versi Node.js
```bash
node --version
```

## Langkah 1: Pilih dan Inisialisasi Templat

Mari mulai dengan templat aplikasi todo populer yang menyertakan frontend React dan backend API Node.js.

```bash
# Browse available templates
azd template list

# Initialize the todo app template
mkdir my-first-azd-app
cd my-first-azd-app
azd init --template todo-nodejs-mongo .

# Follow the prompts:
# - Enter an environment name: "dev"
# - Choose a subscription (if you have multiple)
# - Choose a region: "East US 2" (or your preferred region)
```

### Apa yang Baru Saja Terjadi?
- Kode templat diunduh ke direktori lokal Anda
- File `azure.yaml` dibuat dengan definisi layanan
- Kode infrastruktur disiapkan di direktori `infra/` direktori
- Konfigurasi lingkungan dibuat

## Langkah 2: Jelajahi Struktur Proyek

Mari periksa apa yang dibuat azd untuk kita:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Anda akan melihat:
```
my-first-azd-app/
├── .azure/
│   ├── config.json              # Selected local environment
│   └── dev/                     # Environment-specific files
├── .devcontainer/               # Development container config
├── .github/workflows/           # GitHub Actions CI/CD
├── .vscode/                     # VS Code settings
├── infra/                       # Infrastructure as code (Bicep)
│   ├── main.bicep              # Main infrastructure template
│   ├── main.parameters.json     # Parameters for deployment
│   └── app/                    # Application infrastructure modules
├── src/
│   ├── api/                    # Node.js backend API
│   │   ├── src/               # API source code
│   │   └── package.json       # Node.js dependencies
│   └── web/                   # React frontend
│       ├── src/               # React source code
│       └── package.json       # React dependencies
├── azure.yaml                  # azd project configuration
└── README.md                   # Project documentation
```

### File Penting yang Perlu Dipahami

**azure.yaml** - Inti dari proyek azd Anda:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - Definisi infrastruktur:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## Langkah 3: Sesuaikan Proyek Anda (Opsional)

Sebelum menerapkan, Anda dapat menyesuaikan aplikasi:

### Ubah Frontend
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Buat perubahan sederhana:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Konfigurasikan Variabel Lingkungan
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Kedua nilai kustom ini hanya menunjukkan penyimpanan lokal. Templat standar tidak menggunakan `WEBSITE_TITLE` atau `API_VERSION`, jadi keduanya tidak mengubah aplikasi. Pengeditan kode eksplisit di atas mengubah judul yang ditampilkan.

## Langkah 4: Terapkan ke Azure

Sekarang bagian yang menarik - terapkan semuanya ke Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Apa yang Terjadi Selama Penerapan?

Alur kerja menyediakan infrastruktur dan mengemas/kode. Urutan pastinya dapat disesuaikan melalui `workflows.up` di `azure.yaml`; templat ini menentukan urutan provision lalu deploy. Jangan mengandalkan satu urutan fase universal untuk semua templat.

### Output yang Diharapkan
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## Langkah 5: Uji Aplikasi Anda

### Akses Aplikasi Anda
Klik URL yang diberikan dalam output penerapan, atau dapatkan kapan saja:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Uji Aplikasi Todo
1. **Tambahkan item todo** - Klik "Add Todo" dan masukkan tugas
2. **Tandai sebagai selesai** - Centang item yang sudah selesai
3. **Hapus item** - Hapus todo yang tidak lagi Anda perlukan

### Pantau Aplikasi Anda
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Verifikasi Penerapan Anda

Sebelum melanjutkan, jalankan daftar periksa singkat ini untuk memastikan semuanya benar-benar berfungsi—jangan berasumsi bahwa "penerapan berhasil" berarti "aplikasi berfungsi":

```bash
# 1. Confirm the endpoint exists and is reachable
azd show

# 2. Smoke-test the endpoint (expects HTTP 200)
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
curl --fail --show-error --location "$WEB_URL"

# 3. Test the API's actual list route (the template has no /health route)
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail --show-error "$API_URL/lists"
```

**Penerapan terverifikasi jika:**
- ✅ `azd show` menampilkan URL endpoint yang dapat dijangkau
- ✅ URL terbuka di browser tanpa kesalahan
- ✅ Fitur inti berfungsi (tambahkan/selesaikan/hapus todo)
- ✅ `azd monitor --logs` menampilkan permintaan yang masuk tanpa kesalahan tak terduga

Jika ada pemeriksaan yang gagal, buka [Bab 7: Pemecahan Masalah](../chapter-07-troubleshooting/README.md).

## Langkah 6: Buat Perubahan dan Terapkan Ulang

Mari lakukan perubahan dan lihat betapa mudahnya memperbarui aplikasi:

### Ubah API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Tambahkan header respons kustom:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Terapkan Hanya Perubahan Kode
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## Langkah 7: Kelola Beberapa Lingkungan

Buat lingkungan staging untuk menguji perubahan sebelum produksi:

```bash
# Create a new staging environment
azd env new staging

# Deploy to staging
azd up

# Switch back to dev environment
azd env select dev

# List all environments
azd env list
```

### Perbandingan Lingkungan
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## Langkah 8: Bersihkan Sumber Daya

Setelah selesai bereksperimen, lakukan pembersihan untuk menghindari biaya berkelanjutan:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Aplikasi Klasik vs. Aplikasi Bertenaga AI: Alur Kerja yang Sama

Anda baru saja menerapkan aplikasi web tradisional. Namun, bagaimana jika Anda ingin menerapkan aplikasi bertenaga AI—misalnya, aplikasi obrolan yang didukung Microsoft Foundry Models?

Kabar baiknya: **alur kerjanya sama.**

| Langkah | Aplikasi Todo Klasik | Aplikasi Obrolan AI |
|------|-----------------|-------------|
| Inisialisasi (direktori kosong) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Autentikasi | `azd auth login` | `azd auth login` |
| Terapkan | `azd up` | `azd up` |
| Pantau | `azd monitor` | `azd monitor` |
| Bersihkan | `azd down --force --purge` | `azd down --force --purge` |

Perintah siklus hidupnya sama, tetapi prasyaratnya berbeda. Templat AI dapat memerlukan akses model, kuota regional, penyerapan data, dan konfigurasi tambahan. Baca README-nya sebelum menerapkan; `azd up` tidak dapat menyediakan izin atau kuota yang belum tersedia.

Inilah prinsip inti azd: **satu alur kerja, beban kerja apa pun.** Keterampilan yang Anda latih dalam tutorial ini—inisialisasi, penerapan, pemantauan, penerapan ulang, dan pembersihan—juga berlaku untuk aplikasi dan agen AI.

---

## Yang Telah Anda Pelajari

Selamat! Anda berhasil:
- ✅ Menginisialisasi proyek azd dari templat
- ✅ Menjelajahi struktur proyek dan file penting
- ✅ Menerapkan aplikasi full-stack ke Azure
- ✅ Mengubah kode dan menerapkannya ulang
- ✅ Mengelola beberapa lingkungan
- ✅ Membersihkan sumber daya

## 🎯 Latihan Validasi Keterampilan

### Latihan 1: Terapkan Templat Lain (15 menit)
**Tujuan**: Menunjukkan penguasaan alur kerja azd init dan penerapan

```bash
# Try Python + MongoDB stack
mkdir todo-python && cd todo-python
azd init --template todo-python-mongo .
azd up

# Verify deployment
azd show
curl --fail "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Clean up
azd down --force --purge
```

**Kriteria Keberhasilan:**
- [ ] Aplikasi diterapkan tanpa kesalahan
- [ ] Dapat mengakses URL aplikasi di browser
- [ ] Aplikasi berfungsi dengan benar (menambahkan/menghapus todo)
- [ ] Semua sumber daya berhasil dibersihkan

### Latihan 2: Sesuaikan Konfigurasi (20 menit)
**Tujuan**: Berlatih menyimpan nilai lingkungan secara lokal tanpa mengiranya sebagai konfigurasi runtime

```bash
# Return to your original my-first-azd-app directory first

# Create custom environment
azd env new custom-config

# Set custom variables
azd env set APP_TITLE "My Custom Todo App"
azd env set API_VERSION "2.0.0"
azd env set ENABLE_DEBUG "true"

# Verify variables
azd env get-values | grep APP_TITLE

# Check one value exactly; expected: My Custom Todo App
azd env get-value APP_TITLE
```

**Kriteria Keberhasilan:**
- [ ] Lingkungan kustom berhasil dibuat
- [ ] Variabel lingkungan ditetapkan dan dapat diambil
- [ ] `azd env get-value APP_TITLE` mencetak `My Custom Todo App`
- [ ] Dapat menjelaskan mengapa nilai-nilai ini tidak mengubah aplikasi standar kecuali kode/atau infrastruktur menggunakannya

### Latihan 3: Alur Kerja Multi-Lingkungan (25 menit)
**Tujuan**: Menguasai pengelolaan lingkungan dan strategi penerapan

```bash
# Create dev environment
azd env new dev-$(whoami)
azd env set ENVIRONMENT_TYPE dev
azd env set LOG_LEVEL debug
azd up

# Note dev URL
DEV_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Dev: $DEV_URL"

# Create staging environment
azd env new staging-$(whoami)
azd env set ENVIRONMENT_TYPE staging
azd env set LOG_LEVEL info
azd up

# Note staging URL
STAGING_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Staging: $STAGING_URL"

# Compare environments
azd env list

# Test both environments
curl --fail "$DEV_URL"
curl --fail "$STAGING_URL"

# Clean up both
azd env select dev-$(whoami) && azd down --force --purge
azd env select staging-$(whoami) && azd down --force --purge
```

**Kriteria Keberhasilan:**
- [ ] Dua lingkungan dibuat dengan konfigurasi berbeda
- [ ] Kedua lingkungan berhasil diterapkan
- [ ] Dapat beralih antarlingkungan menggunakan `azd env select`
- [ ] Variabel lingkungan berbeda di setiap lingkungan
- [ ] Kedua lingkungan berhasil dibersihkan

## 📊 Progres Anda

**Waktu yang Digunakan**: ~60-90 menit  
**Keterampilan yang Diperoleh**:
- ✅ Inisialisasi proyek berbasis templat
- ✅ Penyediaan sumber daya Azure
- ✅ Alur kerja penerapan aplikasi
- ✅ Pengelolaan lingkungan
- ✅ Pengelolaan konfigurasi
- ✅ Pembersihan sumber daya dan pengelolaan biaya

**Tingkat Berikutnya**: Anda siap untuk [Panduan Konfigurasi](../chapter-03-configuration/configuration.md) untuk mempelajari pola konfigurasi lanjutan!

## Memecahkan Masalah Umum

### Kesalahan Autentikasi
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Kegagalan Penerapan
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Konflik Nama Sumber Daya
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Port/Masalah Jaringan
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Langkah Berikutnya

Setelah menyelesaikan proyek pertama, jelajahi topik lanjutan berikut:

### 1. Sesuaikan Infrastruktur
- [Infrastruktur sebagai Kode](../chapter-04-infrastructure/provisioning.md)
- [Tambahkan infrastruktur basis data](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. Siapkan CI/CD
- [Panduan Penerapan](../chapter-04-infrastructure/deployment-guide.md) - Alur kerja CI/CD lengkap
- [Dokumentasi Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - Konfigurasi pipeline

### 3. Praktik Terbaik Produksi
- [Panduan Penerapan](../chapter-04-infrastructure/deployment-guide.md) - Keamanan, performa, dan pemantauan

### 4. Jelajahi Lebih Banyak Templat
```bash
# Browse templates by category
azd template list --filter web
azd template list --filter api
azd template list --filter database

# Try different technology stacks
# Choose ONE in a new empty directory, not all three in the same project
azd init --template todo-python-mongo .
# azd init --template todo-csharp-sql .
# azd init --template todo-java-mongo .
```

## Sumber Daya Tambahan

### Materi Pembelajaran
- [Dokumentasi Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Pusat Arsitektur Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Kerangka Kerja Well-Architected Azure](https://learn.microsoft.com/en-us/azure/well-architected/)

### Komunitas & Dukungan
- [GitHub Azure Developer CLI](https://github.com/Azure/azure-dev)
- [Komunitas Pengembang Azure](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Templat & Contoh
- [Galeri Templat Resmi](https://azure.github.io/awesome-azd/)
- [Kontribusi Templat Komunitas](https://github.com/Azure/awesome-azd)
- [Sumber Templat Todo](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Selamat telah menyelesaikan proyek azd pertama Anda!** Kini Anda siap membangun dan menerapkan aplikasi hebat di Azure dengan percaya diri.

---

**Navigasi Bab:**
- **📚 Beranda Kursus**: [AZD untuk Pemula](../../README.md)
- **📖 Bab Saat Ini**: Bab 1 - Dasar & Mulai Cepat
- **⬅️ Sebelumnya**: [Instalasi & Penyiapan](installation.md)
- **➡️ Berikutnya**: [Gunakan Aplikasi Anda Sendiri](bring-your-own-app.md)
- **🚀 Bab Berikutnya**: [Bab 2: Pengembangan yang Mengutamakan AI](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->