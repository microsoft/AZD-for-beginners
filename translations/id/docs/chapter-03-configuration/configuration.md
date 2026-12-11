# Panduan Konfigurasi

**Navigasi Bab:**
- **📚 Beranda Kursus**: [AZD Untuk Pemula](../../README.md)
- **📖 Bab Saat Ini**: Bab 3 - Konfigurasi & Autentikasi
- **⬅️ Sebelumnya**: [Proyek Pertama Anda](../chapter-01-foundation/first-project.md)
- **➡️ Berikutnya**: [Panduan Deployment](../chapter-04-infrastructure/deployment-guide.md)
- **🚀 Bab Berikutnya**: [Bab 4: Infrastruktur sebagai Kode](../chapter-04-infrastructure/deployment-guide.md)

## Pendahuluan

> Ditinjau berdasarkan `azd 1.37.2` (November 2026). Perintah Bash mengasumsikan proyek azd telah diinisialisasi. Kecuali dijelaskan secara eksplisit sebagai file lengkap, YAML/dan cuplikan Bicep adalah fragmen yang harus digabungkan ke file proyek yang sesuai, bukan proyek mandiri yang dapat dijalankan.

Panduan komprehensif ini membahas semua aspek konfigurasi Azure Developer CLI untuk alur kerja pengembangan dan deployment yang optimal. Anda akan mempelajari hierarki konfigurasi, pengelolaan lingkungan, metode autentikasi, dan pola konfigurasi lanjutan yang memungkinkan deployment Azure secara efisien dan aman.

## Tujuan Pembelajaran

Di akhir pelajaran ini, Anda akan dapat:
- Menguasai hierarki konfigurasi azd dan memahami prioritas pengaturan
- Mengonfigurasi pengaturan global dan khusus proyek secara efektif
- Mengelola beberapa lingkungan dengan konfigurasi yang berbeda
- Menerapkan pola autentikasi dan otorisasi yang aman
- Memahami pola konfigurasi lanjutan untuk skenario yang kompleks

## Hasil Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan dapat:
- Mengonfigurasi azd untuk alur kerja pengembangan yang optimal
- Menyiapkan dan mengelola beberapa lingkungan deployment
- Menerapkan praktik pengelolaan konfigurasi yang aman
- Memecahkan masalah terkait konfigurasi
- Menyesuaikan perilaku azd untuk kebutuhan organisasi tertentu

Panduan komprehensif ini membahas semua aspek konfigurasi Azure Developer CLI untuk alur kerja pengembangan dan deployment yang optimal.

## Memahami Agen AI dalam Proyek azd

Jika Anda baru mengenal agen AI, berikut cara sederhana untuk memahaminya dalam konteks azd.

### Apa Itu Agen?

Agen adalah perangkat lunak yang dapat menerima permintaan, menalar tentangnya, dan melakukan tindakan—sering kali dengan memanggil model AI, mencari data, atau menjalankan layanan lain. Dalam proyek azd, agen hanyalah **layanan** lain di samping frontend web atau backend API Anda.

### Posisi Agen dalam Struktur Proyek azd

Proyek azd terdiri dari tiga lapisan: **infrastruktur**, **kode**, dan **konfigurasi**. Agen terhubung ke lapisan-lapisan ini dengan cara yang sama seperti layanan lainnya:

| Lapisan | Fungsinya untuk Aplikasi Tradisional | Fungsinya untuk Agen |
|-------|-------------------------------------|---------------------------|
| **Infrastruktur** (`infra/`) | Menyediakan aplikasi web dan database | Menyediakan endpoint model AI, indeks pencarian, atau host agen |
| **Kode** (`src/`) | Berisi kode sumber frontend dan API Anda | Berisi logika agen dan definisi prompt Anda |
| **Konfigurasi** (`azure.yaml`) | Mencantumkan layanan dan target hostingnya | Mencantumkan agen sebagai layanan, dengan menunjuk ke kode dan host-nya |

