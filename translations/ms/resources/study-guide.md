# Panduan Belajar - Objektif Pembelajaran Komprehensif

**Navigasi Laluan Pembelajaran**
- **📚 Laman Utama Kursus**: [AZD untuk Pemula](../README.md)
- **📖 Mula Belajar**: [Bab 1: Asas & Mula Pantas](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Penjejakan Kemajuan**: [Penyiapan Kursus](../README.md#-course-completion--certification)

## Pengenalan

Panduan belajar komprehensif ini menyediakan objektif pembelajaran berstruktur, konsep utama, latihan amali dan bahan penilaian untuk membantu anda menguasai Azure Developer CLI (azd). Gunakan panduan ini untuk menjejaki kemajuan anda dan memastikan anda telah merangkumi semua topik penting.

## Matlamat Pembelajaran

Dengan melengkapkan panduan belajar ini, anda akan dapat:
- Menguasai semua konsep asas dan lanjutan Azure Developer CLI
- Membangunkan kemahiran praktikal dalam menggunakan dan mengurus aplikasi Azure
- Membina keyakinan untuk menyelesaikan masalah dan mengoptimumkan penggunaan
- Memahami amalan penggunaan sedia produksi dan pertimbangan keselamatan

## Hasil Pembelajaran

Selepas melengkapkan semua bahagian panduan belajar ini, anda akan dapat:
- Mereka bentuk, menggunakan dan mengurus seni bina aplikasi lengkap menggunakan azd
- Melaksanakan strategi pemantauan, keselamatan dan pengoptimuman kos yang komprehensif
- Menyelesaikan masalah penggunaan yang rumit secara kendiri
- Mencipta templat tersuai dan menyumbang kepada komuniti azd

## Struktur Pembelajaran 8 Bab

Gunakan [rekod pengesahan sampel bertarikh](../examples/VALIDATION.md) bersama-sama dengan
panduan ini. Asas rujukan Disembernya ialah **azd 1.40.2**; ; minimum untuk himpunan Foundry ialah
**1.37.0** dan bukan dakwaan bahawa itu versi terkini. Ujian asap ialah semakan ringkas
terhadap perkhidmatan sebenar yang sedang berjalan, seperti respons kesihatannya. Binaan yang berjaya
sahaja tidak membuktikan bahawa perkhidmatan itu berjaya digunakan atau berfungsi.

Mulakan dengan [laluan pembelajaran aplikasi setempat](../examples/README.md#recommended-learning-path).
Gunakan input yang dijana dan pengesahan identiti Microsoft Entra, bukan kunci API
yang disimpan atau data pelanggan sebenar. Rangka asas runcit dan projek luaran mempunyai
had pelaksanaan, rangkaian pakej dan penggunaan yang berasingan; gunakan bukti
yang direkodkan untuk memilih latihan, dan jangan anggap setiap contoh
sedia dijalankan tanpa perubahan.

### Bab 1: Asas & Mula Pantas (Minggu 1)
**Tempoh**: 75-120 minit termasuk penggunaan pertama | **Kerumitan**: ⭐

#### Objektif Pembelajaran
- Memahami konsep teras dan istilah Azure Developer CLI
- Berjaya memasang dan mengkonfigurasi AZD pada platform pembangunan anda
- Menggunakan aplikasi pertama anda dengan templat sedia ada
- Menggunakan antara muka baris perintah AZD dengan berkesan

#### Konsep Utama untuk Dikuasai
- Struktur dan komponen projek AZD (azure.yaml, infra/, src/)
- Aliran kerja penggunaan berasaskan templat
- Asas konfigurasi persekitaran
- Pengurusan kumpulan sumber dan langganan

#### Latihan Amali
1. **Pengesahan Pemasangan**: Pasang AZD dan sahkan dengan `azd version`
2. **Penggunaan Pertama**: Gunakan [API Flask setempat](../../../examples/container-app/simple-flask-api) dan sahkan respons kesihatan serta CRUD-nya; jangan mulakan daripada templat todo yang telah diarkibkan
3. **Persediaan Persekitaran**: Konfigurasikan pemboleh ubah persekitaran pertama anda
4. **Penerokaan Sumber**: Layari sumber yang telah digunakan dalam Azure Portal
5. **Persekitaran Pembangunan**: Semak `azd version` dalam [bekas pembangunan](../docs/chapter-01-foundation/dev-containers.md); bezakan kejayaan pembinaan imej daripada persediaan selepas penciptaan dan permulaan interaktif
6. **Pengesahan Pembersihan**: Semak `azd down` untuk persekitaran pilihan anda dan sahkan sumbernya telah hilang; jangan automatik mengosongkan atau memadam projek yang digunakan semula

#### Soalan Penilaian
- Apakah komponen teras projek AZD?
- Bagaimanakah anda memulakan projek baharu daripada templat?
- Apakah perbezaan antara `azd up` dan `azd deploy`?
- Bagaimanakah anda mengurus berbilang persekitaran dengan AZD?

---

### Bab 2: Pembangunan Berteraskan AI (Minggu 2)
**Tempoh**: 4-5 jam termasuk bengkel | **Kerumitan**: ⭐⭐

#### Objektif Pembelajaran
- Mengintegrasikan perkhidmatan Microsoft Foundry dengan aliran kerja AZD
- Gunakan `microsoft.foundry` himpunan GA dengan AZD 1.37.0+ untuk pembangunan ejen terhos
- Menggunakan dan mengkonfigurasi aplikasi berkuasa AI
- Memahami RAG (Penjanaan Diperkukuh Pengambilan) corak pelaksanaan
- Mengurus penggunaan dan penskalaan model AI

#### Konsep Utama untuk Dikuasai
- Integrasi perkhidmatan Microsoft Foundry Models dan pengurusan API
- Konfigurasi AI Search dan pengindeksan vektor
- Strategi penggunaan model dan perancangan kapasiti
- Pemantauan aplikasi AI dan pengoptimuman prestasi
- Local Agent Inspector berbanding jejak awan, penggunaan kod sumber dan aset penilaian dalam kawalan versi

#### Latihan Amali
1. **Sembang Tanpa Kata Laluan**: Ikuti [CLI sembang setempat](../../../examples/azure-openai-chat) untuk menyediakan sumber khususnya dan mengesahkan respons sintetik serta sejarah perbualan
2. **Projek RAG Pilihan**: Semak [pelan penggunaan Search + OpenAI](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) sebelum mengindeks dokumen yang dijana; binaan imej bahagian belakangnya tidak mengesahkan keseluruhan aplikasi
3. **Konfigurasi Model**: Sediakan beberapa model AI untuk tujuan berbeza
4. **Pemantauan AI**: Laksanakan Application Insights untuk beban kerja AI
5. **Ejen Terhos GA**: Ikuti [panduan langkah demi langkah ejen terhos](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); bandingkan respons setempat dan awan, semak hasil penilaian dan sahkan pemilikan pembersihan

#### Soalan Penilaian
- Bagaimanakah anda mengkonfigurasi perkhidmatan Microsoft Foundry Models dalam templat AZD?
- Apakah komponen utama seni bina RAG?
- Bagaimanakah anda mengurus kapasiti dan penskalaan model AI?
- Metrik pemantauan manakah yang penting untuk aplikasi AI?
- Sambungan manakah yang disertakan dalam `microsoft.foundry`, dan mengapakah penilaian dipasang secara berasingan?
- Mengapakah ujian ejen setempat masih dikenakan caj model Azure?
- Apakah yang `azd down` tinggalkan apabila anda menggunakan semula projek Foundry sedia ada?
- Mengapakah CLI sembang setempat yang berfungsi tidak membuktikan bahawa aplikasi ejen terhos atau RAG telah digunakan?

---

### Bab 3: Konfigurasi & Pengesahan (Minggu 3)
**Tempoh**: 90-150 minit termasuk latihan integrasi | **Kerumitan**: ⭐⭐

#### Objektif Pembelajaran
- Menguasai strategi konfigurasi dan pengurusan persekitaran
- Melaksanakan corak pengesahan selamat dan identiti terurus
- Menyusun sumber dengan konvensyen penamaan yang betul
- Mengkonfigurasi penggunaan berbilang persekitaran (dev, staging, prod)

#### Konsep Utama untuk Dikuasai
- Hierarki persekitaran dan keutamaan konfigurasi
- Identiti terurus dan pengesahan prinsipal perkhidmatan
- Integrasi Key Vault untuk pengurusan rahsia
- Pengurusan parameter khusus persekitaran

#### Latihan Amali
1. **Persediaan Berbilang Persekitaran**: Konfigurasikan persekitaran dev, staging dan prod
2. **Konfigurasi Keselamatan**: Laksanakan pengesahan identiti terurus
3. **Pengurusan Rahsia**: Integrasikan Azure Key Vault untuk data sensitif
4. **Pengurusan Parameter**: Cipta konfigurasi khusus persekitaran

#### Soalan Penilaian
- Bagaimanakah anda mengkonfigurasi persekitaran yang berbeza dengan AZD?
- Apakah faedah menggunakan identiti terurus berbanding prinsipal perkhidmatan?
- Bagaimanakah anda mengurus rahsia aplikasi dengan selamat?
- Apakah hierarki konfigurasi dalam AZD?

---

### Bab 4: Infrastruktur sebagai Kod & Penggunaan (Minggu 4-5)
**Tempoh**: 2-3 jam membaca; peruntukkan masa tambahan untuk penggunaan | **Kerumitan**: ⭐⭐⭐

#### Objektif Pembelajaran
- Mencipta dan menyesuaikan templat infrastruktur Bicep
- Melaksanakan corak dan aliran kerja penggunaan lanjutan
- Memahami strategi peruntukan sumber
- Mereka bentuk seni bina berbilang perkhidmatan yang boleh diskala

- Menggunakan aplikasi berbekas dengan Azure Container Apps dan AZD


#### Konsep Utama untuk Dikuasai
- Struktur templat Bicep dan amalan terbaik
- Kebergantungan sumber dan susunan penggunaan
- Fail parameter dan modulariti templat
- Hook tersuai dan automasi penggunaan
- Corak penggunaan aplikasi kontena (mula pantas, produksi, perkhidmatan mikro)

#### Latihan Amali
1. **Penciptaan Templat Tersuai**: Bina templat aplikasi berbilang perkhidmatan
2. **Penguasaan Bicep**: Cipta komponen infrastruktur modular yang boleh digunakan semula
3. **Automasi Penggunaan**: Laksanakan hook pra/dan pasca penggunaan
4. **Reka Bentuk Seni Bina**: Gunakan seni bina perkhidmatan mikro yang kompleks
5. **Penggunaan Aplikasi Kontena**: Gunakan [Simple Flask API](../../../examples/container-app/simple-flask-api) dan [Microservices Architecture](../../../examples/container-app/microservices) contoh menggunakan AZD

#### Soalan Penilaian
- Bagaimanakah anda mencipta templat Bicep tersuai untuk AZD?
- Apakah amalan terbaik untuk menyusun kod infrastruktur?
- Bagaimanakah anda mengendalikan kebergantungan sumber dalam templat?
- Corak penggunaan manakah yang menyokong kemas kini tanpa masa henti?

---

### Bab 5: Penyelesaian AI Berbilang Ejen (Minggu 6-7)
**Tempoh**: 2-3 jam | **Kerumitan**: ⭐⭐⭐⭐

#### Objektif Pembelajaran
- Mereka bentuk dan melaksanakan seni bina AI berbilang ejen
- Mengatur penyelarasan dan komunikasi ejen
- Mengenal pasti kerja pelaksanaan dan pemantauan yang diperlukan sebelum produksi
- Memahami pengkhususan ejen dan corak aliran kerja
- Mengintegrasikan perkhidmatan mikro berbekas sebagai sebahagian daripada penyelesaian berbilang ejen

#### Konsep Utama untuk Dikuasai
- Corak seni bina berbilang ejen dan prinsip reka bentuk
- Protokol komunikasi ejen dan aliran data
- Strategi pengimbangan beban dan penskalaan untuk ejen AI
- Pemantauan produksi bagi sistem berbilang ejen
- Komunikasi antara perkhidmatan dalam persekitaran berbekas

#### Latihan Amali
1. **Semakan Seni Bina Runcit**: Analisis pelan tindakan runcit dan kenal pasti komponen aplikasi yang mesti dilaksanakan sebelum penggunaan
2. **Reka Bentuk Ejen**: Tentukan tingkah laku ejen Customer dan Inventory sebagai kerja pelaksanaan; kontena runcit tidak mengandungi kod ejen
3. **Penskalaan Seni Bina**: Rangka ujian pengimbangan beban dan failover dan bukannya menganggap ujian tersebut telah disediakan
4. **Pemantauan Produksi**: Tentukan keperluan pemantauan dan amaran; peruntukan Application Insights tidak melengkapkan aplikasi dengan instrumentasi
5. **Integrasi Perkhidmatan Mikro**: Kembangkan contoh [Microservices Architecture](../../../examples/container-app/microservices) untuk menyokong aliran kerja berasaskan ejen
6. **Ujian Asap Model Pilihan**: Semak [pemeriksa inferens sintetik](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) runcit selepas peruntukan diluluskan secara berasingan; keempat-empat penggunaan diperlukan dan inferens model bukan ujian ejen hujung ke hujung

#### Soalan Penilaian
- Bagaimanakah anda mereka bentuk corak komunikasi berbilang ejen yang berkesan?
- Apakah pertimbangan utama untuk menskalakan beban kerja ejen AI?
- Bagaimanakah anda memantau dan menyahpepijat sistem AI berbilang ejen?
- Corak produksi apakah yang memastikan kebolehpercayaan ejen AI?

---

### Bab 6: Pengesahan & Perancangan Sebelum Penggunaan (Minggu 8)
**Tempoh**: 2-4 jam membaca; peruntukkan masa tambahan untuk makmal yang disesuaikan | **Kerumitan**: ⭐⭐

#### Objektif Pembelajaran
- Melakukan perancangan kapasiti dan pengesahan sumber yang menyeluruh
- Memilih SKU Azure yang optimum untuk keberkesanan kos
- Melaksanakan semakan awal automatik dan pengesahan
- Merancang penggunaan dengan strategi pengoptimuman kos

#### Konsep Utama untuk Dikuasai
- Kuota sumber Azure dan had kapasiti
- Kriteria pemilihan SKU dan pengoptimuman kos
- Skrip pengesahan dan ujian automatik
- Perancangan penggunaan dan penilaian risiko

#### Latihan Amali
1. **Analisis Kapasiti**: Analisis keperluan sumber untuk aplikasi anda
2. **Pengoptimuman SKU**: Bandingkan dan pilih peringkat perkhidmatan yang menjimatkan kos
3. **Automasi Pengesahan**: Laksanakan skrip semakan sebelum penggunaan
4. **Perancangan Kos**: Sediakan anggaran kos dan belanjawan penggunaan

#### Soalan Penilaian
- Bagaimanakah anda mengesahkan kapasiti Azure sebelum penggunaan?
- Faktor apakah yang mempengaruhi keputusan pemilihan SKU?
- Bagaimanakah anda mengautomasikan pengesahan sebelum penggunaan?
- Strategi apakah yang membantu mengoptimumkan kos penggunaan?
- Mengapakah pengesahan ARM dan kuota model yang tersedia boleh lulus walaupun perkhidmatan masih menolak peruntukan?
- Apakah yang patut anda lakukan apabila Azure melaporkan sekatan peruntukan pada peringkat akaun dan bukannya kekurangan kapasiti?

---

### Bab 7: Penyelesaian Masalah & Penyahpepijatan (Minggu 9)
**Tempoh**: 1-1.5 jam | **Kerumitan**: ⭐⭐

#### Objektif Pembelajaran
- Membangunkan pendekatan penyahpepijatan yang sistematik untuk penggunaan AZD
- Menyelesaikan masalah penggunaan dan konfigurasi yang lazim
- Menyahpepijat masalah khusus AI dan isu prestasi
- Melaksanakan pemantauan dan amaran untuk mengesan masalah secara proaktif

#### Konsep Utama untuk Dikuasai
- Teknik diagnostik dan strategi pengelogan
- Corak kegagalan lazim dan penyelesaiannya
- Pemantauan dan pengoptimuman prestasi
- Prosedur tindak balas insiden dan pemulihan

#### Latihan Amali
1. **Kemahiran Diagnostik**: Berlatih menggunakan penggunaan yang sengaja dirosakkan
2. **Analisis Log**: Gunakan Azure Monitor dan Application Insights dengan berkesan
3. **Penalaan Prestasi**: Optimumkan aplikasi yang berprestasi perlahan
4. **Prosedur Pemulihan**: Laksanakan sandaran dan pemulihan bencana
5. **Pengendalian Kegagalan yang Selamat**: Redaksikan diagnostik peribadi; hentikan proses dan hubungi sokongan Azure jika berlaku sekatan peruntukan di pihak perkhidmatan, bukannya menukar identiti, rantau atau API untuk memintasnya

#### Soalan Penilaian
- Apakah kegagalan penggunaan AZD yang paling lazim?
- Bagaimanakah anda menyahpepijat masalah pengesahan dan kebenaran?
- Strategi pemantauan apakah yang membantu mencegah masalah produksi?
- Bagaimanakah anda mengoptimumkan prestasi aplikasi dalam Azure?

---

### Bab 8: Corak Produksi & Perusahaan (Minggu 10-11)
**Tempoh**: 2-3 jam | **Kerumitan**: ⭐⭐⭐⭐

#### Objektif Pembelajaran
- Melaksanakan strategi penggunaan gred perusahaan
- Mereka bentuk corak keselamatan dan rangka kerja pematuhan
- Mewujudkan pemantauan, tadbir urus dan pengurusan kos
- Mencipta saluran paip CI/CD dengan integrasi AZD
- Menggunakan amalan terbaik untuk penggunaan aplikasi kontena produksi (keselamatan, pemantauan, kos, CI/CD)

#### Konsep Utama untuk Dikuasai
- Keperluan keselamatan dan pematuhan perusahaan
- Rangka kerja tadbir urus dan pelaksanaan dasar
- Pemantauan lanjutan dan pengurusan kos
- CI/CD serta integrasi dan saluran paip penggunaan automatik
- Strategi penggunaan blue-green dan canary untuk beban kerja berbekas

#### Latihan Amali
1. **Keselamatan Perusahaan**: Laksanakan corak keselamatan yang menyeluruh
2. **Rangka Kerja Tadbir Urus**: Sediakan Azure Policy dan pengurusan sumber
3. **Pemantauan Lanjutan**: Cipta papan pemuka dan amaran automatik
4. **CI/Integrasi CD**: Bina saluran paip penggunaan automatik
5. **Aplikasi Kontena Pengeluaran**: Terapkan keselamatan, pemantauan dan pengoptimuman kos pada [Seni Bina Mikrop Perkhidmatan](../../../examples/container-app/microservices) contoh

#### Soalan Penilaian
- Bagaimanakah anda melaksanakan keselamatan perusahaan dalam penggunaan AZD?
- Apakah corak tadbir urus yang memastikan pematuhan dan kawalan kos?
- Bagaimanakah anda mereka bentuk pemantauan berskala untuk sistem pengeluaran?
- Apakah corak CI/CD yang paling sesuai dengan aliran kerja AZD?

#### Objektif Pembelajaran
- Memahami asas dan konsep teras Azure Developer CLI
- Berjaya memasang dan mengkonfigurasi azd dalam persekitaran pembangunan anda
- Melengkapkan penggunaan pertama anda menggunakan templat sedia ada
- Menelusuri struktur projek azd dan memahami komponen utamanya

#### Konsep Utama untuk Dikuasai
- Templat, persekitaran dan perkhidmatan
- Struktur konfigurasi azure.yaml
- Perintah asas azd (init, up, down, deploy)
- Prinsip Infrastructure as Code
- Pengesahan dan kebenaran Azure

#### Latihan Amali

**Latihan 1.1: Pemasangan dan Persediaan**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**Latihan 1.2: Penggunaan Pertama**
```text
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
```

**Latihan 1.3: Analisis Struktur Projek**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Soalan Penilaian Kendiri
1. Apakah tiga konsep teras seni bina azd?
2. Apakah tujuan fail azure.yaml?
3. Bagaimanakah persekitaran membantu mengurus sasaran penggunaan yang berbeza?
4. Apakah kaedah pengesahan yang boleh digunakan dengan azd?
5. Apakah yang berlaku apabila anda menjalankan `azd up` buat kali pertama?

---

## Penjejakan Kemajuan dan Rangka Kerja Penilaian
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**Latihan 2.2: Konfigurasi Lanjutan**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**Latihan 2.3: Konfigurasi Keselamatan**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Soalan Penilaian Kendiri
1. Bagaimanakah azd mengendalikan keutamaan pemboleh ubah persekitaran?
2. Apakah itu cangkuk penggunaan dan bilakah anda patut menggunakannya?
3. Bagaimanakah anda mengkonfigurasi SKU yang berbeza untuk persekitaran yang berbeza?
4. Apakah implikasi keselamatan bagi kaedah pengesahan yang berbeza?
5. Bagaimanakah anda mengurus rahsia dan data konfigurasi sensitif?

### Modul 3: Penggunaan dan Peruntukan (Minggu 4)

#### Objektif Pembelajaran
- Menguasai aliran kerja penggunaan dan amalan terbaik
- Memahami Infrastructure as Code menggunakan templat Bicep
- Melaksanakan seni bina berbilang perkhidmatan yang kompleks
- Mengoptimumkan prestasi dan kebolehpercayaan penggunaan

#### Konsep Utama untuk Dikuasai
- Struktur dan modul templat Bicep
- Kebergantungan dan susunan sumber
- Strategi penggunaan (blue-green, kemas kini berperingkat)
- Penggunaan berbilang rantau
- Migrasi pangkalan data dan pengurusan data

#### Latihan Amali

**Latihan 3.1: Infrastruktur Tersuai**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Latihan 3.2: Aplikasi Berbilang Perkhidmatan**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Latihan 3.3: Integrasi Pangkalan Data**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Soalan Penilaian Kendiri
1. Apakah kelebihan menggunakan Bicep berbanding templat ARM?
2. Bagaimanakah anda mengendalikan migrasi pangkalan data dalam penggunaan azd?
3. Apakah strategi yang tersedia untuk penggunaan tanpa masa henti?
4. Bagaimanakah anda mengurus kebergantungan antara perkhidmatan?
5. Apakah pertimbangan untuk penggunaan berbilang rantau?

### Modul 4: Pengesahan Sebelum Penggunaan (Minggu 5)

#### Objektif Pembelajaran
- Melaksanakan pemeriksaan menyeluruh sebelum penggunaan
- Menguasai perancangan kapasiti dan pengesahan sumber
- Memahami pemilihan SKU dan pengoptimuman kos
- Membina saluran pengesahan automatik

#### Konsep Utama untuk Dikuasai
- Kuota dan had sumber Azure
- Kriteria pemilihan SKU dan implikasi kos
- Skrip dan alatan pengesahan automatik
- Kaedah perancangan kapasiti
- Ujian dan pengoptimuman prestasi

#### Latihan Amali

**Latihan 4.1: Perancangan Kapasiti**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**Latihan 4.2: Pengesahan Sebelum Pelancaran**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**Latihan 4.3: Pengoptimuman SKU**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Soalan Penilaian Kendiri
1. Apakah faktor yang patut mempengaruhi keputusan pemilihan SKU?
2. Bagaimanakah anda mengesahkan ketersediaan sumber Azure sebelum penggunaan?
3. Apakah komponen utama sistem pemeriksaan sebelum pelancaran?
4. Bagaimanakah anda menganggarkan dan mengawal kos penggunaan?
5. Apakah pemantauan yang penting untuk perancangan kapasiti?

### Modul 5: Penyelesaian Masalah dan Penyahpepijatan (Minggu 6)

#### Objektif Pembelajaran
- Menguasai kaedah penyelesaian masalah yang sistematik
- Membangunkan kepakaran dalam penyahpepijatan isu penggunaan yang kompleks
- Melaksanakan pemantauan dan pemberitahuan yang menyeluruh
- Membina prosedur tindak balas insiden dan pemulihan

#### Konsep Utama untuk Dikuasai
- Corak kegagalan penggunaan yang lazim
- Teknik analisis dan perkaitan log
- Pemantauan dan pengoptimuman prestasi
- Pengesanan dan tindak balas insiden keselamatan
- Pemulihan bencana dan kesinambungan perniagaan

#### Latihan Amali

**Latihan 5.1: Senario Penyelesaian Masalah**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Latihan 5.2: Pelaksanaan Pemantauan**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**Latihan 5.3: Tindak Balas Insiden**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Soalan Penilaian Kendiri
1. Apakah pendekatan sistematik untuk menyelesaikan masalah penggunaan azd?
2. Bagaimanakah anda mengaitkan log merentas berbilang perkhidmatan dan sumber?
3. Metrik pemantauan manakah yang paling penting untuk mengesan masalah lebih awal?
4. Bagaimanakah anda melaksanakan prosedur pemulihan bencana yang berkesan?
5. Apakah komponen utama pelan tindak balas insiden?

### Modul 6: Topik Lanjutan dan Amalan Terbaik (Minggu 7-8)

#### Objektif Pembelajaran
- Melaksanakan corak penggunaan bertaraf perusahaan
- Menguasai integrasi CI/CD dan automasi
- Membangunkan templat tersuai dan menyumbang kepada komuniti
- Memahami keperluan keselamatan dan pematuhan lanjutan

#### Konsep Utama untuk Dikuasai
- CI/Corak integrasi saluran paip CD
- Pembangunan dan pengedaran templat tersuai
- Tadbir urus dan pematuhan perusahaan
- Konfigurasi rangkaian dan keselamatan lanjutan
- Pengoptimuman prestasi dan pengurusan kos

#### Latihan Amali

**Latihan 6.1: Integrasi CI/CD**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Latihan 6.2: Pembangunan Templat Tersuai**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Latihan 6.3: Pelaksanaan Perusahaan**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Soalan Penilaian Kendiri
1. Bagaimanakah anda mengintegrasikan azd ke dalam aliran kerja CI/CD sedia ada?
2. Apakah pertimbangan utama untuk pembangunan templat tersuai?
3. Bagaimanakah anda melaksanakan tadbir urus dan pematuhan dalam penggunaan azd?
4. Apakah amalan terbaik untuk penggunaan berskala perusahaan?
5. Bagaimanakah anda menyumbang dengan berkesan kepada komuniti azd?

## Projek Praktikal

### Projek 1: Laman Web Portfolio Peribadi
**Tahap Kerumitan**: Pemula  
**Tempoh**: 1-2 minggu

Bina dan gunakan laman web portfolio peribadi menggunakan:
- Pengehosan laman web statik pada Azure Storage
- Konfigurasi domain tersuai
- Integrasi CDN untuk prestasi global
- Saluran paip penggunaan automatik

**Hasil Serahan**:
- Laman web berfungsi yang digunakan pada Azure
- Templat azd tersuai untuk penggunaan portfolio
- Dokumentasi proses penggunaan
- Analisis kos dan cadangan pengoptimuman

### Projek 2: Aplikasi Pengurusan Tugasan
**Tahap Kerumitan**: Pertengahan  
**Tempoh**: 2-3 minggu

Cipta aplikasi pengurusan tugasan tindanan penuh dengan:
- Bahagian hadapan React yang digunakan ke App Service
- Bahagian belakang API Node.js dengan pengesahan
- Pangkalan data PostgreSQL dengan migrasi
- Pemantauan Application Insights

**Hasil Serahan**:
- Aplikasi lengkap dengan pengesahan pengguna
- Skema pangkalan data dan skrip migrasi
- Papan pemuka pemantauan dan peraturan pemberitahuan
- Konfigurasi penggunaan berbilang persekitaran

### Projek 3: Platform E-dagang Mikrop Perkhidmatan
**Tahap Kerumitan**: Lanjutan  
**Tempoh**: 4-6 minggu

Reka bentuk dan laksanakan platform e-dagang berasaskan mikrop perkhidmatan:
- Berbilang perkhidmatan API (katalog, pesanan, pembayaran, pengguna)
- Integrasi baris gilir mesej dengan Service Bus
- Cache Redis untuk pengoptimuman prestasi
- Pengelogan dan pemantauan menyeluruh

**Contoh Rujukan**: Lihat [Seni Bina Mikrop Perkhidmatan](../../../examples/container-app/microservices) untuk contoh pembelajaran dua perkhidmatan dan panduan penggunaan. Baris gilir, penyimpanan berterusan, pengesahan, pemprosesan pembayaran dan pengukuhan untuk pengeluaran ialah kerja projek yang berasingan.

**Hasil Serahan**:
- Seni bina mikrop perkhidmatan yang lengkap
- Corak komunikasi antara perkhidmatan
- Ujian dan pengoptimuman prestasi
- Pelaksanaan keselamatan sedia untuk pengeluaran

## Penilaian dan Pensijilan

### Ujian Pengetahuan

Lengkapkan penilaian ini selepas setiap modul:

**Penilaian Modul 1**: Konsep asas dan pemasangan
- Soalan aneka pilihan tentang konsep teras
- Tugasan pemasangan dan konfigurasi praktikal
- Latihan penggunaan mudah

**Penilaian Modul 2**: Konfigurasi dan persekitaran
- Senario pengurusan persekitaran
- Latihan penyelesaian masalah konfigurasi
- Pelaksanaan konfigurasi keselamatan

**Penilaian Modul 3**: Penggunaan dan peruntukan
- Cabaran reka bentuk infrastruktur
- Senario penggunaan berbilang perkhidmatan
- Latihan pengoptimuman prestasi

**Penilaian Modul 4**: Pengesahan sebelum penggunaan
- Kajian kes perancangan kapasiti
- Senario pengoptimuman kos
- Pelaksanaan saluran paip pengesahan

**Penilaian Modul 5**: Penyelesaian masalah dan penyahpepijatan
- Latihan diagnosis masalah
- Tugasan pelaksanaan pemantauan
- Simulasi tindak balas insiden

**Penilaian Modul 6**: Topik lanjutan
- CI/Reka bentuk saluran paip CD
- Pembangunan templat tersuai
- Senario seni bina perusahaan

### Projek Kemuncak Akhir

Reka bentuk dan laksanakan penyelesaian lengkap yang menunjukkan penguasaan semua konsep:

**Keperluan**:
- Seni bina aplikasi berbilang tingkat
- Berbilang persekitaran penggunaan
- Pemantauan dan pemberitahuan menyeluruh
- Pelaksanaan keselamatan dan pematuhan
- Pengoptimuman kos dan penalaan prestasi
- Dokumentasi dan buku panduan operasi yang lengkap

**Kriteria Penilaian**:
- Kualiti pelaksanaan teknikal
- Kelengkapan dokumentasi
- Pematuhan terhadap keselamatan dan amalan terbaik
- Pengoptimuman prestasi dan kos
- Keberkesanan penyelesaian masalah dan pemantauan

## Sumber Pembelajaran dan Rujukan

### Dokumentasi Rasmi
- [Dokumentasi Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Dokumentasi Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Pusat Seni Bina Azure](https://learn.microsoft.com/en-us/azure/architecture/)

### Sumber Komuniti
- [Galeri Templat AZD](https://azure.github.io/awesome-azd/)
- [Organisasi GitHub Azure-Samples](https://github.com/Azure-Samples)
- [Repositori GitHub Azure Developer CLI](https://github.com/Azure/azure-dev)

### Persekitaran Latihan
- [Akaun Percuma Azure](https://azure.microsoft.com/free/)
- [Peringkat Percuma Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Alat Tambahan
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Pek Sambungan Azure Tools](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Cadangan Jadual Pembelajaran

### Pembelajaran Sepenuh Masa (8 minggu)
- **Minggu 1-2**: Modul 1-2 (Bermula, Konfigurasi)
- **Minggu 3-4**: Modul 3-4 (Penggunaan, Sebelum penggunaan)
- **Minggu 5-6**: Modul 5-6 (Penyelesaian Masalah, Topik Lanjutan)
- **Minggu 7-8**: Projek Praktikal dan Penilaian Akhir

### Pembelajaran Separuh Masa (16 minggu)
- **Minggu 1-4**: Modul 1 (Bermula)
- **Minggu 5-7**: Modul 2 (Konfigurasi dan Persekitaran)
- **Minggu 8-10**: Modul 3 (Penggunaan dan Peruntukan)
- **Minggu 11-12**: Modul 4 (Pengesahan Sebelum Penggunaan)
- **Minggu 13-14**: Modul 5 (Penyelesaian Masalah dan Penyahpepijatan)
- **Minggu 15-16**: Modul 6 (Topik Lanjutan dan Penilaian)

---

## Penjejakan Kemajuan dan Rangka Kerja Penilaian

### Senarai Semak Penyelesaian Bab

Jejaki kemajuan anda bagi setiap bab dengan hasil yang boleh diukur ini:

#### 📚 Bab 1: Asas dan Mula Pantas
- [ ] **Pemasangan Selesai**: AZD dipasang dan disahkan pada platform anda
- [ ] **Penggunaan Pertama**: Templat todo-nodejs-mongo berjaya digunakan
- [ ] **Persediaan Persekitaran**: Pemboleh ubah persekitaran pertama dikonfigurasikan
- [ ] **Penerokaan Sumber**: Meneroka sumber yang digunakan dalam Azure Portal
- [ ] **Penguasaan Perintah**: Mahir menggunakan perintah AZD asas

#### 🤖 Bab 2: Pembangunan Berteraskan AI  
- [ ] **Penggunaan Templat AI**: azure-search-openai-demo berjaya digunakan
- [ ] **Pelaksanaan RAG**: Pengindeksan dan pengambilan dokumen dikonfigurasikan
- [ ] **Konfigurasi Model**: Menyediakan berbilang model AI dengan tujuan yang berbeza
- [ ] **Pemantauan AI**: Application Insights dilaksanakan untuk beban kerja AI
- [ ] **Pengoptimuman Prestasi**: Prestasi aplikasi AI ditala

#### ⚙️ Bab 3: Konfigurasi dan Pengesahan
- [ ] **Persediaan Berbilang Persekitaran**: Persekitaran dev, staging dan prod dikonfigurasikan
- [ ] **Pelaksanaan Keselamatan**: Pengesahan identiti terurus disediakan
- [ ] **Pengurusan Rahsia**: Azure Key Vault diintegrasikan untuk data sensitif
- [ ] **Pengurusan Parameter**: Konfigurasi khusus persekitaran diwujudkan
- [ ] **Penguasaan Pengesahan**: Corak akses selamat dilaksanakan

#### 🏗️ Bab 4: Infrastructure as Code dan Penggunaan
- [ ] **Penciptaan Templat Tersuai**: Templat aplikasi berbilang perkhidmatan dibina
- [ ] **Penguasaan Bicep**: Komponen infrastruktur modular dan boleh digunakan semula diwujudkan
- [ ] **Automasi Penggunaan**: Cangkuk sebelum/dan selepas penggunaan dilaksanakan
- [ ] **Reka Bentuk Seni Bina**: Seni bina mikrop perkhidmatan yang kompleks digunakan
- [ ] **Pengoptimuman Templat**: Templat dioptimumkan untuk prestasi dan kos

#### 🎯 Bab 5: Penyelesaian AI Berbilang Ejen
- [ ] **Semakan Seni Bina Peruncitan**: Komponen aplikasi yang tiada dikenal pasti dan pelaksanaan serta pengesahannya dirancang
- [ ] **Penyesuaian Ejen**: Tingkah laku ejen Customer dan Inventory diubah suai
- [ ] **Penskalaan Seni Bina**: Pengimbangan beban dan penskalaan automatik dilaksanakan
- [ ] **Pemantauan Pengeluaran**: Pemantauan menyeluruh dan pemberitahuan disediakan
- [ ] **Penalaan Prestasi**: Prestasi sistem berbilang ejen dioptimumkan

#### 🔍 Bab 6: Pengesahan dan Perancangan Sebelum Penggunaan
- [ ] **Analisis Kapasiti**: Menganalisis keperluan sumber untuk aplikasi
- [ ] **Pengoptimuman SKU**: Memilih peringkat perkhidmatan yang menjimatkan kos
- [ ] **Automasi Pengesahan**: Melaksanakan skrip semakan sebelum penggunaan
- [ ] **Perancangan Kos**: Menyediakan anggaran kos penggunaan dan belanjawan
- [ ] **Penilaian Risiko**: Mengenal pasti dan mengurangkan risiko penggunaan

#### 🚨 Bab 7: Penyelesaian Masalah & Penyahpepijatan
- [ ] **Kemahiran Diagnostik**: Berjaya menyahpepijat penggunaan yang sengaja dirosakkan
- [ ] **Analisis Log**: Menggunakan Azure Monitor dan Application Insights dengan berkesan
- [ ] **Penalaan Prestasi**: Mengoptimumkan aplikasi yang berprestasi perlahan
- [ ] **Prosedur Pemulihan**: Melaksanakan sandaran dan pemulihan bencana
- [ ] **Persediaan Pemantauan**: Menyediakan pemantauan dan pemberitahuan proaktif

#### 🏢 Bab 8: Corak Produksi & Perusahaan
- [ ] **Keselamatan Perusahaan**: Melaksanakan corak keselamatan yang komprehensif
- [ ] **Rangka Kerja Tadbir Urus**: Menyediakan Azure Policy dan pengurusan sumber
- [ ] **Pemantauan Lanjutan**: Menyediakan papan pemuka dan pemberitahuan automatik
- [ ] **CI/Integrasi CD**: Membina saluran paip penggunaan automatik
- [ ] **Pelaksanaan Pematuhan**: Memenuhi keperluan pematuhan perusahaan

### Garis Masa Pembelajaran dan Pencapaian

#### Minggu 1-2: Membina Asas
- **Pencapaian**: Menggunakan aplikasi AI pertama menggunakan AZD
- **Pengesahan**: Aplikasi berfungsi yang boleh diakses melalui URL awam
- **Kemahiran**: Aliran kerja asas AZD dan integrasi perkhidmatan AI

#### Minggu 3-4: Penguasaan Konfigurasi
- **Pencapaian**: Penggunaan berbilang persekitaran dengan pengesahan selamat
- **Pengesahan**: Aplikasi yang sama digunakan dalam persekitaran pembangunan/pementasan/produksi
- **Kemahiran**: Pengurusan persekitaran dan pelaksanaan keselamatan

#### Minggu 5-6: Kepakaran Infrastruktur
- **Pencapaian**: Templat tersuai untuk aplikasi kompleks yang menggunakan berbilang perkhidmatan
- **Pengesahan**: Templat boleh guna semula yang digunakan oleh ahli pasukan lain
- **Kemahiran**: Penguasaan Bicep dan automasi infrastruktur

#### Minggu 7-8: Pelaksanaan AI Lanjutan
- **Pencapaian**: Penyelesaian AI berbilang ejen yang sedia untuk produksi
- **Pengesahan**: Sistem yang mengendalikan beban dunia sebenar dengan pemantauan
- **Kemahiran**: Orkestrasi berbilang ejen dan pengoptimuman prestasi

#### Minggu 9-10: Kesediaan Produksi
- **Pencapaian**: Penggunaan bertaraf perusahaan dengan pematuhan penuh
- **Pengesahan**: Lulus semakan keselamatan dan audit pengoptimuman kos
- **Kemahiran**: Tadbir urus, pemantauan dan CI/integrasi CD

### Penilaian dan Pensijilan

#### Kaedah Pengesahan Pengetahuan
1. **Penggunaan Praktikal**: Aplikasi berfungsi untuk setiap bab
2. **Semakan Kod**: Penilaian kualiti templat dan konfigurasi
3. **Penyelesaian Masalah**: Senario penyelesaian masalah dan penyelesaiannya
4. **Pengajaran Rakan Sebaya**: Menerangkan konsep kepada pelajar lain
5. **Sumbangan Komuniti**: Berkongsi templat atau penambahbaikan

#### Hasil Pembangunan Profesional
- **Projek Portfolio**: Penggunaan pembelajaran dan latihan seni bina; kesediaan produksi memerlukan pelaksanaan dan semakan yang berasingan
- **Kemahiran Teknikal**: Kepakaran AZD dan penggunaan AI yang mematuhi piawaian industri
- **Keupayaan Menyelesaikan Masalah**: Penyelesaian masalah dan pengoptimuman secara kendiri
- **Pengiktirafan Komuniti**: Penyertaan aktif dalam komuniti pembangun Azure
- **Kemajuan Kerjaya**: Kemahiran yang boleh digunakan secara langsung dalam peranan awan dan AI

#### Metrik Kejayaan
- **Kadar Kejayaan Penggunaan**: >95% penggunaan berjaya
- **Masa Penyelesaian Masalah**: <30 minit untuk isu lazim
- **Pengoptimuman Prestasi**: Penambahbaikan kos dan prestasi yang boleh dibuktikan
- **Semakan Keselamatan**: Dokumentasikan kawalan dan jurang yang masih ada berbanding keperluan organisasi anda; tamat kursus tidak mengesahkan pematuhan
- **Pemindahan Pengetahuan**: Keupayaan membimbing pembangun lain

### Pembelajaran Berterusan dan Penglibatan Komuniti

#### Sentiasa Ikuti Perkembangan
- **Kemas Kini Azure**: Ikuti nota keluaran Azure Developer CLI
- **Acara Komuniti**: Sertai acara pembangun Azure dan AI
- **Dokumentasi**: Menyumbang kepada dokumentasi dan contoh komuniti
- **Maklum Balas**: Berikan maklum balas tentang kandungan kursus dan perkhidmatan Azure

#### Pembangunan Kerjaya
- **Rangkaian Profesional**: Berhubung dengan pakar Azure dan AI
- **Peluang Berucap**: Bentangkan perkara yang dipelajari di persidangan atau pertemuan komuniti
- **Sumbangan Sumber Terbuka**: Menyumbang kepada templat dan alatan AZD
- **Pementoran**: Membimbing pembangun lain dalam perjalanan pembelajaran AZD mereka

---

**Navigasi Bab:**
- **📚 Laman Utama Kursus**: [AZD untuk Pemula](../README.md)
- **📖 Mula Belajar**: [Bab 1: Asas & Mula Pantas](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Penjejakan Kemajuan**: Jejaki kemajuan anda dalam sistem pembelajaran komprehensif 8 bab ini
- **🤝 Komuniti**: [Azure Discord](https://discord.gg/microsoft-azure) untuk sokongan dan perbincangan

**Penjejakan Kemajuan Pembelajaran**: Gunakan panduan berstruktur ini untuk menguasai Azure Developer CLI melalui pembelajaran praktikal berperingkat dengan hasil yang boleh diukur serta manfaat pembangunan profesional.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->