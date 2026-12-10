# Panduan Belajar - Tujuan Pembelajaran Komprehensif

**Navigasi Jalur Pembelajaran**
- **📚 Beranda Kursus**: [AZD untuk Pemula](../README.md)
- **📖 Mulai Belajar**: [Bab 1: Dasar-Dasar & Mulai Cepat](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Pelacakan Progres**: [Penyelesaian Kursus](../README.md#-course-completion--certification)

## Pendahuluan

Panduan belajar komprehensif ini menyediakan tujuan pembelajaran terstruktur, konsep utama, latihan praktik, dan materi penilaian untuk membantu Anda menguasai Azure Developer CLI (azd). Gunakan panduan ini untuk melacak progres dan memastikan Anda telah mempelajari semua topik penting.

## Tujuan Pembelajaran

Setelah menyelesaikan panduan belajar ini, Anda akan dapat:
- Menguasai semua konsep dasar dan lanjutan Azure Developer CLI
- Mengembangkan keterampilan praktis dalam menerapkan dan mengelola aplikasi Azure
- Membangun kepercayaan diri dalam memecahkan masalah dan mengoptimalkan deployment
- Memahami praktik deployment siap produksi dan pertimbangan keamanan

## Hasil Pembelajaran

Setelah menyelesaikan semua bagian panduan belajar ini, Anda akan dapat:
- Merancang, menerapkan, dan mengelola arsitektur aplikasi lengkap menggunakan azd
- Menerapkan strategi pemantauan, keamanan, dan pengoptimalan biaya yang komprehensif
- Memecahkan masalah deployment kompleks secara mandiri
- Membuat template khusus dan berkontribusi kepada komunitas azd

## Struktur Pembelajaran 8 Bab

### Bab 1: Dasar-Dasar & Mulai Cepat (Minggu 1)
**Durasi**: 30-45 menit | **Kompleksitas**: ⭐

#### Tujuan Pembelajaran
- Memahami konsep inti dan terminologi Azure Developer CLI
- Berhasil menginstal dan mengonfigurasi AZD di platform pengembangan Anda
- Menerapkan aplikasi pertama Anda menggunakan template yang sudah ada
- Menavigasi antarmuka baris perintah AZD secara efektif

#### Konsep Utama yang Harus Dikuasai
- Struktur dan komponen proyek AZD (azure.yaml, infra/, src/)
- Alur kerja deployment berbasis template
- Dasar-dasar konfigurasi lingkungan
- Pengelolaan grup sumber daya dan langganan

#### Latihan Praktik
1. **Verifikasi Instalasi**: Instal AZD dan verifikasi dengan `azd version`
2. **Deployment Pertama**: Berhasil menerapkan template todo-nodejs-mongo
3. **Penyiapan Lingkungan**: Konfigurasikan variabel lingkungan pertama Anda
4. **Eksplorasi Sumber Daya**: Jelajahi sumber daya yang telah di-deploy di Azure Portal

#### Pertanyaan Penilaian
- Apa saja komponen inti proyek AZD?
- Bagaimana cara menginisialisasi proyek baru dari template?
- Apa perbedaan antara `azd up` dan `azd deploy`?
- Bagaimana cara mengelola beberapa lingkungan dengan AZD?

---

### Bab 2: Pengembangan yang Mengutamakan AI (Minggu 2)
**Durasi**: 4-5 jam termasuk lokakarya | **Kompleksitas**: ⭐⭐

#### Tujuan Pembelajaran
- Mengintegrasikan layanan Microsoft Foundry dengan alur kerja AZD
- Gunakan `microsoft.foundry` paket dengan AZD 1.37.0+ untuk pengembangan agen ter-host
- Menerapkan dan mengonfigurasi aplikasi bertenaga AI
- Memahami RAG (Retrieval-Augmented Generation) pola implementasi
- Mengelola deployment dan penskalaan model AI

#### Konsep Utama yang Harus Dikuasai
- Integrasi layanan Microsoft Foundry Models dan pengelolaan API
- Konfigurasi AI Search dan pengindeksan vektor
- Strategi deployment model dan perencanaan kapasitas
- Pemantauan aplikasi AI dan pengoptimalan performa
- Local Agent Inspector dibandingkan jejak cloud, deployment kode sumber, dan aset evaluasi dalam kontrol versi

#### Latihan Praktik
1. **Deployment Obrolan AI**: Terapkan template azure-search-openai-demo
2. **Implementasi RAG**: Konfigurasikan pengindeksan dan pengambilan dokumen
3. **Konfigurasi Model**: Siapkan beberapa model AI dengan tujuan berbeda
4. **Pemantauan AI**: Terapkan Application Insights untuk beban kerja AI
5. **Agen Ter-host GA**: Ikuti [panduan agen ter-host](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); bandingkan respons lokal dan cloud, tinjau hasil evaluasi, dan verifikasi kepemilikan pembersihan

#### Pertanyaan Penilaian
- Bagaimana cara mengonfigurasi layanan Microsoft Foundry Models dalam template AZD?
- Apa saja komponen utama arsitektur RAG?
- Bagaimana cara mengelola kapasitas dan penskalaan model AI?
- Metrik pemantauan apa yang penting untuk aplikasi AI?
- Ekstensi apa saja yang disertakan dalam `microsoft.foundry`, dan mengapa evaluasi diinstal secara terpisah?
- Mengapa pengujian agen lokal tetap menimbulkan biaya model Azure?
- Apa yang ditinggalkan oleh `azd down` ketika Anda menggunakan kembali proyek Foundry yang sudah ada?

---

### Bab 3: Konfigurasi & Autentikasi (Minggu 3)
**Durasi**: 45-60 menit | **Kompleksitas**: ⭐⭐

#### Tujuan Pembelajaran
- Menguasai strategi konfigurasi dan pengelolaan lingkungan
- Menerapkan pola autentikasi aman dan identitas terkelola
- Mengatur sumber daya dengan konvensi penamaan yang tepat
- Mengonfigurasi deployment multi-lingkungan (dev, staging, prod)

#### Konsep Utama yang Harus Dikuasai
- Hierarki lingkungan dan prioritas konfigurasi
- Autentikasi identitas terkelola dan perwakilan layanan
- Integrasi Key Vault untuk pengelolaan rahasia
- Pengelolaan parameter khusus lingkungan

#### Latihan Praktik
1. **Penyiapan Multi-Lingkungan**: Konfigurasikan lingkungan dev, staging, dan prod
2. **Konfigurasi Keamanan**: Terapkan autentikasi identitas terkelola
3. **Pengelolaan Rahasia**: Integrasikan Azure Key Vault untuk data sensitif
4. **Pengelolaan Parameter**: Buat konfigurasi khusus lingkungan

#### Pertanyaan Penilaian
- Bagaimana cara mengonfigurasi lingkungan berbeda dengan AZD?
- Apa manfaat menggunakan identitas terkelola dibandingkan perwakilan layanan?
- Bagaimana cara mengelola rahasia aplikasi dengan aman?
- Apa hierarki konfigurasi di AZD?

---

### Bab 4: Infrastruktur sebagai Kode & Deployment (Minggu 4-5)
**Durasi**: 1-1,5 jam | **Kompleksitas**: ⭐⭐⭐

#### Tujuan Pembelajaran
- Membuat dan menyesuaikan template infrastruktur Bicep
- Menerapkan pola dan alur kerja deployment tingkat lanjut
- Memahami strategi penyediaan sumber daya
- Merancang arsitektur multi-layanan yang dapat diskalakan

- Menerapkan aplikasi dalam kontainer menggunakan Azure Container Apps dan AZD


#### Konsep Utama yang Harus Dikuasai
- Struktur template Bicep dan praktik terbaik
- Dependensi sumber daya dan urutan deployment
- File parameter dan modularitas template
- Hook khusus dan otomatisasi deployment
- Pola deployment aplikasi kontainer (mulai cepat, produksi, layanan mikro)

#### Latihan Praktik
1. **Pembuatan Template Khusus**: Buat template aplikasi multi-layanan
2. **Penguasaan Bicep**: Buat komponen infrastruktur modular yang dapat digunakan kembali
3. **Otomatisasi Deployment**: Terapkan hook pra-/dan pasca-deployment
4. **Desain Arsitektur**: Terapkan arsitektur layanan mikro yang kompleks
5. **Deployment Aplikasi Kontainer**: Terapkan [Simple Flask API](../../../examples/container-app/simple-flask-api) dan [Microservices Architecture](../../../examples/container-app/microservices) contoh menggunakan AZD

#### Pertanyaan Penilaian
- Bagaimana cara membuat template Bicep khusus untuk AZD?
- Apa praktik terbaik untuk mengatur kode infrastruktur?
- Bagaimana cara menangani dependensi sumber daya dalam template?
- Pola deployment apa yang mendukung pembaruan tanpa waktu henti?

---

### Bab 5: Solusi AI Multi-Agen (Minggu 6-7)
**Durasi**: 2-3 jam | **Kompleksitas**: ⭐⭐⭐⭐

#### Tujuan Pembelajaran
- Merancang dan menerapkan arsitektur AI multi-agen
- Mengorkestrasi koordinasi dan komunikasi agen
- Menerapkan solusi AI siap produksi dengan pemantauan
- Memahami spesialisasi agen dan pola alur kerja
- Mengintegrasikan layanan mikro dalam kontainer sebagai bagian dari solusi multi-agen

#### Konsep Utama yang Harus Dikuasai
- Pola arsitektur multi-agen dan prinsip desain
- Protokol komunikasi agen dan aliran data
- Penyeimbangan beban dan strategi penskalaan untuk agen AI
- Pemantauan produksi untuk sistem multi-agen
- Komunikasi antarlayanan di lingkungan dalam kontainer

#### Latihan Praktik
1. **Tinjauan Arsitektur Retail**: Analisis cetak biru retail dan identifikasi komponen aplikasi yang harus diimplementasikan sebelum deployment
2. **Kustomisasi Agen**: Ubah perilaku agen Customer dan Inventory
3. **Penskalaan Arsitektur**: Terapkan penyeimbangan beban dan penskalaan otomatis
4. **Pemantauan Produksi**: Siapkan pemantauan dan pemberitahuan yang komprehensif
5. **Integrasi Layanan Mikro**: Perluas contoh [Microservices Architecture](../../../examples/container-app/microservices) untuk mendukung alur kerja berbasis agen

#### Pertanyaan Penilaian
- Bagaimana cara merancang pola komunikasi multi-agen yang efektif?
- Apa pertimbangan utama untuk menskalakan beban kerja agen AI?
- Bagaimana cara memantau dan men-debug sistem AI multi-agen?
- Pola produksi apa yang menjamin keandalan agen AI?

---

### Bab 6: Validasi & Perencanaan Pra-Deployment (Minggu 8)
**Durasi**: 1 jam | **Kompleksitas**: ⭐⭐

#### Tujuan Pembelajaran
- Melakukan perencanaan kapasitas dan validasi sumber daya secara komprehensif
- Memilih SKU Azure yang optimal agar hemat biaya
- Menerapkan pemeriksaan dan validasi pra-penerbangan otomatis
- Merencanakan deployment dengan strategi pengoptimalan biaya

#### Konsep Utama yang Harus Dikuasai
- Kuota sumber daya Azure dan batas kapasitas
- Kriteria pemilihan SKU dan pengoptimalan biaya
- Skrip validasi otomatis dan pengujian
- Perencanaan deployment dan penilaian risiko

#### Latihan Praktik
1. **Analisis Kapasitas**: Analisis kebutuhan sumber daya untuk aplikasi Anda
2. **Pengoptimalan SKU**: Bandingkan dan pilih tingkat layanan yang hemat biaya
3. **Otomatisasi Validasi**: Terapkan skrip pemeriksaan pra-deployment
4. **Perencanaan Biaya**: Buat perkiraan biaya dan anggaran deployment

#### Pertanyaan Penilaian
- Bagaimana cara memvalidasi kapasitas Azure sebelum deployment?
- Faktor apa yang memengaruhi keputusan pemilihan SKU?
- Bagaimana cara mengotomatiskan validasi pra-deployment?
- Strategi apa yang membantu mengoptimalkan biaya deployment?

---

### Bab 7: Pemecahan Masalah & Debugging (Minggu 9)
**Durasi**: 1-1,5 jam | **Kompleksitas**: ⭐⭐

#### Tujuan Pembelajaran
- Mengembangkan pendekatan debugging sistematis untuk deployment AZD
- Mengatasi masalah deployment dan konfigurasi yang umum
- Men-debug masalah khusus AI dan masalah performa
- Menerapkan pemantauan dan pemberitahuan untuk deteksi masalah secara proaktif

#### Konsep Utama yang Harus Dikuasai
- Teknik diagnostik dan strategi pencatatan log
- Pola kegagalan umum dan solusinya
- Pemantauan dan pengoptimalan performa
- Prosedur respons insiden dan pemulihan

#### Latihan Praktik
1. **Keterampilan Diagnostik**: Berlatih dengan deployment yang sengaja dibuat bermasalah
2. **Analisis Log**: Gunakan Azure Monitor dan Application Insights secara efektif
3. **Penyetelan Performa**: Optimalkan aplikasi yang berjalan lambat
4. **Prosedur Pemulihan**: Terapkan pencadangan dan pemulihan bencana

#### Pertanyaan Penilaian
- Apa kegagalan deployment AZD yang paling umum?
- Bagaimana cara men-debug masalah autentikasi dan izin?
- Strategi pemantauan apa yang membantu mencegah masalah produksi?
- Bagaimana cara mengoptimalkan performa aplikasi di Azure?

---

### Bab 8: Pola Produksi & Perusahaan (Minggu 10-11)
**Durasi**: 2-3 jam | **Kompleksitas**: ⭐⭐⭐⭐

#### Tujuan Pembelajaran
- Menerapkan strategi deployment tingkat perusahaan
- Merancang pola keamanan dan kerangka kerja kepatuhan
- Menetapkan pemantauan, tata kelola, dan pengelolaan biaya
- Membuat alur CI/CD yang dapat diskalakan dengan integrasi AZD
- Menerapkan praktik terbaik untuk deployment aplikasi kontainer produksi (keamanan, pemantauan, biaya, CI/CD)

#### Konsep Utama yang Harus Dikuasai
- Persyaratan keamanan dan kepatuhan perusahaan
- Kerangka kerja tata kelola dan penerapan kebijakan
- Pemantauan tingkat lanjut dan pengelolaan biaya
- CI/Integrasi CD dan alur deployment otomatis
- Strategi deployment blue-green dan canary untuk beban kerja dalam kontainer

#### Latihan Praktik
1. **Keamanan Perusahaan**: Terapkan pola keamanan yang komprehensif
2. **Kerangka Kerja Tata Kelola**: Siapkan Azure Policy dan pengelolaan sumber daya
3. **Pemantauan Tingkat Lanjut**: Buat dasbor dan pemberitahuan otomatis
4. **CI/Integrasi CD**: Bangun alur deployment otomatis
5. **Container Apps Produksi**: Terapkan keamanan, pemantauan, dan pengoptimalan biaya pada contoh [Microservices Architecture](../../../examples/container-app/microservices) ini

#### Pertanyaan Penilaian
- Bagaimana cara menerapkan keamanan perusahaan dalam deployment AZD?
- Pola tata kelola apa yang menjamin kepatuhan dan pengendalian biaya?
- Bagaimana cara merancang pemantauan yang dapat diskalakan untuk sistem produksi?
- Pola CI/CD apa yang paling sesuai dengan alur kerja AZD?

#### Tujuan Pembelajaran
- Memahami dasar-dasar dan konsep inti Azure Developer CLI
- Berhasil menginstal dan mengonfigurasi azd di lingkungan pengembangan Anda
- Menyelesaikan deployment pertama menggunakan template yang sudah ada
- Menavigasi struktur proyek azd dan memahami komponen utamanya

#### Konsep Utama yang Harus Dikuasai
- Template, lingkungan, dan layanan
- Struktur konfigurasi azure.yaml
- Perintah dasar azd (init, up, down, deploy)
- Prinsip Infrastruktur sebagai Kode
- Autentikasi dan otorisasi Azure

#### Latihan Praktik

**Latihan 1.1: Instalasi dan Penyiapan**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**Latihan 1.2: Deployment Pertama**
```text
# Deploy a simple web application:
1. Initialize project in an empty directory: azd init --template todo-nodejs-mongo .
2. Review project structure and configuration files
3. Deploy to Azure: azd up
4. Test the deployed application
5. Clean up resources: azd down
```

**Latihan 1.3: Analisis Struktur Proyek**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Pertanyaan Evaluasi Mandiri
1. Apa tiga konsep inti arsitektur azd?
2. Apa tujuan file azure.yaml?
3. Bagaimana lingkungan membantu mengelola target deployment yang berbeda?
4. Metode autentikasi apa yang dapat digunakan dengan azd?
5. Apa yang terjadi ketika Anda menjalankan `azd up` untuk pertama kalinya?

---

## Kerangka Kerja Pelacakan Progres dan Penilaian
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**Latihan 2.2: Konfigurasi Tingkat Lanjut**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**Latihan 2.3: Konfigurasi Keamanan**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Pertanyaan Evaluasi Mandiri
1. Bagaimana azd menangani prioritas variabel lingkungan?
2. Apa itu hook deployment dan kapan sebaiknya digunakan?
3. Bagaimana cara mengonfigurasi SKU berbeda untuk lingkungan yang berbeda?
4. Apa implikasi keamanan dari berbagai metode autentikasi?
5. Bagaimana cara mengelola rahasia dan data konfigurasi sensitif?

### Modul 3: Deployment dan Penyediaan (Minggu 4)

#### Tujuan Pembelajaran
- Menguasai alur kerja deployment dan praktik terbaik
- Memahami Infrastruktur sebagai Kode dengan template Bicep
- Menerapkan arsitektur multi-layanan yang kompleks
- Mengoptimalkan performa dan keandalan deployment

#### Konsep Utama yang Harus Dikuasai
- Struktur template dan modul Bicep
- Dependensi dan pengurutan sumber daya
- Strategi deployment (blue-green, pembaruan bergulir)
- Deployment multiwilayah
- Migrasi basis data dan pengelolaan data

#### Latihan Praktik

**Latihan 3.1: Infrastruktur Kustom**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Latihan 3.2: Aplikasi Multi-Layanan**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Latihan 3.3: Integrasi Database**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Pertanyaan Evaluasi Mandiri
1. Apa keuntungan menggunakan Bicep dibandingkan templat ARM?
2. Bagaimana cara menangani migrasi database dalam deployment azd?
3. Strategi apa yang tersedia untuk deployment tanpa waktu henti?
4. Bagaimana cara mengelola dependensi antar layanan?
5. Apa saja pertimbangan untuk deployment multiwilayah?

### Modul 4: Validasi Pra-Deployment (Minggu 5)

#### Tujuan Pembelajaran
- Menerapkan pemeriksaan pra-deployment yang menyeluruh
- Menguasai perencanaan kapasitas dan validasi sumber daya
- Memahami pemilihan SKU dan pengoptimalan biaya
- Membangun pipeline validasi otomatis

#### Konsep Utama yang Perlu Dikuasai
- Kuota dan batas sumber daya Azure
- Kriteria pemilihan SKU dan implikasi biaya
- Skrip dan alat validasi otomatis
- Metodologi perencanaan kapasitas
- Pengujian dan pengoptimalan performa

#### Latihan Praktik

**Latihan 4.1: Perencanaan Kapasitas**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**Latihan 4.2: Validasi Pra-Penerbangan**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**Latihan 4.3: Pengoptimalan SKU**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Pertanyaan Evaluasi Mandiri
1. Faktor apa yang seharusnya memengaruhi keputusan pemilihan SKU?
2. Bagaimana cara memvalidasi ketersediaan sumber daya Azure sebelum deployment?
3. Apa saja komponen utama sistem pemeriksaan pra-penerbangan?
4. Bagaimana cara memperkirakan dan mengendalikan biaya deployment?
5. Pemantauan apa yang penting untuk perencanaan kapasitas?

### Modul 5: Pemecahan Masalah dan Debugging (Minggu 6)

#### Tujuan Pembelajaran
- Menguasai metodologi pemecahan masalah yang sistematis
- Mengembangkan keahlian dalam melakukan debugging masalah deployment yang kompleks
- Menerapkan pemantauan dan pemberitahuan yang menyeluruh
- Membangun prosedur respons insiden dan pemulihan

#### Konsep Utama yang Perlu Dikuasai
- Pola umum kegagalan deployment
- Teknik analisis dan korelasi log
- Pemantauan dan pengoptimalan performa
- Deteksi dan respons insiden keamanan
- Pemulihan bencana dan kesinambungan bisnis

#### Latihan Praktik

**Latihan 5.1: Skenario Pemecahan Masalah**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Latihan 5.2: Penerapan Pemantauan**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**Latihan 5.3: Respons Insiden**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Pertanyaan Evaluasi Mandiri
1. Bagaimana pendekatan sistematis untuk memecahkan masalah deployment azd?
2. Bagaimana cara mengorelasikan log di beberapa layanan dan sumber daya?
3. Metrik pemantauan apa yang paling penting untuk mendeteksi masalah sejak dini?
4. Bagaimana cara menerapkan prosedur pemulihan bencana yang efektif?
5. Apa saja komponen utama rencana respons insiden?

### Modul 6: Topik Lanjutan dan Praktik Terbaik (Minggu 7-8)

#### Tujuan Pembelajaran
- Menerapkan pola deployment tingkat perusahaan
- Menguasai integrasi dan otomatisasi CI/CD
- Mengembangkan templat kustom dan berkontribusi kepada komunitas
- Memahami persyaratan keamanan dan kepatuhan tingkat lanjut

#### Konsep Utama yang Perlu Dikuasai
- CI/Pola integrasi pipeline CD
- Pengembangan dan distribusi templat kustom
- Tata kelola dan kepatuhan perusahaan
- Konfigurasi jaringan dan keamanan tingkat lanjut
- Pengoptimalan performa dan pengelolaan biaya

#### Latihan Praktik

**Latihan 6.1: Integrasi CI/CD**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Latihan 6.2: Pengembangan Templat Kustom**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Latihan 6.3: Penerapan di Lingkungan Perusahaan**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Pertanyaan Evaluasi Mandiri
1. Bagaimana cara mengintegrasikan azd ke dalam alur kerja CI/CD yang sudah ada?
2. Apa saja pertimbangan utama dalam pengembangan templat kustom?
3. Bagaimana cara menerapkan tata kelola dan kepatuhan dalam deployment azd?
4. Apa praktik terbaik untuk deployment skala perusahaan?
5. Bagaimana cara berkontribusi secara efektif kepada komunitas azd?

## Proyek Praktik

### Proyek 1: Situs Web Portofolio Pribadi
**Tingkat Kesulitan**: Pemula  
**Durasi**: 1-2 minggu

Bangun dan deploy situs web portofolio pribadi menggunakan:
- Hosting situs web statis di Azure Storage
- Konfigurasi domain kustom
- Integrasi CDN untuk performa global
- Pipeline deployment otomatis

**Hasil yang Harus Diserahkan**:
- Situs web berfungsi dan telah di-deploy di Azure
- Templat azd kustom untuk deployment portofolio
- Dokumentasi proses deployment
- Analisis biaya dan rekomendasi pengoptimalan

### Proyek 2: Aplikasi Manajemen Tugas
**Tingkat Kesulitan**: Menengah  
**Durasi**: 2-3 minggu

Buat aplikasi manajemen tugas full-stack dengan:
- Frontend React yang di-deploy ke App Service
- Backend API Node.js dengan autentikasi
- Database PostgreSQL dengan migrasi
- Pemantauan Application Insights

**Hasil yang Harus Diserahkan**:
- Aplikasi lengkap dengan autentikasi pengguna
- Skema database dan skrip migrasi
- Dasbor pemantauan dan aturan pemberitahuan
- Konfigurasi deployment multi-lingkungan

### Proyek 3: Platform E-commerce Berarsitektur Microservices
**Tingkat Kesulitan**: Lanjutan  
**Durasi**: 4-6 minggu

Rancang dan implementasikan platform e-commerce berbasis microservices:
- Beberapa layanan API (katalog, pesanan, pembayaran, pengguna)
- Integrasi antrean pesan dengan Service Bus
- Cache Redis untuk pengoptimalan performa
- Pencatatan log dan pemantauan yang menyeluruh

**Contoh Referensi**: Lihat [Arsitektur Microservices](../../../examples/container-app/microservices) untuk contoh pembelajaran dua layanan dan panduan deployment. Antrean, persistensi, autentikasi, pemrosesan pembayaran, dan penguatan untuk produksi merupakan pekerjaan proyek terpisah.

**Hasil yang Harus Diserahkan**:
- Arsitektur microservices lengkap
- Pola komunikasi antar layanan
- Pengujian dan pengoptimalan performa
- Implementasi keamanan siap produksi

## Penilaian dan Sertifikasi

### Pemeriksaan Pengetahuan

Selesaikan penilaian berikut setelah setiap modul:

**Penilaian Modul 1**: Konsep dasar dan instalasi
- Pertanyaan pilihan ganda tentang konsep inti
- Tugas instalasi dan konfigurasi praktis
- Latihan deployment sederhana

**Penilaian Modul 2**: Konfigurasi dan lingkungan
- Skenario pengelolaan lingkungan
- Latihan pemecahan masalah konfigurasi
- Penerapan konfigurasi keamanan

**Penilaian Modul 3**: Deployment dan penyediaan sumber daya
- Tantangan desain infrastruktur
- Skenario deployment multi-layanan
- Latihan pengoptimalan performa

**Penilaian Modul 4**: Validasi pra-deployment
- Studi kasus perencanaan kapasitas
- Skenario pengoptimalan biaya
- Penerapan pipeline validasi

**Penilaian Modul 5**: Pemecahan masalah dan debugging
- Latihan diagnosis masalah
- Tugas penerapan pemantauan
- Simulasi respons insiden

**Penilaian Modul 6**: Topik tingkat lanjut
- CI/Desain pipeline CD
- Pengembangan templat kustom
- Skenario arsitektur perusahaan

### Proyek Capstone Akhir

Rancang dan implementasikan solusi lengkap yang menunjukkan penguasaan semua konsep:

**Persyaratan**:
- Arsitektur aplikasi bertingkat
- Beberapa lingkungan deployment
- Pemantauan dan pemberitahuan yang menyeluruh
- Penerapan keamanan dan kepatuhan
- Pengoptimalan biaya dan penyetelan performa
- Dokumentasi dan runbook lengkap

**Kriteria Evaluasi**:
- Kualitas implementasi teknis
- Kelengkapan dokumentasi
- Kepatuhan terhadap keamanan dan praktik terbaik
- Pengoptimalan performa dan biaya
- Efektivitas pemecahan masalah dan pemantauan

## Sumber Belajar dan Referensi

### Dokumentasi Resmi
- [Dokumentasi Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Dokumentasi Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)

### Sumber Daya Komunitas
- [Galeri Templat AZD](https://azure.github.io/awesome-azd/)
- [Organisasi GitHub Azure-Samples](https://github.com/Azure-Samples)
- [Repositori GitHub Azure Developer CLI](https://github.com/Azure/azure-dev)

### Lingkungan Praktik
- [Akun Gratis Azure](https://azure.microsoft.com/free/)
- [Tingkat Gratis Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Alat Tambahan
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Paket Ekstensi Azure Tools](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Rekomendasi Jadwal Belajar

### Belajar Penuh Waktu (8 minggu)
- **Minggu 1-2**: Modul 1-2 (Memulai, Konfigurasi)
- **Minggu 3-4**: Modul 3-4 (Deployment, Pra-deployment)
- **Minggu 5-6**: Modul 5-6 (Pemecahan Masalah, Topik Lanjutan)
- **Minggu 7-8**: Proyek Praktik dan Penilaian Akhir

### Belajar Paruh Waktu (16 minggu)
- **Minggu 1-4**: Modul 1 (Memulai)
- **Minggu 5-7**: Modul 2 (Konfigurasi dan Lingkungan)
- **Minggu 8-10**: Modul 3 (Deployment dan Penyediaan Sumber Daya)
- **Minggu 11-12**: Modul 4 (Validasi Pra-deployment)
- **Minggu 13-14**: Modul 5 (Pemecahan Masalah dan Debugging)
- **Minggu 15-16**: Modul 6 (Topik Lanjutan dan Penilaian)

---

## Pelacakan Kemajuan dan Kerangka Penilaian

### Daftar Periksa Penyelesaian Bab

Lacak kemajuan Anda di setiap bab dengan hasil terukur berikut:

#### 📚 Bab 1: Dasar dan Mulai Cepat
- [ ] **Instalasi Selesai**: AZD terinstal dan terverifikasi di platform Anda
- [ ] **Deployment Pertama**: Berhasil men-deploy templat todo-nodejs-mongo
- [ ] **Penyiapan Lingkungan**: Mengonfigurasi variabel lingkungan pertama
- [ ] **Navigasi Sumber Daya**: Menjelajahi sumber daya yang di-deploy di Azure Portal
- [ ] **Penguasaan Perintah**: Terbiasa menggunakan perintah AZD dasar

#### 🤖 Bab 2: Pengembangan yang Mengutamakan AI  
- [ ] **Deployment Templat AI**: Berhasil men-deploy azure-search-openai-demo
- [ ] **Implementasi RAG**: Mengonfigurasi pengindeksan dan pengambilan dokumen
- [ ] **Konfigurasi Model**: Menyiapkan beberapa model AI dengan tujuan berbeda
- [ ] **Pemantauan AI**: Menerapkan Application Insights untuk beban kerja AI
- [ ] **Pengoptimalan Performa**: Menyetel performa aplikasi AI

#### ⚙️ Bab 3: Konfigurasi dan Autentikasi
- [ ] **Penyiapan Multi-Lingkungan**: Mengonfigurasi lingkungan dev, staging, dan prod
- [ ] **Implementasi Keamanan**: Menyiapkan autentikasi identitas terkelola
- [ ] **Pengelolaan Rahasia**: Mengintegrasikan Azure Key Vault untuk data sensitif
- [ ] **Pengelolaan Parameter**: Membuat konfigurasi khusus lingkungan
- [ ] **Penguasaan Autentikasi**: Menerapkan pola akses yang aman

#### 🏗️ Bab 4: Infrastruktur sebagai Kode dan Deployment
- [ ] **Pembuatan Templat Kustom**: Membangun templat aplikasi multi-layanan
- [ ] **Penguasaan Bicep**: Membuat komponen infrastruktur modular yang dapat digunakan kembali
- [ ] **Otomatisasi Deployment**: Menerapkan hook pra-/dan pascadeployment
- [ ] **Desain Arsitektur**: Men-deploy arsitektur microservices yang kompleks
- [ ] **Pengoptimalan Templat**: Mengoptimalkan templat untuk performa dan biaya

#### 🎯 Bab 5: Solusi AI Multi-Agen
- [ ] **Tinjauan Arsitektur Ritel**: Mengidentifikasi komponen aplikasi yang belum ada serta merencanakan implementasi dan validasinya
- [ ] **Kustomisasi Agen**: Mengubah perilaku agen Customer dan Inventory
- [ ] **Penskalaan Arsitektur**: Menerapkan penyeimbangan beban dan penskalaan otomatis
- [ ] **Pemantauan Produksi**: Menyiapkan pemantauan dan pemberitahuan yang menyeluruh
- [ ] **Penyetelan Performa**: Mengoptimalkan performa sistem multi-agen

#### 🔍 Bab 6: Validasi dan Perencanaan Pra-Deployment
- [ ] **Analisis Kapasitas**: Menganalisis kebutuhan sumber daya aplikasi
- [ ] **Pengoptimalan SKU**: Memilih tingkat layanan yang hemat biaya
- [ ] **Otomatisasi Validasi**: Menerapkan skrip pemeriksaan pra-deployment
- [ ] **Perencanaan Biaya**: Membuat perkiraan biaya dan anggaran deployment
- [ ] **Penilaian Risiko**: Mengidentifikasi dan mengurangi risiko deployment

#### 🚨 Bab 7: Pemecahan Masalah dan Debugging
- [ ] **Keterampilan Diagnostik**: Berhasil melakukan debugging pada deployment yang sengaja dibuat rusak
- [ ] **Analisis Log**: Menggunakan Azure Monitor dan Application Insights secara efektif
- [ ] **Penyetelan Performa**: Mengoptimalkan aplikasi yang berkinerja lambat
- [ ] **Prosedur Pemulihan**: Menerapkan pencadangan dan pemulihan bencana
- [ ] **Penyiapan Pemantauan**: Membuat pemantauan dan pemberitahuan proaktif

#### 🏢 Bab 8: Pola Produksi dan Perusahaan
- [ ] **Keamanan Perusahaan**: Menerapkan pola keamanan yang menyeluruh
- [ ] **Kerangka Tata Kelola**: Menyiapkan Azure Policy dan pengelolaan sumber daya
- [ ] **Pemantauan Tingkat Lanjut**: Membuat dasbor dan pemberitahuan otomatis
- [ ] **CI/Integrasi CD**: Membangun pipeline deployment otomatis
- [ ] **Penerapan Kepatuhan**: Memenuhi persyaratan kepatuhan perusahaan

### Linimasa dan Tonggak Pembelajaran

#### Minggu 1-2: Membangun Dasar
- **Tonggak**: Men-deploy aplikasi AI pertama menggunakan AZD
- **Validasi**: Aplikasi berfungsi dan dapat diakses melalui URL publik
- **Keterampilan**: Alur kerja AZD dasar dan integrasi layanan AI

#### Minggu 3-4: Penguasaan Konfigurasi
- **Tonggak**: Deployment multi-lingkungan dengan autentikasi aman
- **Validasi**: Aplikasi yang sama di-deploy ke dev/staging/prod
- **Keterampilan**: Pengelolaan lingkungan dan penerapan keamanan

#### Minggu 5-6: Keahlian Infrastruktur
- **Tonggak**: Templat kustom untuk aplikasi multi-layanan yang kompleks
- **Validasi**: Templat yang dapat digunakan kembali di-deploy oleh anggota tim lain
- **Keterampilan**: Penguasaan Bicep dan otomatisasi infrastruktur

#### Minggu 7-8: Implementasi AI Tingkat Lanjut
- **Tonggak**: Solusi AI multi-agen siap produksi
- **Validasi**: Sistem menangani beban dunia nyata dengan pemantauan
- **Keterampilan**: Orkestrasi multi-agen dan pengoptimalan performa

#### Minggu 9-10: Kesiapan Produksi
- **Tonggak**: Deployment tingkat perusahaan dengan kepatuhan penuh
- **Validasi**: Lulus tinjauan keamanan dan audit pengoptimalan biaya
- **Keterampilan**: Tata kelola, pemantauan, dan CI/Integrasi CD

### Penilaian dan Sertifikasi

#### Metode Validasi Pengetahuan
1. **Penerapan Praktis**: Aplikasi yang berfungsi untuk setiap bab
2. **Tinjauan Kode**: Penilaian kualitas templat dan konfigurasi
3. **Pemecahan Masalah**: Skenario dan solusi pemecahan masalah
4. **Mengajar Sesama**: Jelaskan konsep kepada peserta didik lain
5. **Kontribusi kepada Komunitas**: Bagikan templat atau penyempurnaan

#### Hasil Pengembangan Profesional
- **Proyek Portofolio**: Latihan penerapan dan arsitektur; kesiapan produksi memerlukan implementasi dan peninjauan terpisah
- **Keterampilan Teknis**: Keahlian AZD dan penerapan AI sesuai standar industri
- **Kemampuan Pemecahan Masalah**: Pemecahan masalah dan pengoptimalan secara mandiri
- **Pengakuan Komunitas**: Partisipasi aktif dalam komunitas pengembang Azure
- **Pengembangan Karier**: Keterampilan yang dapat diterapkan langsung pada peran cloud dan AI

#### Metrik Keberhasilan
- **Tingkat Keberhasilan Penerapan**: >95% penerapan berhasil
- **Waktu Pemecahan Masalah**: <30 menit untuk masalah umum
- **Pengoptimalan Performa**: Peningkatan biaya dan performa yang dapat dibuktikan
- **Tinjauan Keamanan**: Dokumentasikan kontrol dan kekurangan yang tersisa berdasarkan persyaratan organisasi Anda; penyelesaian kursus tidak menyatakan kepatuhan
- **Transfer Pengetahuan**: Kemampuan membimbing pengembang lain

### Pembelajaran Berkelanjutan dan Keterlibatan Komunitas

#### Ikuti Perkembangan Terkini
- **Pembaruan Azure**: Ikuti catatan rilis Azure Developer CLI
- **Acara Komunitas**: Ikut serta dalam acara pengembang Azure dan AI
- **Dokumentasi**: Berkontribusi pada dokumentasi dan contoh komunitas
- **Siklus Umpan Balik**: Berikan umpan balik tentang konten kursus dan layanan Azure

#### Pengembangan Karier
- **Jaringan Profesional**: Terhubung dengan pakar Azure dan AI
- **Kesempatan Berbicara**: Presentasikan hal yang telah dipelajari di konferensi atau pertemuan komunitas
- **Kontribusi Sumber Terbuka**: Berkontribusi pada templat dan alat AZD
- **Pendampingan**: Bimbing pengembang lain dalam perjalanan belajar AZD mereka

---

**Navigasi Bab:**
- **📚 Beranda Kursus**: [AZD untuk Pemula](../README.md)
- **📖 Mulai Belajar**: [Bab 1: Dasar dan Mulai Cepat](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Pelacakan Kemajuan**: Lacak kemajuan Anda dalam sistem pembelajaran komprehensif 8 bab
- **🤝 Komunitas**: [Discord Azure](https://discord.gg/microsoft-azure) untuk dukungan dan diskusi

**Pelacakan Kemajuan Belajar**: Gunakan panduan terstruktur ini untuk menguasai Azure Developer CLI melalui pembelajaran praktis bertahap dengan hasil yang terukur serta manfaat pengembangan profesional.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->