### Peran `azure.yaml`

Anda tidak perlu menghafal sintaksnya sekarang. Secara konsep, `azure.yaml` adalah file tempat Anda memberi tahu azd: *"Berikut layanan yang membentuk aplikasi saya, dan berikut lokasi kodenya."*

Jika proyek Anda menyertakan agen AI, `azure.yaml` cukup mencantumkan agen itu sebagai salah satu layanan. azd kemudian mengetahui infrastruktur yang tepat untuk disediakan (seperti endpoint Microsoft Foundry Models atau Container App untuk meng-host agen) dan men-deploy kode agen Anda—sama seperti untuk aplikasi web atau API.

Artinya, pada dasarnya tidak ada hal baru yang perlu dipelajari. Jika Anda memahami cara azd mengelola layanan web, Anda sudah memahami cara azd mengelola agen.

## Hierarki Konfigurasi

azd memiliki beberapa permukaan konfigurasi yang terpisah, bukan satu lapisan penimpaan universal:
- **Preferensi pengguna global**: `~/.azd/config.json`, dikelola oleh `azd config`.
- **Definisi proyek**: `azure.yaml` menentukan layanan, infrastruktur, dan hook.
- **Pemilihan lingkungan lokal**: `.azure/config.json`.
- **Nilai per lingkungan**: `.azure/<name>/.env`, dikelola oleh `azd env`; pengaturan tambahan tersimpan di `config.json`.
- **Flag dan variabel proses**: hanya menggantikan pengaturan yang didukung oleh perintah tertentu/provider.

Nilai `azd env set` sembarang tidak otomatis menjadi parameter infrastruktur atau pengaturan aplikasi yang di-deploy. Rujuk secara eksplisit nilai itu di file parameter, konfigurasi layanan yang didukung, atau hook.

## Konfigurasi Global

### Mengatur Nilai Default Global
```bash
# Set default subscription
azd config set defaults.subscription "12345678-1234-1234-1234-123456789abc"

# Set default location
azd config set defaults.location "eastus2"

# View all global configuration
azd config show

# Remove a configuration
azd config unset defaults.location
```

### Pengaturan Global Umum
```bash
# Discover supported settings instead of inventing configuration keys
azd config options
azd config list-alpha

# Explicit opt-in only: use Azure CLI credentials rather than azd's default login
azd config set auth.useAzCliAuth true
# Restore azd's default credential behavior
azd config unset auth.useAzCliAuth

# Use per-command flags for supported behavior
azd show --output json
azd deploy --timeout 1800   # seconds; stops waiting, not the Azure-side deployment
```

## 🏗️ Konfigurasi Proyek

### Struktur azure.yaml
File `azure.yaml` adalah inti proyek azd Anda:

```yaml
# Minimum configuration
name: my-awesome-app
metadata:
  template: my-template@1.0.0

# Service definitions
services:
  # Frontend service
  web:
    project: ./src/web              # Source code location
    language: js                    # Programming language
    host: appservice               # Azure service type
    dist: dist                     # Build output directory
    
  # Backend API service  
  api:
    project: ./src/api
    language: python
    host: containerapp
    docker:
      context: .
      path: Dockerfile
    
# Infrastructure configuration
infra:
  provider: bicep                   # Infrastructure provider
  path: ./infra                    # Infrastructure code location

# Deployment hooks
hooks:
  preprovision:                    # Before infrastructure deployment
    shell: sh
    run: |
      echo "Preparing infrastructure..."
      ./scripts/validate-config.sh
      
  postprovision:                   # After infrastructure deployment
    shell: pwsh
    run: |
      Write-Host "Infrastructure deployed successfully"
      ./scripts/setup-database.ps1
      
  predeploy:                       # Before application deployment
    shell: sh
    run: |
      echo "Building application..."
      npm run build
      
  postdeploy:                      # After application deployment
    shell: sh
    run: |
      echo "Running post-deployment tests..."
      npm run test:integration

# Pipeline configuration
pipeline:
  provider: github                 # CI/CD provider
  variables:
    - AZURE_CLIENT_ID
    - AZURE_TENANT_ID
  secrets:
    - AZURE_CLIENT_SECRET
```

Ini adalah **contoh definisi proyek**, bukan template awal yang disediakan. Buat direktori sumber, skrip hook, skrip paket, dan file terkait yang dirujuk `infra/main.bicep`/`main.parameters.json` sebelum menjalankannya. Database harus berada di infrastruktur; `postgres` bukan host layanan bawaan. Parameter infrastruktur harus ditempatkan di file parameter provider, bukan `infra.parameters`.

### Opsi Konfigurasi Layanan

#### Jenis Host
```yaml
services:
  web-static:
    host: staticwebapp           # Azure Static Web Apps
    
  web-dynamic:
    host: appservice            # Azure App Service
    
  api-containers:
    host: containerapp          # Azure Container Apps
    
  api-functions:
    host: function              # Azure Functions
    
  api-spring:
    host: springapp             # Azure Spring Apps
```

#### Hook Build Khusus Bahasa

Fragmen layanan berikut menggambarkan hook; gabungkan dengan `project` dan `host`. `buildCommand` serta `startCommand` masing-masing layanan yang sebenarnya bukan properti layanan azd generik. Konfigurasikan startup di aplikasi, Dockerfile, atau infrastruktur host.

```yaml
services:
  node-app:
    project: ./src/node
    host: appservice
    language: js
    hooks:
      prepackage:
        shell: sh
        run: npm run build
    
  python-app:
    project: ./src/python
    host: appservice
    language: python
    
  dotnet-app:
    project: ./src/dotnet
    host: appservice
    language: csharp
    
  java-app:
    project: ./src/java
    host: appservice
    language: java
```

## 🌟 Pengelolaan Lingkungan

### Membuat Lingkungan
```bash
# Create a new environment
azd env new development

# Create with specific location
azd env new staging --location "westus2"

# Create from template
azd env new production --subscription "prod-sub-id" --location "eastus"
```

### Konfigurasi Lingkungan
Nilai inti lingkungan tersimpan di `.azure/<env-name>/.env`, termasuk `AZURE_ENV_NAME`, `AZURE_SUBSCRIPTION_ID`, dan `AZURE_LOCATION`. Gunakan `azd env config get/set` untuk pengaturan JSON lingkungan tambahan. JSON berikut adalah **keadaan aplikasi konseptual**, bukan skema konfigurasi azd; jangan salin ke file azd:

```json
{
  "version": 1,
  "environmentName": "development",
  "subscriptionId": "12345678-1234-1234-1234-123456789abc",
  "location": "eastus2",
  "resourceGroupName": "rg-myapp-dev-eastus2",
  "services": {
    "web": {
      "resourceId": "/subscriptions/.../resourceGroups/.../providers/Microsoft.Web/sites/web-abc123",
      "endpoints": ["https://web-abc123.azurewebsites.net"]
    },
    "api": {
      "resourceId": "/subscriptions/.../resourceGroups/.../providers/Microsoft.App/containerApps/api-def456",
      "endpoints": ["https://api-def456.azurecontainerapps.io"]
    }
  }
}
```

### Variabel Lingkungan

**Hanya untuk demonstrasi teks biasa.** Nilai `azd env set` biasa ditulis ke `.azure/<name>/.env` dan dapat ditampilkan oleh perintah baca. Jangan gunakan kunci API contoh sebagai kredensial sungguhan. Untuk rahasia, gunakan `azd env set-secret` dan pengaitan runtime yang eksplisit.

```bash
# Set environment-specific variables
azd env set DATABASE_URL "postgresql://user:pass@host:5432/db"
azd env set API_KEY "secret-api-key"
azd env set DEBUG "true"

# View environment variables
azd env get-values

# Expected output:
# DATABASE_URL=postgresql://user:pass@host:5432/db
# API_KEY=secret-api-key
# DEBUG=true

# Remove environment variable
azd env unset DEBUG

# Verify removal
azd env get-values | grep DEBUG
# (should return nothing)
```

### Template Lingkungan
Buat **yang tidak berisi rahasia dan dikelola secara manual** `.env.example` di root proyek agar penyiapan konsisten. azd tidak otomatis memuat file bernama `env.template`:
```bash
# Required variables
AZURE_SUBSCRIPTION_ID=
AZURE_LOCATION=

# Application settings
DATABASE_NAME=
API_BASE_URL=
STORAGE_ACCOUNT_NAME=

# Optional development settings
DEBUG=false
LOG_LEVEL=info
```

### Berbagi Lingkungan dalam Tim

Jika lebih dari satu orang mengerjakan proyek, Anda perlu menyepakati **apa yang disertakan dalam repositori dan apa yang tetap lokal**. azd menyimpan setiap lingkungan di dalam folder `.azure/` , dan tidak semua isinya boleh di-commit.

**Isi `.azure/`:**

```
.azure/
├── config.json              # which env is currently selected (local)
└── <env-name>/
    ├── config.json          # additional environment settings
    └── .env                 # subscription, location, outputs; may contain secrets!
```

**Yang perlu dimasukkan ke gitignore.** Default azd `.gitignore` sudah mengecualikan `.azure/`. Biarkan seperti itu—file `.env` dapat berisi rahasia, sedangkan ID sumber daya berbeda-beda bergantung pada siapa yang menyediakannya. Setiap rekan tim membuat **lingkungan** miliknya sendiri secara lokal:

```bash
# Every developer runs this once to get their own isolated environment
azd env new dev-alice
azd up
```

**Beralih antar lingkungan.** Pengembang yang mengelola beberapa lingkungan memilih lingkungan aktif sebelum menjalankan perintah:

```bash
azd env list                 # see all local environments and which is default
azd env select staging       # make 'staging' the active environment
azd env get-values           # confirm you're pointed at the right one
```

**Memberikan nilai default nonrahasia kepada tim.** Commit `.env.example` di luar direktori `.azure/` yang diabaikan. Anggota tim baru menyalinnya ke file lokal yang diabaikan, mengisi nilainya, lalu mengimpornya secara eksplisit dengan `azd env set --file <local-file>`. Jangan pernah mengimpor placeholder kosong untuk menimpa lingkungan yang sudah berfungsi.

**Lingkungan di CI/CD.** Pipeline tidak membaca folder `.azure/` lokal Anda. Sebagai gantinya, berikan nilai lingkungan sebagai variabel pipeline/rahasia, dan azd membacanya dari lingkungan proses:

```bash
# In CI, azd reads these from the environment, not from .azure/
export AZURE_ENV_NAME=production
export AZURE_LOCATION=eastus2
export AZURE_SUBSCRIPTION_ID="<sub-id>"
azd provision --no-prompt
azd deploy --no-prompt
```

> **Aturan praktis:** kode infrastruktur (`infra/`, `azure.yaml`) dibagikan di Git; *keadaan lingkungan dan rahasia* (`.azure/`) bersifat spesifik untuk setiap pengembang dan pipeline. `azd pipeline config` menyiapkan variabel pipeline secara otomatis untuk Anda.

## 🔐 Konfigurasi Autentikasi

### Integrasi Azure CLI
```bash
# Explicit opt-in; NOT the default
azd config set auth.useAzCliAuth true

# Login with specific tenant
az login --tenant "<tenant-id>"

# Set default subscription
az account set --subscription "<subscription-id>"
```

### Autentikasi Service Principal
Untuk pipeline CI/CD:
```bash
# Set environment variables
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
export AZURE_TENANT_ID="your-tenant-id"

# Authenticate azd explicitly (prefer pipeline federation over a long-lived secret)
azd auth login --client-id "$AZURE_CLIENT_ID" \
  --client-secret "$AZURE_CLIENT_SECRET" --tenant-id "$AZURE_TENANT_ID"
```

### Identitas Terkelola
Untuk lingkungan yang di-host di Azure:
```bash
# Enable managed identity authentication
azd auth login --managed-identity
# Alternative: choose an identity assigned to the host by client ID
azd auth login --managed-identity --client-id "<managed-identity-client-id>"
```

## 🏗️ Konfigurasi Infrastruktur

### Parameter Bicep
Konfigurasikan parameter infrastruktur di `infra/main.parameters.json`:
```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": {
      "value": "${AZURE_ENV_NAME}"
    },
    "location": {
      "value": "${AZURE_LOCATION}"
    },
    "appServiceSkuName": {
      "value": "B1"
    },
    "databaseSkuName": {
      "value": "Standard_B1ms"
    }
  }
}
```

### Konfigurasi Terraform
Untuk proyek Terraform, azd mengganti placeholder di `infra/main.tfvars.json`. Nama-nama ini harus cocok dengan variabel input Terraform yang dideklarasikan:
```json
{
  "environment_name": "${AZURE_ENV_NAME}",
  "location": "${AZURE_LOCATION}",
  "app_service_sku": "B1"
}
```

## 🚀 Konfigurasi Deployment

### Konfigurasi Build
```yaml
# In azure.yaml
services:
  web:
    project: ./src/web
    host: appservice
    language: js
    dist: build
    hooks:
      prepackage:
        shell: sh
        run: |
          set -e
          NODE_ENV=production REACT_APP_API_URL="$API_URL" npm run build:prod
    
  api:
    project: ./src/api
    host: appservice
    language: python
    hooks:
      prepackage:
        shell: sh
        run: |
          set -e
          python -m pip install -r requirements.txt
          PYTHONPATH=src python -m pytest tests/
```

### Konfigurasi Docker
```yaml
services:
  api:
    project: ./src/api
    host: containerapp
    docker:
      context: .
      path: Dockerfile
      buildArgs:
        - NODE_ENV=production
        - API_VERSION=v1.0.0
```
Path relatif terhadap proyek layanan. Dockerfile harus mendeklarasikan nilai apa pun yang digunakannya, seperti `ARG` . Untuk build multi-tahap, tempatkan tahap yang dapat di-deploy di urutan terakhir atau gunakan alur kerja pengemasan khusus; `docker.target` bukan properti yang didukung dalam skema yang ditinjau.

## 🔧 Konfigurasi Lanjutan

### Penamaan Sumber Daya Kustom
```yaml
# azure.yaml fragment: override resource-group discovery where appropriate
resourceGroup: rg-${AZURE_ENV_NAME}
```

Tentukan nama sumber daya sebenarnya di Bicep/dan Terraform, serta pastikan pembuatan grup sumber daya konsisten dengan pengaturan ini. Tidak ada kunci konfigurasi generik `naming.storageAccount` atau `naming.keyVault` .

### Konfigurasi Jaringan
```json
{
  "vnetAddressPrefix": { "value": "10.0.0.0/16" },
  "subnetAddressPrefix": { "value": "10.0.1.0/24" },
  "enablePrivateEndpoints": { "value": true }
}
```

Gabungkan entri parameter **ilustratif ini** ke dalam `infra/main.parameters.json` di bawah `parameters`, lalu deklarasikan dan gunakan parameter yang sesuai di Bicep. Entri ini tidak berfungsi dengan sendirinya.

### Konfigurasi Pemantauan
Sediakan Application Insights dan Log Analytics di Bicep/atau Terraform, lalu konfigurasikan telemetri aplikasi di SDK Anda. Tidak ada blok tingkat atas generik `monitoring` di `azure.yaml` yang membuat sumber daya ini. Lihat [infrastruktur pemantauan](../chapter-04-infrastructure/provisioning.md#-monitoring-and-observability).

## 🎯 Konfigurasi Khusus Lingkungan

### Lingkungan Pengembangan
```bash
# .azure/development/.env
DEBUG=true
LOG_LEVEL=debug
ENABLE_HOT_RELOAD=true
MOCK_EXTERNAL_APIS=true
```

### Lingkungan Staging
```bash
# .azure/staging/.env
DEBUG=false
LOG_LEVEL=info
ENABLE_MONITORING=true
USE_PRODUCTION_APIS=true
```

### Lingkungan Produksi
```bash
# .azure/production/.env
DEBUG=false
LOG_LEVEL=error
ENABLE_MONITORING=true
ENABLE_SECURITY_HEADERS=true
```

## 🔍 Validasi Konfigurasi

### Memvalidasi Konfigurasi
```bash
# Inspect supported global settings and current project
azd config options
azd show

# Test environment variables
azd env get-values

# Validate infrastructure
azd provision --preview
```

### Skrip Konfigurasi
Buat skrip validasi di `scripts/`:

```bash
#!/bin/bash
# scripts/validate-config.sh

echo "Validating configuration..."

# Check required environment variables
if [ -z "$AZURE_SUBSCRIPTION_ID" ]; then
  echo "Error: AZURE_SUBSCRIPTION_ID not set"
  exit 1
fi

# Ask azd to load the project (not full schema or infrastructure validation)
if ! azd show --output json; then
  echo "Error: Could not load the azd project"
  exit 1
fi

echo "Configuration validation passed!"
```

## 🎓 Praktik Terbaik

### 1. Gunakan Variabel Lingkungan
```yaml
# Good: Use environment variables
database:
  connectionString: ${DATABASE_CONNECTION_STRING}

```

Hindari hardcode nilai sensitif (konfigurasi ilustratif terpisah, bukan `database` kunci kedua dalam file yang sama):

```yaml
# Avoid: Hardcode sensitive values
database:
  connectionString: "Server=myserver;Database=mydb;User=myuser;Password=mypassword"
```

### 2. Atur File Konfigurasi
```
.azure/
├── config.json              # Global project config
├── development/
│   ├── config.json         # Dev environment config
│   └── .env                # Dev environment variables
├── staging/
│   ├── config.json         # Staging environment config
│   └── .env                # Staging environment variables
└── production/
    ├── config.json         # Production environment config
    └── .env                # Production environment variables
```

### 3. Pertimbangan Kontrol Versi
```bash
# .gitignore
.azure/*/config.json         # Environment configs (contain resource IDs)
.azure/*/.env               # Environment variables (may contain secrets)
.env                        # Local environment file
```

### 4. Dokumentasi Konfigurasi
Dokumentasikan konfigurasi Anda di `CONFIG.md`:
```markdown
# Configuration Guide

## Required Environment Variables
- `DATABASE_CONNECTION_STRING`: Connection string for the database
- `API_KEY`: API key for external service
- `STORAGE_ACCOUNT_KEY`: Azure Storage account key

## Environment-Specific Settings
- Development: Uses local database, debug logging enabled
- Staging: Uses staging database, info logging
- Production: Uses production database, error logging only
```

## 🎯 Latihan Praktik Langsung

### Latihan 1: Konfigurasi Multi-Lingkungan (15 menit)

**Tujuan**: Buat dan konfigurasi tiga lingkungan lokal dengan nilai yang berbeda. Mulai dari proyek yang telah diinisialisasi; gunakan nama yang belum dipakai jika nama-nama ini sudah ada. Nilai khusus aplikasi ini tidak mengubah pengaturan runtime telemetri/hingga template Anda menggunakannya.

```bash
# Create development environment
azd env new dev
azd env set LOG_LEVEL debug
azd env set ENABLE_TELEMETRY false
azd env set APP_INSIGHTS_SAMPLING 100

# Create staging environment
azd env new staging
azd env set LOG_LEVEL info
azd env set ENABLE_TELEMETRY true
azd env set APP_INSIGHTS_SAMPLING 50

# Create production environment
azd env new production
azd env set LOG_LEVEL error
azd env set ENABLE_TELEMETRY true
azd env set APP_INSIGHTS_SAMPLING 10

# Verify each environment
azd env select dev && azd env get-values
azd env select staging && azd env get-values
azd env select production && azd env get-values
```

**Kriteria Keberhasilan:**
- [ ] Tiga lingkungan berhasil dibuat
- [ ] Setiap lingkungan memiliki konfigurasi unik
- [ ] Dapat beralih antar lingkungan tanpa kesalahan
- [ ] `azd env list` menampilkan ketiga lingkungan

### Latihan 2: Referensi Rahasia Key Vault (10–20 menit)

**Tujuan**: Simpan referensi Key Vault, bukan teks biasa. **Prasyarat:** lingkungan yang telah diinisialisasi, akses masuk Azure, dan akses ke Key Vault dengan izin untuk membuat/serta membaca rahasia dummy. Operasi vault dapat menimbulkan biaya.

```bash
# Follow the interactive prompts; use a dummy training value, not a production key
azd env set-secret TRAINING_API_KEY

# Set non-secret config
azd env set DB_HOST "mydb.postgres.database.azure.com"
azd env set DB_NAME "production_db"

# Inspect .azure/<environment>/.env locally: TRAINING_API_KEY should
# contain an azd Key Vault reference, not the dummy secret text.
# Do not print resolved values in CI or shared terminal logs.
```

**Kriteria Keberhasilan:**
- [ ] Perintah interaktif menampilkan vault yang dipilih dan referensi rahasia
- [ ] File lokal `.env` berisi referensi, bukan rahasia dummy
- [ ] Dapat menjelaskan bahwa identitas runtime/serta RBAC dan konsumsi tetap harus dikonfigurasi

**Masalah umum:** kesalahan 403 memerlukan peran bidang data vault yang tepat dan waktu propagasi; `azd env set ... --secret` bukan perintah yang valid. Keluaran biasa `get-values`/`get-value` tidak boleh dianggap telah disamarkan. Hapus referensi latihan dengan `azd env unset TRAINING_API_KEY`; tindakan ini tidak menghapus rahasia di vault, yang harus Anda bersihkan secara terpisah jika Anda membuatnya.

## Langkah Berikutnya

- [Proyek Pertama Anda](../chapter-01-foundation/first-project.md) - Praktikkan konfigurasi
- [Panduan Deployment](../chapter-04-infrastructure/deployment-guide.md) - Gunakan konfigurasi untuk deployment
- [Menyediakan Sumber Daya](../chapter-04-infrastructure/provisioning.md) - Konfigurasi siap produksi

## Referensi

- [Referensi Konfigurasi azd](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [Skema azure.yaml](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-schema)
- [Variabel Lingkungan](https://learn.microsoft.com/azure/developer/azure-developer-cli/manage-environment-variables)

---

**Navigasi Bab:**
- **📚 Beranda Kursus**: [AZD untuk Pemula](../../README.md)
- **📖 Bab Saat Ini**: Bab 3 - Konfigurasi & Autentikasi
- **⬅️ Sebelumnya**: [Proyek Pertama Anda](../chapter-01-foundation/first-project.md)
- **➡️ Bab Berikutnya**: [Bab 4: Infrastruktur sebagai Kode](../chapter-04-infrastructure/deployment-guide.md)
- **Pelajaran Berikutnya**: [Autentikasi & Keamanan](authsecurity.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->