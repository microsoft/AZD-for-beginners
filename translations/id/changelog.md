# Log Perubahan - AZD untuk Pemula

## Pendahuluan

Log perubahan ini mendokumentasikan semua perubahan, pembaruan, dan peningkatan penting pada repositori AZD untuk Pemula. Kami mengikuti prinsip pembuatan versi semantik dan memelihara log ini untuk membantu pengguna memahami perubahan di antara versi.

## Tujuan Pembelajaran

Dengan meninjau log perubahan ini, Anda akan:
- Mendapatkan informasi tentang fitur baru dan penambahan konten
- Memahami peningkatan pada dokumentasi yang sudah ada
- Melacak perbaikan bug dan koreksi untuk memastikan keakuratan
- Mengikuti perkembangan materi pembelajaran dari waktu ke waktu

## Hasil Pembelajaran

Setelah meninjau entri log perubahan, Anda akan dapat:
- Mengidentifikasi konten dan sumber daya baru yang tersedia untuk pembelajaran
- Memahami bagian mana yang telah diperbarui atau ditingkatkan
- Merencanakan jalur belajar berdasarkan materi terbaru
- Memberikan masukan dan saran untuk peningkatan di masa mendatang

## Riwayat Versi

### [Unreleased] - 2026-12-10

#### Modernisasi dan verifikasi contoh
- Mencatat versi azd **1.40.2**, dependensi aplikasi lokal saat ini, serta perbedaan antara rilis inti saat ini dan versi minimum bundel Foundry.
- Memodernisasi empat aplikasi lokal dan memverifikasi perilaku yang didukung Azure sebagaimana didokumentasikan: CRUD Flask, gateway/permintaan produk dan telemetri berkorelasi, persistensi SQL dengan identitas terkelola yang tepat, serta obrolan tanpa kata sandi dengan riwayat percakapan.
- Memperbaiki model retail/versi/default SKU dan menambahkan pemeriksa inferensi berbasis Entra sintetis dengan perlindungan untuk respons lengkap, jawaban persis, bentuk embedding, pengalihan, dan kesalahan privat. Sebelas regresi retail berjalan tanpa kredensial Azure dalam CI dokumentasi.
- Membangun image fitur dev-container Bookworm secara lengkap dan memperbaiki masalah fitur Docker, instalasi paket Node opsional, serta pengemasan Azure CLI.
- Mengunci versi sepuluh repositori eksternal dan mendokumentasikan hasil seluruh 20 komponen: empat image, dua kompilasi C# API dan lima build modul Java/pemeriksaan pengujian selesai; sembilan unit masih terhambat.

#### Dokumentasi dan jalur belajar
- Menautkan [catatan validasi sampel](examples/VALIDATION.md) dari titik masuk kursus dan bab, dengan memisahkan tinjauan bab historis dari pemeriksaan sampel yang baru dijalankan.
- Memperbarui [panduan belajar](resources/study-guide.md) dan panduan ringkas untuk pemula agar menggunakan sampel Flask yang dipelihara, bukan templat todo yang telah diarsipkan.
- Membedakan aplikasi lokal yang dapat dijalankan, placeholder retail, build sumber eksternal, inferensi model, dan pekerjaan kesiapan produksi.
- Mendokumentasikan lima rencana deployment eksternal yang terpisah, input sintetis saja, autentikasi tanpa kata sandi, dan kepemilikan pembersihan yang jelas.

#### Batasan dan privasi
- Penyediaan retail multiwilayah secara penuh masih terhambat oleh kapasitas layanan dan pembatasan penyediaan di sisi layanan. Inferensi embedding inventaris yang berhasil/tidak menyatakan bahwa seluruh aplikasi retail telah tersertifikasi.
- Pembuatan pasca-penyiapan dev-container default mengalami kegagalan TLS PyPI publik; jalur mirror eksplisit yang memverifikasi sertifikat berhasil. Runtime Docker-in-Docker dengan hak istimewa dan startup Codespaces interaktif tidak diuji.
- Pemeriksaan build eksternal menggunakan sumber publik yang bersih, dengan transport paket publik alternatif yang diberi label secara eksplisit; tidak ada deployment cloud eksternal, data privat, kunci API tersimpan, atau kata sandi yang digunakan.
- Catatan publik tidak mencantumkan akun privat/identifier sumber daya, nilai endpoint, dump lingkungan, token, output model, maupun vektor. Referensi yang diarsipkan dan entri log perubahan lama tetap merupakan catatan historis, bukan rekomendasi deployment terkini.
- Pembersihan retail yang disetujui secara terpisah telah selesai, dengan ketiadaan grup sumber daya diverifikasi secara eksplisit. Grup Foundry khusus untuk chat tetap ada dan dipertahankan; grup sementara asli dan grup fallback yang tidak digunakan sudah tidak ada. Tidak ada pengajuan ulang penghapusan, dan tidak ada penghapusan sumber daya yang tidak terkait maupun penghapusan permanen soft-delete yang dilakukan.

### [v3.25.0] - 2026-11-09

#### Ekstensi Microsoft Foundry 1.0 kini tersedia secara umum

Bundel `microsoft.foundry` 1.0 **telah dirilis dan tersedia secara umum**, sebagaimana diumumkan pada [5 November 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Kursus ini kini mengajarkan alur kerja GA yang telah dirilis, bukan rilis mendatang. Mulai dengan AZD **1.37.0 atau yang lebih baru** dan `azd ext install microsoft.foundry`.

#### Tersedia dalam pembaruan kursus ini
- Panduan bahasa Inggris menggunakan bundel GA sebagai jalur instalasi default dan menjelaskan tujuh ekstensi inti yang diberi versi secara terpisah.
- Panduan [agent yang di-host](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) membahas sampel upstream Python Agent Framework Responses API, uv saat ini, Python 3.13+, pemilihan proyek baru/dan yang sudah ada, penggunaan ulang model, serta peninjauan `azure.yaml`.
- Alur kerja lokal ke cloud mencakup pengujian Agent Inspector, biaya pemanggilan model yang didukung Azure, build kode jarak jauh, pemanggilan yang telah di-deploy, pelacakan cloud, pratinjau deployment, log, dan diagnostik.
- Panduan evaluasi terpisah membahas pembuatan dan peninjauan dataset/rubrik, konfigurasi evaluasi bernama, pendaftaran aset, dan pemeriksaan hasil. Instruksi evaluasi/dan pengoptimalan yang lebih lama tetap menjadi riwayat migrasi, bukan acuan rilis saat ini.
- CI Foundry/Panduan CD mencakup instalasi ekstensi runner, deployment terautentikasi, aset evaluasi/akses, dan gerbang kualitas yang eksplisit.
- Panduan pembersihan membedakan proyek Foundry yang baru dibuat dan yang digunakan ulang. Lokakarya ini menautkan ke latihan GA terpisah tanpa mengganti pengujian khusus sampelnya.
- Navigasi kursus, tujuan pembelajaran, prasyarat penyiapan, lembar contekan, FAQ, dan panduan belajar mencerminkan alur kerja GA. Terjemahan yang dihasilkan tidak diedit secara manual.

#### Cakupan tinjauan
- Berdasarkan pengumuman GA, panduan Microsoft Learn yang ditautkan, dan konfigurasi sampel upstream. Tidak ada penyediaan Azure langsung, deployment, pemanggilan model, atau evaluasi yang dilakukan.
- Status GA bundel tidak berarti bahwa setiap fitur opsional, ekstensi independen, atau SDK berstatus GA, dan juga tidak menyatakan bahwa contoh-contohnya siap untuk produksi.

### [v3.24.0]- 2026-11-04

#### Diperbaiki
- Memperbaiki navigasi kursus bahasa Inggris, jalur halaman yang dipindahkan, anchor yang hilang, dan referensi eksternal usang, termasuk tautan Bab 2 ke panduan AI produksi.
- Meninjau panduan terkini berdasarkan AZD 1.37.2, agents 1.0.0-beta.23, dan evaluations 1.0.0-beta.2 yang telah dipublikasikan. Mendokumentasikan migrasi konfigurasi `azd ai eval` alur kerja dan pengoptimalan yang terpisah.
- Memperbaiki flag CLI yang tidak didukung, batas autentikasi, panduan rahasia lingkungan/teks biasa, pembaruan infrastruktur, konfigurasi model, dan contoh pemulihan destruktif.
- Memperbarui lokakarya berdasarkan sampel AI Agents terkini, termasuk hook aktual, input konfigurasi, pengujian evaluasi, titik masuk red-teaming, dan observabilitas.
- Memperbaiki klaim tentang implementasi contoh dan membenahi masalah terkait pada aplikasi/infrastruktur/konfigurasi. Materi arsitektur retail secara eksplisit dibedakan dari aplikasi lengkap yang berfungsi.
- Memulihkan matriks bahasa CodeQL, memilih Node.js 24 yang didukung untuk dev container, dan membuat validator penyiapan melaporkan perintah versi yang gagal.

#### Menambahkan
- pemeriksa anchor tautan offline khusus bahasa Inggris/, pengujian regresi, dan alur kerja dokumentasi yang juga membangun lokakarya dalam mode ketat. Terjemahan yang dihasilkan dan gambar terjemahan dikecualikan.

#### Cakupan validasi
- Pemeriksaan sumber, sintaksis, konfigurasi, perilaku lokal, dan tautan jaringan tidak membuktikan bahwa Azure dapat di-deploy secara langsung, ketersediaan kuota, RBAC, ketersediaan model regional, penagihan, kepatuhan keamanan, atau kesiapan produksi.
- Entri lama di bawah ini adalah catatan historis, bukan instruksi perintah atau rilis terkini.

### [v3.23.0] - 2026-07-13

#### Pembaruan AZD 1.27.1: Pemutakhiran Versi
**Versi ini memvalidasi ulang kursus berdasarkan `azd` `1.27.1` (rilis stabil terbaru Juli 2026) dan ekstensi agen AI pratinjau saat ini `azure.ai.agents` `1.0.0-beta.5`, memperbarui semua banner "divalidasi berdasarkan" setelah rilis 1.26.0, 1.27.0, dan 1.27.1.**

#### Diubah
- **✅ Acuan validasi diperbarui** dari `azd 1.25.6` (Juni 2026) menjadi `azd 1.27.1` (Juli 2026) di README root, semua README bab, pelajaran dev-container Bab 1 (termasuk contoh versi yang dikunci), pelajaran templat kustom Bab 4, pelajaran multiagen Bab 5, dan dokumentasi lokakarya
- **🤖 Acuan Bab 2 diperbarui** dari `azd 1.23.12` (Maret 2026) menjadi `azd 1.27.1` di `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`, dan `microsoft-foundry-integration.md`; tanggal catatan validasi diperbarui menjadi 2026-07-13
- **🧩 Versi ekstensi agen AI dinaikkan** dari `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` menjadi versi terkini `1.0.0-beta.5` di README Bab 2 dan `agents.md`
- **🧪 Contoh validasi lokakarya** (`azd version` output) diperbarui menjadi `1.27.1`

#### Catatan tentang rilis azd yang relevan (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Dukungan Go untuk Azure Functions di Flex Consumption, `azd config sub-filter` filter langganan per tenant, bundel ekstensi mandiri (`azd x pack --bundle`), dan `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Proyek Azure AI Foundry model/agen secara langsung di `azure.yaml` (tanpa Bicep/inisialisasi tanpa Terraform), dukungan deployment kontainer untuk App Service (`host: appservice` + `language: docker`), perintah langsung `-s/--source` untuk `azd extension` , dan `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` flag untuk `azd extension install`, model yang tidak digunakan lagi dikecualikan dari katalog/permintaan kuota secara default, serta beberapa perbaikan bug

#### File yang Diperbarui
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md`
- `docs/chapter-01-foundation/dev-containers.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/custom-templates.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

### [v3.22.0] - 2026-06-16

#### Menutup Kesenjangan bagi Pemula #2: Penulisan Templat, Dev Container, Pulumi, Azure DevOps, Service Principal, dan Lainnya
**Versi ini menutup kesenjangan tingkat menengah yang tersisa dan ditemukan melalui analisis cakupan azd: cara menulis dan menerbitkan templat sendiri, lingkungan dev-container/Codespaces yang dapat direproduksi, penyedia infrastruktur Pulumi, panduan CI/CD Azure DevOps, autentikasi service principal, panduan pemilihan host (AKS/Spring Apps), `azd restore`/`azd package` penjelasan, penanganan kesalahan hook, dan praktik lingkungan bersama tim/lingkungan bersama.**

#### Ditambahkan
- **🧱 Pelajaran Bab 4 baru** `docs/chapter-04-infrastructure/custom-templates.md` — menulis templat azd sendiri: struktur wajib (`azure.yaml`, `infra/`, `src/`), `metadata.template` kolom `uniqueString()` token sumber daya dan `azd-env-name` tag, pengujian lokal dengan `azd init --template <local-path>`, penerbitan ke GitHub, dan pengajuan ke galeri Awesome AZD
- **📦 Pelajaran Bab 1 baru** `docs/chapter-01-foundation/dev-containers.md` — lingkungan azd yang dapat direproduksi dengan Dev Containers dan GitHub Codespaces: `.devcontainer/devcontainer.json` minimal menggunakan fitur resmi `ghcr.io/azure/azure-dev/azd` , fitur khusus bahasa, `docker-in-docker` untuk host kontainer, dan `azd auth login --use-device-code` untuk masuk jarak jauh
- **🧩 Pulumi dengan azd** bagian di `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, tata letak folder Pulumi, stack yang dipetakan ke lingkungan azd, output wajib/pemberian tag, dan alur kerja `azd up` / `azd down` yang identik
- **🎯 Panduan pemilihan host** di `docs/chapter-04-infrastructure/provisioning.md` — perbandingan yang mudah dipahami pemula antara `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`, dan `springapp`, dengan panduan kapan harus memilih AKS atau Azure Spring Apps
- **🛠️ Panduan CI Azure DevOps/CD** di `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, koneksi layanan dengan federasi identitas beban kerja (OIDC), `azure-dev.yml`yang dihasilkan, dan penyiapan grup variabel
- **🔑 Service Principal (Pola 4)** ditambahkan ke `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, autentikasi noninteraktif `azd auth login` dengan rahasia klien vs. kredensial federasi/OIDC, kapan digunakan, dan penyimpanan kredensial yang aman
- **🪝 Penanganan kesalahan hook** subbagian di `docs/chapter-04-infrastructure/deployment-guide.md` — kode keluar dan `set -e`, `continueOnError`, pengujian hook secara terpisah dengan `azd hooks run`, shell khusus OS, dan `--debug`
- **👥 Tim / lingkungan bersama** bagian di `docs/chapter-03-configuration/configuration.md` — konten yang ada di `.azure/`, hal yang harus dimasukkan ke gitignore, lingkungan per pengembang, `azd env list`/`select`, dan penyediaan nilai lingkungan di CI/CD
- **🧰 `azd restore` dan penjelasan yang diperluas `azd package`** dalam `resources/cheat-sheet.md` — memulihkan dependensi dan membangun artefak siap deploy tanpa melakukan deployment

#### Diubah
- **🧭 tabel pelajaran Bab 4** diperbarui untuk menyertakan pelajaran baru "Membuat Template Sendiri" (Pelajaran 3)
- **🧭 tabel pelajaran Bab 1** diperbarui untuk menyertakan pelajaran baru "Dev Containers & Codespaces" (Pelajaran 5); footer navigasi dihubungkan antara `bring-your-own-app.md` dan `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Pelajaran Praktis untuk Mengisi Kesenjangan Pemula: Pelajaran Multi-Agen Langsung, "Gunakan Aplikasi Anda Sendiri," Terraform, dan/Tutorial CI/CD
**Versi ini menutup kesenjangan terbesar dalam panduan lengkap bagi pemula dengan menambahkan dua pelajaran langsung yang baru (tutorial multi-agen siap deploy dan menambahkan azd ke aplikasi yang sudah ada), pengenalan hooks yang ramah pemula, bagian Terraform dengan azd, tutorial pipeline GitHub Actions langkah demi langkah, penjelasan tentang ekstensi pratinjau baru, serta daftar periksa verifikasi deployment yang eksplisit.**

#### Ditambahkan
- **🤝 Pelajaran baru Bab 5** `docs/chapter-05-multi-agent/multi-agent-basics.md` — tutorial langsung yang sepenuhnya siap deploy dengan dua agen (orkestrator + spesialis) menggunakan template nyata (`contoso-creative-writer`), membahas kapan sebaiknya menggunakan multi-agen, `azd up` alur kerja, memahami sumber daya yang di-deploy, pelacakan lintas agen, kustomisasi, dan pembersihan
- **📦 Pelajaran baru Bab 1** `docs/chapter-01-foundation/bring-your-own-app.md` — cara menambahkan azd ke proyek yang sudah ada dengan `azd init` ("gunakan kode di direktori saat ini"), memahami `azure.yaml` dan `infra/`, `azd infra generate`, deteksi host, serta melakukan deployment dengan `azd up`
- **🌐 Bagian Terraform dengan azd** ditambahkan ke `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` konfigurasi, `.tf` tata letak folder, `AZURE_*` output wajib dan `azd-env-name` pemberian tag, serta `azd up` / `azd down` alur kerja (menutup kesenjangan ketika dukungan Terraform diklaim, tetapi yang ditampilkan hanya Bicep)
- **⚙️ Tutorial GitHub Actions langkah demi langkah** di `docs/chapter-08-production/production-ai-practices.md` — dari repo GitHub hingga deployment otomatis: `azd pipeline config`, kredensial federasi OIDC (tanpa rahasia tersimpan), yang dihasilkan `azure-dev.yml`, serta panduan rahasia vs variabel
- **🪝 Pengenalan pemula "Baru mengenal hooks?"** di `docs/chapter-04-infrastructure/deployment-guide.md` — apa itu hook, tabel tahap hook, hook pertama yang sederhana, dan menjalankan hooks secara manual dengan `azd hooks run`
- **✅ "Daftar periksa "Verifikasi Deployment Anda"** ditambahkan ke Langkah 5 dari `docs/chapter-01-foundation/first-project.md` — uji asap, pemeriksaan endpoint kesehatan, dan kriteria keberhasilan yang eksplisit
- **🧩 Penjelasan untuk ekstensi pratinjau baru** `azure.ai.skills` dan `azure.ai.connections` (apa itu ekstensi tersebut dan kapan menggunakannya) di `docs/chapter-08-production/production-ai-practices.md`

#### Diubah
- **🧭 tabel pelajaran Bab 5** dikoreksi: `multi-agent-basics.md` sekarang menjadi Pelajaran 1 (satu-satunya pelajaran yang sepenuhnya langsung), dengan keterangan yang akurat bahwa Pelajaran 2 ada di Bab 6 dan skenario Retail adalah cetak biru arsitektur, bukan template sekali perintah
- **🧭 tabel pelajaran Bab 1** kini menyertakan pelajaran baru "Gunakan Aplikasi Anda Sendiri" (Pelajaran 4)
- **🔗 Footer navigasi** diperbarui: `first-project.md` sekarang menautkan ke depan menuju `bring-your-own-app.md`

#### Diperbaiki
- **🧱 Menutup kesenjangan Terraform yang "diklaim tetapi tidak ada"** — kursus sebelumnya menyebut dukungan Terraform tanpa menunjukkannya
- **🔀 Memperbaiki tautan silang Bab 5 yang menyesatkan** yang menyiratkan bahwa implementasi multi-agen lengkap telah tersedia, padahal yang ada hanya cetak biru arsitektur

#### File yang Diperbarui
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(baru)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(baru)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### Pembaruan AZD 1.25.6, Perintah Siklus Hidup Agen Lengkap & Rebranding Aspire
**Versi ini memvalidasi ulang kursus berdasarkan `azd` `1.25.6` (Juni 2026) serta `azure.ai.agents` `0.1.40-preview` ekstensi, memperluas panduan AI dari "membuat kerangka agen" menjadi siklus hidup agen yang lengkap (uji → evaluasi → optimalkan → periksa → hapus), menyoroti ekstensi pratinjau baru `azure.ai.skills` dan `azure.ai.connections` serta mencatat perubahan nama produk dari ".NET Aspire" menjadi "Aspire".**

#### Ditambahkan
- **🔁 Cakupan siklus hidup agen lengkap** untuk pemula dan insinyur AI di seluruh dokumen:
  - `docs/chapter-01-foundation/azd-basics.md` — Tabel siklus hidup (buat kerangka → uji → ukur → tingkatkan → periksa → bersihkan) ditambahkan ke bagian Ekstensi dan Perintah AI
  - `docs/chapter-08-production/production-ai-practices.md` — Bagian baru "Mengelola Siklus Hidup Agen" yang membahas `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, dan `delete --force`
  - `resources/cheat-sheet.md` — Perintah Agen AI diperluas dengan `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, dan `delete --force`
- **🧩 Ekstensi pratinjau baru** didokumentasikan: `azure.ai.skills` (keahlian agen yang dapat digunakan kembali) dan `azure.ai.connections` (koneksi Foundry) ditambahkan ke tabel ekstensi dan contekan
- **⏱️ Panduan waktu respons** — `azd ai agent invoke` contoh kini mencatat bahwa perintah ini mencetak latensi total dan waktu hingga byte pertama
- **📌 Banner versi** di README root yang mengarahkan pelajar ke `azd version` dan `azd upgrade`

#### Diubah
- **✅ Dasar validasi diperbarui** dari `azd 1.23.12` (Maret 2026) menjadi `azd 1.25.6` (Juni 2026) di semua README bab dan dokumen lokakarya
- **🤖 Catatan ekstensi Bab 2** diperbarui dari `azure.ai.agents` `0.1.18-preview` menjadi `0.1.40-preview`
- **🧪 Contoh validasi lokakarya** (`azd version` output) diperbarui menjadi `1.25.6`
- **🧭 README "Yang Baru di azd Saat Ini"** diperbarui untuk menyoroti siklus hidup agen dari awal hingga akhir, ekstensi AI baru, dan perbaikan kemudahan penggunaan terkini (`azd init` idempotensi, `azd auth login` penghapusan token usang, `azd tool` prompt saat penggunaan pertama)
- **📖 agents.md Bab 2 (Opsi 4)** kini mengarahkan pelajar ke perintah siklus hidup setelah deployment, alih-alih berhenti di `azd up`

#### Diperbaiki
- **🏷️ Penamaan produk** — menambahkan catatan rebranding Aspire (".NET Aspire" kini cukup disebut "Aspire"); dukungan azd untuk Aspire tidak berubah
- **🔎 Validasi rilis langsung** dikonfirmasi berdasarkan feed rilis Azure Developer CLI: CLI stabil `1.25.6` (2026-06-12) dan `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### File yang Diperbarui
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `resources/cheat-sheet.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

---

### [v3.19.1] - 2026-03-27

#### Klarifikasi Orientasi Pemula, Validasi Penyiapan & Pembersihan Akhir Perintah AZD
**Versi ini menindaklanjuti pemeriksaan validasi AZD 1.23 dengan pembaruan dokumentasi yang berfokus pada pemula: memperjelas panduan autentikasi yang mengutamakan AZD, menambahkan skrip validasi penyiapan lokal, memverifikasi perintah utama berdasarkan AZD CLI langsung, dan menghapus referensi perintah sumber berbahasa Inggris yang sudah usang dan masih tersisa di luar changelog.**

#### Ditambahkan
- **🧪 Skrip validasi penyiapan pemula** dengan `validate-setup.ps1` dan `validate-setup.sh` agar pelajar dapat memastikan alat yang diperlukan sebelum memulai Bab 1
- **✅ Langkah validasi penyiapan di awal** di README root dan README Bab 1 agar prasyarat yang belum terpenuhi diketahui sebelum `azd up`

#### Diubah
- **🔐 Panduan autentikasi pemula** kini secara konsisten menjadikan `azd auth login` sebagai jalur utama untuk alur kerja AZD, dengan `az login` disebut sebagai pilihan opsional kecuali jika perintah Azure CLI digunakan secara langsung
- **📚 Alur orientasi Bab 1** kini mengarahkan pelajar untuk memvalidasi penyiapan lokal sebelum langkah instalasi, autentikasi, dan deployment pertama
- **🛠️ Pesan validator** kini memisahkan dengan jelas persyaratan wajib dari peringatan Azure CLI opsional untuk jalur pemula khusus AZD
- **📖 Dokumen konfigurasi, pemecahan masalah, dan contoh** kini membedakan autentikasi AZD yang wajib dari proses masuk Azure CLI yang opsional, jika sebelumnya keduanya disajikan tanpa konteks

#### Diperbaiki
- **📋 Referensi perintah sumber berbahasa Inggris yang tersisa** diperbarui ke bentuk AZD terkini, termasuk `azd config show` di contekan dan `azd monitor --overview` ketika yang dimaksud adalah panduan ikhtisar Azure Portal
- **🧭 Klaim untuk pemula di Bab 1** diperlunak agar tidak menjanjikan secara berlebihan bahwa semua template dan sumber daya Azure pasti bebas kesalahan atau mendukung rollback
- **🔎 Validasi CLI langsung** mengonfirmasi dukungan terkini untuk `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, dan `azd down --force --purge`

#### File yang Diperbarui
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `examples/container-app/README.md`
- `examples/database-app/README.md`
- `resources/cheat-sheet.md`
- `validate-setup.ps1`
- `validate-setup.sh`

---

### [v3.19.0] - 2026-03-26

#### Validasi AZD 1.23.12, Perluasan Lingkungan Lokakarya & Pembaruan Model AI
**Versi ini melakukan pemeriksaan validasi dokumentasi berdasarkan `azd` `1.23.12`, memperbarui contoh perintah AZD yang sudah usang, menyegarkan panduan model AI agar sesuai dengan pengaturan default terkini, dan memperluas instruksi lokakarya agar tidak hanya mendukung GitHub Codespaces, tetapi juga dev container dan kloning lokal.**

#### Ditambahkan
- **✅ Catatan validasi di seluruh bab inti dan dokumen lokakarya** untuk memperjelas dasar AZD yang telah diuji bagi pelajar yang menggunakan versi CLI lebih baru atau lebih lama
- **⏱️ Panduan batas waktu deployment** untuk deployment aplikasi AI yang berjalan lama dengan `azd deploy --timeout 1800`
- **🔎 Langkah pemeriksaan ekstensi** dengan `azd extension show azure.ai.agents` di dokumen alur kerja AI
- **🌐 Panduan lingkungan lokakarya yang lebih luas** yang mencakup GitHub Codespaces, dev container, dan kloning lokal dengan MkDocs

#### Diubah
- **📚 README pengantar bab** kini secara konsisten mencatat validasi berdasarkan `azd 1.23.12` di seluruh bagian fondasi, konfigurasi, infrastruktur, multi-agen, pradeployment, pemecahan masalah, dan produksi
- **🛠️ Referensi perintah AZD** diperbarui ke bentuk terkini di seluruh dokumen:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` atau `azd env get-value(s)` bergantung pada konteks
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` ketika yang dimaksud adalah ikhtisar Application Insights
- **🧪 Contoh penyediaan pratinjau** disederhanakan agar menggunakan sintaks terkini yang didukung, seperti `azd provision --preview` dan `azd provision --preview -e production`
- **🧭 Alur lokakarya** diperbarui agar pelajar dapat menyelesaikan lab di Codespaces, dev container, atau kloning lokal, alih-alih menganggap eksekusi hanya dilakukan di Codespaces
- **🔐 Panduan autentikasi** kini mengutamakan `azd auth login` untuk alur kerja AZD, dengan `az login` ditempatkan sebagai opsional jika perintah Azure CLI digunakan secara langsung

#### Diperbaiki
- **🪟 Perintah instalasi Windows** diseragamkan mengikuti kapitalisasi paket `winget` terkini dalam panduan instalasi
- **🐧 Panduan instalasi Linux** dikoreksi agar tidak memberikan instruksi pengelola paket khusus distro yang tidak didukung, dan sebagai gantinya merujuk ke aset rilis bila sesuai `azd` instruksi pengelola paket
- **📦 Contoh model AI** diperbarui dari default lama seperti `gpt-35-turbo` dan `text-embedding-ada-002` menjadi contoh terkini seperti `gpt-4.1-mini`, `gpt-4.1`, dan `text-embedding-3-large`
- **📋 Cuplikan deployment dan diagnostik** diperbaiki agar menggunakan perintah lingkungan dan status terkini di log, skrip, dan langkah pemecahan masalah
- **⚙️ Panduan GitHub Actions** diperbarui dari `Azure/setup-azd@v1.0.0` menjadi `Azure/setup-azd@v2`
- **🤖 Panduan persetujuan MCP/Copilot** diperbarui dari `azd mcp consent` menjadi `azd copilot consent list`

#### Disempurnakan
- **🧠 Panduan bab AI** kini menjelaskan dengan lebih baik perilaku `azd ai` yang peka terhadap pratinjau, login khusus tenant, penggunaan ekstensi terkini, dan rekomendasi deployment model yang diperbarui
- **🧪 Instruksi lokakarya** kini menggunakan contoh versi yang lebih realistis dan bahasa penyiapan lingkungan yang lebih jelas untuk lab praktik
- **📈 Dokumentasi produksi dan pemecahan masalah** kini lebih selaras dengan contoh pemantauan terkini, model fallback, dan tingkatan biaya

#### File yang Diperbarui
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-03-configuration/configuration.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-06-pre-deployment/preflight-checks.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `docs/chapter-07-troubleshooting/common-issues.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `workshop/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/1-Select-AI-Template.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`
- `workshop/docs/instructions/3-Deconstruct-AI-Template.md`
- `workshop/docs/instructions/5-Customize-AI-Template.md`

---

### [v3.18.0] - 2026-03-16

#### Perintah AZD AI CLI, Validasi Konten & Ekspansi Template
**Versi ini menambahkan `azd ai`, `azd extension`, dan `azd mcp` cakupan perintah di semua bab terkait AI, memperbaiki tautan rusak dan kode usang di agents.md, memperbarui lembar contekan, serta merombak bagian Example Templates dengan deskripsi tervalidasi dan template Azure AI AZD baru.**

#### Ditambahkan
- **🤖 Cakupan AZD AI CLI** di 7 file (sebelumnya hanya ada di Bab 8):
  - `docs/chapter-01-foundation/azd-basics.md` — Bagian baru "Extensions and AI Commands" yang memperkenalkan `azd extension`, `azd ai agent init`, dan `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — Opsi 4: `azd ai agent init` dengan tabel perbandingan (pendekatan template vs manifest)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — Subbagian "AZD Extensions for Foundry" dan "Agent-First Deployment"
  - `docs/chapter-05-multi-agent/README.md` — Quick Start kini menampilkan jalur deployment berbasis template dan manifest
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Bagian Deploy kini mencakup opsi `azd ai agent init` — Subbagian "AZD AI Extension Commands for Diagnostics"
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — Bagian baru "AI & Extensions Commands" dengan
  - `resources/cheat-sheet.md` — Bagian baru "AI & Extensions Commands" dengan `azd extension`, `azd ai agent init`, `azd mcp`, dan `azd infra generate`
- **📦 Template contoh AZD AI baru** di `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — Chat RAG .NET dengan Blazor WebAssembly, Semantic Kernel, dan dukungan obrolan suara
  - **azure-search-openai-demo-java** — Chat RAG Java menggunakan Langchain4J dengan ACA/opsi deployment AKS
  - **contoso-creative-writer** — Aplikasi penulisan kreatif multiagen menggunakan Azure AI Agent Service, Bing Grounding, dan Prompty
  - **serverless-chat-langchainjs** — RAG tanpa server menggunakan Azure Functions + LangChain.js + Cosmos DB dengan dukungan pengembangan lokal Ollama
  - **chat-with-your-data-solution-accelerator** — Akselerator RAG enterprise dengan portal admin, integrasi Teams, dan PostgreSQL/opsi Cosmos DB
  - **azure-ai-travel-agents** — Aplikasi referensi orkestrasi MCP multiagen dengan server di .NET, Python, Java, dan TypeScript
  - **azd-ai-starter** — Template awal Bicep infrastruktur Azure AI minimal
  - **🔗 Tautan galeri Awesome AZD AI** — Referensi ke [galeri awesome-azd AI](https://azure.github.io/awesome-azd/?tags=ai) (80+ template)

#### Diperbaiki
- **🔗 Navigasi agents.md**: Tautan Sebelumnya/dan Berikutnya kini sesuai dengan urutan pelajaran README Bab 2 (Integrasi Microsoft Foundry → Agen → Deployment Model AI)
- **🔗 Tautan agents.md yang rusak**: `production-ai-practices.md` diperbaiki menjadi `../chapter-08-production/production-ai-practices.md` (3 kemunculan)
- **📦 Kode usang di agents.md**: Diganti `opencensus` dengan `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 API agents.md yang tidak valid**: Dipindahkan `max_tokens` dari `create_agent()` ke `create_run()` sebagai `max_completion_tokens`
- **🔢 Penghitungan token agents.md**: Mengganti perkiraan kasar `len//4` dengan `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: Layanan diperbaiki dari "Cognitive Search + App Service" menjadi "Azure AI Search + Azure Container Apps" (host default diubah pada Okt 2024)
- **contoso-chat**: Deskripsi diperbarui agar merujuk ke Azure AI Foundry + Prompty, sesuai dengan judul dan tumpukan teknologi repositori yang sebenarnya

#### Dihapus
- **ai-document-processing**: Referensi template yang tidak berfungsi dihapus (repositori tidak dapat diakses publik sebagai template AZD)

#### Disempurnakan
- **📝 Latihan agents.md**: Latihan 1 kini menampilkan keluaran yang diharapkan dan langkah `azd monitor` ; Latihan 2 menyertakan kode pendaftaran lengkap; Latihan 3 mengganti panduan yang samar dengan perintah `FunctionTool` yang konkret `prepdocs.py` perintah
- **📚 Sumber daya agents.md**: Tautan dokumentasi diperbarui ke dokumen dan panduan mulai cepat Azure AI Agent Service terkini
- **📋 Tabel Langkah Berikutnya agents.md**: Tautan AI Workshop Lab ditambahkan untuk mencakup seluruh bab

#### File yang Diperbarui
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Penyempurnaan Navigasi Kursus
**Versi ini menyempurnakan navigasi bab README.md dengan format tabel yang ditingkatkan.**

#### Diubah
- **Tabel Peta Kursus**: Disempurnakan dengan tautan pelajaran langsung, perkiraan durasi, dan peringkat kompleksitas
- **Pembersihan Folder**: Folder lama yang berlebihan dihapus (deployment/, getting-started/, pre-deployment/, troubleshooting/)
- **Validasi Tautan**: Semua 21+ tautan internal di tabel Peta Kursus telah diverifikasi

### [v3.16.0] - 2026-02-05

#### Pembaruan Nama Produk
**Versi ini memperbarui referensi produk agar menggunakan branding Microsoft terkini.**

#### Diubah
- **Microsoft Foundry → Microsoft Foundry**: Semua referensi diperbarui di seluruh file nonterjemahan
- **Azure AI Agent Service → Foundry Agents**: Nama layanan diperbarui agar mencerminkan branding terkini

#### File yang Diperbarui
- `README.md` - Halaman utama kursus
- `changelog.md` - Riwayat versi
- `course-outline.md` - Struktur kursus
- `docs/chapter-02-ai-development/agents.md` - Panduan agen AI
- `examples/README.md` - Dokumentasi contoh
- `workshop/README.md` - Halaman utama lokakarya
- `workshop/docs/index.md` - Indeks lokakarya
- `workshop/docs/instructions/*.md` - Semua file instruksi lokakarya

---

### [v3.15.0] - 2026-02-05

#### Restrukturisasi Repositori Besar: Nama Folder Berbasis Bab
**Versi ini merestrukturisasi dokumentasi ke dalam folder khusus tiap bab agar navigasi lebih jelas.**

#### Penggantian Nama Folder
Folder lama telah diganti dengan folder bernomor bab:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Ditambahkan: `docs/chapter-05-multi-agent/`

#### Pemindahan File
| File | Dari | Ke |
|------|------|---|
| azd-basics.md | getting-started/ | chapter-01-foundation/ |
| installation.md | getting-started/ | chapter-01-foundation/ |
| first-project.md | getting-started/ | chapter-01-foundation/ |
| configuration.md | getting-started/ | chapter-03-configuration/ |
| authsecurity.md | getting-started/ | chapter-03-configuration/ |
| microsoft-foundry-integration.md | microsoft-foundry/ | chapter-02-ai-development/ |
| agents.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-model-deployment.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-workshop-lab.md | microsoft-foundry/ | chapter-02-ai-development/ |
| production-ai-practices.md | microsoft-foundry/ | chapter-08-production/ |
| deployment-guide.md | deployment/ | chapter-04-infrastructure/ |
| provisioning.md | deployment/ | chapter-04-infrastructure/ |
| Semua file pre-deployment | pre-deployment/ | chapter-06-pre-deployment/ |
| Semua file troubleshooting | troubleshooting/ | chapter-07-troubleshooting/ |

#### Ditambahkan
- **📚 File README bab**: README.md dibuat di setiap folder bab, yang berisi:
  - Tujuan pembelajaran dan durasi
  - Tabel pelajaran beserta deskripsi
  - Perintah mulai cepat
  - Navigasi ke bab lain

#### Diubah
- **🔗 Semua tautan internal diperbarui**: 78+ jalur diperbarui di seluruh file dokumentasi
- **🗺️ README.md utama**: Peta Kursus diperbarui dengan struktur bab baru
- **📝 contoh/README.md**: Referensi silang ke folder bab diperbarui

#### Dihapus
- Struktur folder lama (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### Restrukturisasi Repositori: Navigasi Bab
**Versi ini menambahkan file README navigasi bab (digantikan oleh v3.15.0).**

---

### [v3.13.0] - 2026-02-05

#### Panduan Agen AI Baru
**Versi ini menambahkan panduan komprehensif untuk melakukan deployment agen AI dengan Azure Developer CLI.**

#### Ditambahkan
- **🤖 docs/microsoft-foundry/agents.md**: Panduan lengkap yang mencakup:
  - Apa itu agen AI dan perbedaannya dengan chatbot
  - Tiga template agen mulai cepat (Foundry Agents, Prompty, RAG)
  - Pola arsitektur agen (agen tunggal, RAG, multiagen)
  - Konfigurasi dan penyesuaian alat
  - Pemantauan dan pelacakan metrik
  - Pertimbangan biaya dan pengoptimalan
  - Skenario pemecahan masalah umum
  - Tiga latihan praktik dengan kriteria keberhasilan

#### Struktur Konten
- **Pendahuluan**: Konsep agen untuk pemula
- **Mulai Cepat**: Lakukan deployment agen dengan `azd init --template get-started-with-ai-agents`
- **Pola Arsitektur**: Diagram visual pola agen
- **Konfigurasi**: Penyiapan alat dan variabel lingkungan
- **Pemantauan**: Integrasi Application Insights
- **Latihan**: Pembelajaran praktik bertahap (masing-masing 20–45 menit)

---

### [v3.12.0] - 2026-02-05

#### Pembaruan Lingkungan DevContainer
**Versi ini memperbarui konfigurasi kontainer pengembangan dengan alat modern dan pengaturan default yang lebih baik untuk pengalaman belajar AZD.**

#### Diubah
- **🐳 Image Dasar**: Diperbarui dari `python:3.12-bullseye` menjadi `python:3.12-bookworm` (Debian stable terbaru)
- **📛 Nama Kontainer**: Diubah dari "Python 3" menjadi "AZD for Beginners" agar lebih jelas

#### Ditambahkan
- **🔧 Fitur Dev Container Baru**:
  - `azure-cli` dengan dukungan Bicep diaktifkan
  - `node:20` (versi LTS untuk template AZD)
  - `github-cli` untuk pengelolaan template
  - `docker-in-docker` untuk deployment aplikasi kontainer

- **🔌 Penerusan Port**: Port yang telah dikonfigurasi untuk pengembangan umum:
  - 8000 (Pratinjau MkDocs)
  - 3000 (Aplikasi web)
  - 5000 (Python Flask)
  - 8080 (API)

- **🧩 Ekstensi VS Code Baru**:
  - `ms-python.vscode-pylance` - IntelliSense Python yang disempurnakan
  - `ms-azuretools.vscode-azurefunctions` - Dukungan Azure Functions
  - `ms-azuretools.vscode-docker` - Dukungan Docker
  - `ms-azuretools.vscode-bicep` - Dukungan bahasa Bicep
  - `ms-azure-devtools.azure-resource-groups` - Manajemen sumber daya Azure
  - `yzhang.markdown-all-in-one` - Pengeditan Markdown
  - `DavidAnson.vscode-markdownlint` - Pemeriksaan lint Markdown
  - `bierner.markdown-mermaid` - Dukungan diagram Mermaid
  - `redhat.vscode-yaml` - Dukungan YAML (untuk azure.yaml)
  - `eamodio.gitlens` - Visualisasi Git
  - `mhutchie.git-graph` - Riwayat Git

- **⚙️ Pengaturan VS Code**: Menambahkan pengaturan default untuk interpreter Python, pemformatan saat disimpan, dan penghapusan spasi kosong

- **📦 Memperbarui requirements-dev.txt**:
  - Menambahkan plugin minify MkDocs
  - Menambahkan pre-commit untuk kualitas kode
  - Menambahkan paket Azure SDK (azure-identity, azure-mgmt-resource)

#### Diperbaiki
- **Perintah Pasca-Pembuatan**: Kini memverifikasi instalasi AZD dan Azure CLI saat kontainer dimulai

---

### [v3.11.0] - 2026-02-05

#### Penyempurnaan README agar Ramah bagi Pemula
**Versi ini secara signifikan menyempurnakan README.md agar lebih mudah diakses oleh pemula dan menambahkan sumber daya penting bagi pengembang AI.**

#### Ditambahkan
- **🆚 Perbandingan Azure CLI dan AZD**: Penjelasan yang jelas tentang kapan harus menggunakan setiap alat, disertai contoh praktis
- **🌟 Tautan AZD Pilihan**: Tautan langsung ke galeri templat komunitas dan sumber daya kontribusi:
  - [Galeri AZD Pilihan](https://azure.github.io/awesome-azd/) - 200+ templat siap diterapkan
  - [Kirim Templat](https://github.com/Azure/awesome-azd/issues) - Kontribusi komunitas
- **🎯 Panduan Mulai Cepat**: Bagian memulai yang disederhanakan menjadi 3 langkah (Instal → Masuk → Terapkan)
- **📊 Tabel Navigasi Berdasarkan Pengalaman**: Panduan jelas tentang titik awal berdasarkan pengalaman pengembang

#### Diubah
- **Struktur README**: Disusun ulang agar informasi disajikan secara bertahap — informasi penting di awal
- **Bagian Pendahuluan**: Ditulis ulang untuk menjelaskan "Keajaiban `azd up`" bagi pemula sepenuhnya
- **Konten Duplikat Dihapus**: Menghapus bagian pemecahan masalah yang duplikat
- **Perintah Pemecahan Masalah**: Diperbaiki `azd logs` rujukan agar menggunakan `azd monitor --logs`

#### Diperbaiki
- **🔐 Perintah Autentikasi**: Menambahkan `azd auth login` dan `azd auth logout` ke cheat-sheet.md
- **Rujukan Perintah Tidak Valid**: Menghapus sisa `azd logs` dari bagian pemecahan masalah README

#### Catatan
- **Cakupan**: Perubahan diterapkan pada README.md utama dan/cheat-sheet.md
- **Audiens Sasaran**: Penyempurnaan ini secara khusus ditujukan bagi pengembang yang baru mengenal AZD

---

### [v3.10.0] - 2026-02-05

#### Pembaruan Akurasi Perintah Azure Developer CLI
**Versi ini memperbaiki perintah AZD yang tidak ada di seluruh dokumentasi, sehingga semua contoh kode menggunakan sintaks Azure Developer CLI yang valid.**

#### Diperbaiki
- **🔧 Perintah AZD yang Tidak Ada Dihapus**: Audit menyeluruh dan koreksi perintah yang tidak valid:
  - `azd logs` (tidak ada) → diganti dengan `azd monitor --logs` atau alternatif Azure CLI
  - `azd service` subperintah (tidak ada) → diganti dengan `azd show` dan Azure CLI
  - `azd infra import/export/validate` (tidak ada) → dihapus atau diganti dengan alternatif yang valid
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` flag (tidak ada) → dihapus
  - `azd provision --what-if/--rollback` flag (tidak ada) → diperbarui agar menggunakan `--preview`
  - `azd config validate` (tidak ada) → diganti dengan `azd config list`
  - `azd info`, `azd history`, `azd metrics` (tidak ada) → dihapus

- **📚 File yang Diperbarui dengan Koreksi Perintah**:
  - `resources/cheat-sheet.md`: Perombakan besar pada referensi perintah
  - `docs/deployment/deployment-guide.md`: Strategi rollback dan deployment diperbaiki
  - `docs/troubleshooting/debugging.md`: Bagian analisis log dikoreksi
  - `docs/troubleshooting/common-issues.md`: Perintah pemecahan masalah diperbarui
  - `docs/troubleshooting/ai-troubleshooting.md`: Bagian debugging AZD diperbaiki
  - `docs/getting-started/azd-basics.md`: Perintah pemantauan dikoreksi
  - `docs/getting-started/first-project.md`: Contoh pemantauan dan debugging diperbarui
  - `docs/getting-started/installation.md`: Contoh bantuan dan versi diperbaiki
  - `docs/pre-deployment/application-insights.md`: Perintah untuk melihat log dikoreksi
  - `docs/pre-deployment/coordination-patterns.md`: Perintah debugging agen diperbaiki

- **📝 Referensi Versi Diperbarui**: 
  - `docs/getting-started/installation.md`: Mengubah versi `1.5.0` yang ditetapkan secara langsung menjadi versi umum `1.x.x` dengan tautan ke rilis

#### Diubah
- **Strategi Rollback**: Dokumentasi diperbarui agar menggunakan rollback berbasis Git (AZD tidak memiliki fitur rollback bawaan)
- **Melihat Log**: Mengganti referensi `azd logs` dengan `azd monitor --logs`, `azd monitor --live`, serta perintah Azure CLI
- **Bagian Performa**: Menghapus flag paralel/dan deployment inkremental yang tidak ada, serta memberikan alternatif yang valid

#### Detail Teknis
- **Perintah AZD yang Valid**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Flag azd monitor yang Valid**: `--live`, `--logs`, `--overview`
- **Fitur yang Dihapus**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Catatan
- **Verifikasi**: Perintah divalidasi terhadap Azure Developer CLI v1.23.x

---

### [v3.9.0] - 2026-02-05

#### Pembaruan Penyelesaian Lokakarya dan Kualitas Dokumentasi
**Versi ini menuntaskan modul lokakarya interaktif, memperbaiki semua tautan dokumentasi yang rusak, dan meningkatkan kualitas konten secara keseluruhan bagi pengembang AI yang menggunakan Microsoft AZD.**

#### Ditambahkan
- **📝 CONTRIBUTING.md**: Dokumen panduan kontribusi baru yang berisi:
  - Petunjuk yang jelas untuk melaporkan masalah dan mengusulkan perubahan
  - Standar dokumentasi untuk konten baru
  - Panduan contoh kode dan konvensi pesan commit
  - Informasi keterlibatan komunitas

#### Diselesaikan
- **🎯 Modul Lokakarya 7 (Penutup)**: Modul penutup yang telah diselesaikan sepenuhnya, mencakup:
  - Ringkasan menyeluruh pencapaian lokakarya
  - Bagian konsep utama yang telah dikuasai, mencakup AZD, templat, dan Microsoft Foundry
  - Rekomendasi untuk melanjutkan perjalanan belajar
  - Latihan tantangan lokakarya beserta tingkat kesulitannya
  - Tautan masukan dan dukungan komunitas

- **📚 Modul Lokakarya 3 (Menguraikan)**: Tujuan pembelajaran diperbarui, mencakup:
  - Panduan mengaktifkan GitHub Copilot dengan server MCP
  - Pemahaman tentang struktur folder templat AZD
  - Infrastruktur sebagai kode (Bicep) pola organisasi
  - Petunjuk lab praktik

- **🔧 Modul Lokakarya 6 (Pembongkaran)**: Diselesaikan dengan:
  - Tujuan pembersihan sumber daya dan pengelolaan biaya
  - `azd down` penggunaan untuk menonaktifkan penyediaan infrastruktur dengan aman
  - Panduan pemulihan layanan kognitif yang dihapus sementara
  - Usulan eksplorasi bonus untuk GitHub Copilot dan Azure Portal

#### Diperbaiki
- **🔗 Perbaikan Tautan Rusak**: Menyelesaikan lebih dari 15 tautan dokumentasi internal yang rusak:
  - `docs/ai-foundry/ai-model-deployment.md`: Memperbaiki jalur ke microsoft-foundry-integration.md
  - `docs/troubleshooting/ai-troubleshooting.md`: Memperbaiki jalur ai-model-deployment.md dan production-ai-practices.md
  - `docs/getting-started/first-project.md`: Mengganti cicd-integration.md yang tidak ada dengan deployment-guide.md
  - `examples/retail-scenario.md`: Memperbaiki jalur panduan FAQ dan pemecahan masalah
  - `examples/container-app/microservices/README.md`: Memperbaiki jalur beranda kursus dan panduan deployment
  - `resources/faq.md` dan `resources/glossary.md`: Memperbarui referensi bab AI
  - `course-outline.md`: Memperbaiki referensi panduan instruktur dan lab lokakarya AI

- **📅 Banner Status Lokakarya**: Diperbarui dari "Sedang Dibangun" menjadi status lokakarya aktif dengan tanggal Februari 2026

- **🔗 Navigasi Lokakarya**: Memperbaiki tautan navigasi yang rusak di README.md lokakarya yang mengarah ke folder lab-1-azd-basics yang tidak ada

#### Diubah
- **Presentasi Lokakarya**: Menghapus peringatan "sedang dibangun"; lokakarya kini telah selesai dan siap digunakan
- **Konsistensi Navigasi**: Memastikan semua modul lokakarya memiliki navigasi antarmodul yang sesuai
- **Referensi Jalur Pembelajaran**: Memperbarui referensi silang bab agar menggunakan jalur microsoft-foundry yang benar

#### Divalidasi
- ✅ Semua file Markdown berbahasa Inggris memiliki tautan internal yang valid
- ✅ Modul lokakarya 0–7 telah lengkap dengan tujuan pembelajaran
- ✅ Navigasi antar bab dan modul berfungsi dengan benar
- ✅ Konten sesuai untuk pengembang AI yang menggunakan Microsoft AZD
- ✅ Bahasa dan struktur yang ramah bagi pemula dipertahankan di seluruh materi
- ✅ CONTRIBUTING.md memberikan panduan yang jelas bagi kontributor komunitas

#### Implementasi Teknis
- **Validasi Tautan**: Skrip PowerShell otomatis memverifikasi semua tautan internal .md
- **Audit Konten**: Tinjauan manual atas kelengkapan lokakarya dan kesesuaiannya bagi pemula
- **Sistem Navigasi**: Pola navigasi bab dan modul yang konsisten diterapkan

#### Catatan
- **Cakupan**: Perubahan hanya diterapkan pada dokumentasi berbahasa Inggris
- **Terjemahan**: Folder terjemahan tidak diperbarui dalam versi ini (terjemahan otomatis akan disinkronkan nanti)
- **Durasi Lokakarya**: Lokakarya lengkap kini menyediakan 3–4 jam pembelajaran praktik

---

### [v3.8.0] - 2025-11-19

#### Dokumentasi Lanjutan: Pemantauan, Keamanan, dan Pola Multi-Agen
**Versi ini menambahkan pelajaran komprehensif berperingkat A tentang integrasi Application Insights, pola autentikasi, dan koordinasi multi-agen untuk deployment produksi.**

#### Ditambahkan
- **📊 Pelajaran Integrasi Application Insights**: di `docs/pre-deployment/application-insights.md`:
  - Deployment yang berfokus pada AZD dengan penyediaan otomatis
  - Templat Bicep lengkap untuk Application Insights + Log Analytics
  - Aplikasi Python yang berfungsi dengan telemetri khusus (Lebih dari 1.200 baris)
  - AI/pola pemantauan LLM (token model Microsoft Foundry/pelacakan biaya)
  - 6 diagram Mermaid (arsitektur, pelacakan terdistribusi, alur telemetri)
  - 3 latihan praktik (peringatan, dasbor, pemantauan AI)
  - Contoh kueri Kusto dan strategi pengoptimalan biaya
  - Streaming metrik langsung dan debugging waktu nyata
  - Waktu belajar 40–50 menit dengan pola siap produksi

- **🔐 Pelajaran Pola Autentikasi & Keamanan**: di `docs/getting-started/authsecurity.md`:
  - 3 pola autentikasi (string koneksi, Key Vault, identitas terkelola)
  - Templat infrastruktur Bicep lengkap untuk deployment yang aman
  - Kode aplikasi Node.js dengan integrasi Azure SDK
  - 3 latihan lengkap (mengaktifkan identitas terkelola, identitas yang ditetapkan pengguna, rotasi Key Vault)
  - Praktik terbaik keamanan dan konfigurasi RBAC
  - Panduan pemecahan masalah dan analisis biaya
  - Pola autentikasi tanpa kata sandi yang siap produksi

- **🤖 Pelajaran Pola Koordinasi Multi-Agen**: di `docs/pre-deployment/coordination-patterns.md`:
  - 5 pola koordinasi (sekuensial, paralel, hierarkis, berbasis peristiwa, konsensus)
  - Implementasi layanan orkestrator lengkap (Python/Flask, lebih dari 1.500 baris)
  - 3 implementasi agen khusus (Peneliti, Penulis, Editor)
  - Integrasi Service Bus untuk antrean pesan
  - Pengelolaan status Cosmos DB untuk sistem terdistribusi
  - 6 diagram Mermaid yang menunjukkan interaksi agen
  - 3 latihan tingkat lanjut (penanganan waktu habis, logika percobaan ulang, pemutus sirkuit)
  - Rincian biaya ($240-565/bulan) beserta strategi pengoptimalan
  - Integrasi Application Insights untuk pemantauan

#### Disempurnakan
- **Bab Pra-Deployment**: Kini mencakup pola pemantauan dan koordinasi yang komprehensif
- **Bab Persiapan**: Disempurnakan dengan pola autentikasi profesional
- **Kesiapan Produksi**: Cakupan lengkap, dari keamanan hingga observabilitas
- **Garis Besar Kursus**: Diperbarui untuk merujuk ke pelajaran baru di Bab 3 dan 6

#### Diubah
- **Progresi Pembelajaran**: Integrasi keamanan dan pemantauan yang lebih baik di seluruh kursus
- **Kualitas Dokumentasi**: Standar peringkat A yang konsisten (95-97%) di seluruh pelajaran baru
- **Pola Produksi**: Cakupan menyeluruh dari awal hingga akhir untuk deployment perusahaan

#### Ditingkatkan
- **Pengalaman Pengembang**: Jalur yang jelas dari pengembangan hingga pemantauan produksi
- **Standar Keamanan**: Pola profesional untuk pengelolaan autentikasi dan rahasia
- **Observabilitas**: Integrasi Application Insights lengkap dengan AZD
- **Beban Kerja AI**: Pemantauan khusus untuk model Microsoft Foundry dan sistem multi-agen

#### Divalidasi
- ✅ Semua pelajaran menyertakan kode lengkap yang berfungsi (bukan cuplikan)
- ✅ Diagram Mermaid untuk pembelajaran visual (total 19 di 3 pelajaran)
- ✅ Latihan praktik dengan langkah verifikasi (total 9)
- ✅ Templat Bicep siap produksi yang dapat diterapkan melalui `azd up`
- ✅ Analisis biaya dan strategi pengoptimalan
- ✅ Panduan pemecahan masalah dan praktik terbaik
- ✅ Pemeriksaan pemahaman dengan perintah verifikasi

#### Hasil Penilaian Dokumentasi
- **docs/pra-deployment/application-insights.md**: - Panduan pemantauan komprehensif
- **docs/persiapan/authsecurity.md**: - Pola keamanan profesional
- **docs/pra-deployment/coordination-patterns.md**: - Arsitektur multi-agen tingkat lanjut
- **Konten Baru Secara Keseluruhan**: - Standar kualitas tinggi yang konsisten

#### Implementasi Teknis
- **Application Insights**: Log Analytics + telemetri kustom + pelacakan terdistribusi
- **Autentikasi**: Identitas Terkelola + Key Vault + pola RBAC
- **Multi-Agen**: Service Bus + Cosmos DB + Container Apps + orkestrasi
- **Pemantauan**: Metrik langsung + kueri Kusto + pemberitahuan + dasbor
- **Manajemen Biaya**: Strategi sampling, kebijakan retensi, kontrol anggaran

### [v3.7.0] - 2025-11-19

#### Peningkatan Kualitas Dokumentasi dan Contoh Model Microsoft Foundry Baru
**Versi ini meningkatkan kualitas dokumentasi di seluruh repositori dan menambahkan contoh deployment Microsoft Foundry Models lengkap dengan antarmuka chat gpt-4.1.**

#### Ditambahkan
- **🤖 Contoh Chat Microsoft Foundry Models**: Deployment gpt-4.1 lengkap dengan implementasi yang berfungsi di `examples/azure-openai-chat/`:
  - Infrastruktur Microsoft Foundry Models lengkap (Deployment model gpt-4.1)
  - Antarmuka chat baris perintah Python dengan riwayat percakapan
  - Integrasi Key Vault untuk penyimpanan kunci API yang aman
  - Pelacakan penggunaan token dan estimasi biaya
  - Pembatasan laju dan penanganan kesalahan
  - README komprehensif dengan panduan deployment selama 35–45 menit
  - 11 file siap produksi (Templat Bicep, aplikasi Python, konfigurasi)
- **📚 Latihan Dokumentasi**: Menambahkan latihan praktik ke panduan konfigurasi:
  - Latihan 1: Konfigurasi multi-lingkungan (15 menit)
  - Latihan 2: Praktik pengelolaan rahasia (10 menit)
  - Kriteria keberhasilan dan langkah verifikasi yang jelas
- **✅ Verifikasi Deployment**: Menambahkan bagian verifikasi ke panduan deployment:
  - Prosedur pemeriksaan kesehatan
  - Daftar periksa kriteria keberhasilan
  - Keluaran yang diharapkan untuk semua perintah deployment
  - Referensi cepat pemecahan masalah

#### Disempurnakan
- **contoh/README.md**: Diperbarui agar mencapai kualitas A (93%):
  - Menambahkan azure-openai-chat ke semua bagian yang relevan
  - Memperbarui jumlah contoh lokal dari 3 menjadi 4
  - Menambahkan ke tabel Contoh Aplikasi AI
  - Mengintegrasikan ke Mulai Cepat untuk Pengguna Tingkat Menengah
  - Menambahkan ke bagian Templat Microsoft Foundry
  - Memperbarui Matriks Perbandingan dan bagian penemuan teknologi
- **Kualitas Dokumentasi**: Kualitas ditingkatkan dari B+ (87%) → A- (92%) di seluruh folder docs:
  - Menambahkan keluaran yang diharapkan pada contoh perintah penting
  - Menyertakan langkah verifikasi untuk perubahan konfigurasi
  - Meningkatkan pembelajaran praktik dengan latihan langsung

#### Diubah
- **Progres Pembelajaran**: Integrasi contoh AI yang lebih baik bagi pembelajar tingkat menengah
- **Struktur Dokumentasi**: Latihan yang lebih aplikatif dengan hasil yang jelas
- **Proses Verifikasi**: Menambahkan kriteria keberhasilan yang eksplisit pada alur kerja utama

#### Ditingkatkan
- **Pengalaman Pengembang**: Deployment Microsoft Foundry Models kini memerlukan waktu 35–45 menit (dibandingkan 60–90 menit untuk alternatif yang kompleks)
- **Transparansi Biaya**: Estimasi biaya yang jelas ($50-200/bulan) untuk contoh Microsoft Foundry Models
- **Jalur Pembelajaran**: Pengembang AI kini memiliki titik awal yang jelas dengan azure-openai-chat
- **Standar Dokumentasi**: Keluaran yang diharapkan dan langkah verifikasi yang konsisten

#### Divalidasi
- ✅ Contoh Microsoft Foundry Models berfungsi sepenuhnya dengan `azd up`
- ✅ Semua 11 file implementasi memiliki sintaks yang benar
- ✅ Petunjuk README sesuai dengan pengalaman deployment sebenarnya
- ✅ Tautan dokumentasi diperbarui di lebih dari 8 lokasi
- ✅ Indeks contoh secara akurat mencantumkan 4 contoh lokal
- ✅ Tidak ada tautan eksternal duplikat di tabel
- ✅ Semua referensi navigasi sudah benar

#### Implementasi Teknis
- **Arsitektur Microsoft Foundry Models**: Pola gpt-4.1 + Key Vault + Container Apps
- **Keamanan**: Siap menggunakan Identitas Terkelola, rahasia tersimpan di Key Vault
- **Pemantauan**: Integrasi Application Insights
- **Manajemen Biaya**: Pelacakan token dan optimalisasi penggunaan
- **Deployment**: Satu `azd up` perintah untuk penyiapan lengkap

### [v3.6.0] - 2025-11-19

#### Pembaruan Besar: Contoh Deployment Container App
**Versi ini memperkenalkan contoh deployment aplikasi kontainer yang komprehensif dan siap produksi menggunakan Azure Developer CLI (AZD)dengan dokumentasi lengkap dan integrasi ke jalur pembelajaran.**

#### Ditambahkan
- **🚀 Contoh Container App**: Contoh lokal baru di `examples/container-app/`:
  - [Panduan Utama](examples/container-app/README.md): Ikhtisar lengkap deployment berbasis kontainer, mulai cepat, pola produksi, dan pola lanjutan
  - [API Flask Sederhana](../../examples/container-app/simple-flask-api): REST API yang ramah bagi pemula, dengan penskalaan hingga nol, probe kesehatan, pemantauan, dan pemecahan masalah
  - [Arsitektur Microservices](../../examples/container-app/microservices): Deployment multi-layanan siap produksi (API Gateway, Product, Order, User, Notification), pengiriman pesan asinkron, Service Bus, Cosmos DB, Azure SQL, pelacakan terdistribusi, deployment blue-green/canary
- **Praktik Terbaik**: Keamanan, pemantauan, optimalisasi biaya, dan CI/Panduan CD untuk beban kerja berbasis kontainer
- **Contoh Kode**: Lengkap `azure.yaml`, templat Bicep, dan implementasi layanan multibahasa (Python, Node.js, C#, Go)
- **Pengujian & Pemecahan Masalah**: Skenario pengujian menyeluruh, perintah pemantauan, panduan pemecahan masalah

#### Diubah
- **README.md**: Diperbarui untuk menampilkan dan menautkan contoh container app baru di bagian "Contoh Lokal - Aplikasi Kontainer"
- **contoh/README.md**: Diperbarui untuk menyoroti contoh container app, menambahkan entri matriks perbandingan, dan memperbarui referensi/arsitektur teknologi
- **Garis Besar Kursus & Panduan Belajar**: Diperbarui untuk merujuk contoh container app dan pola deployment baru di bab-bab yang relevan

#### Divalidasi
- ✅ Semua contoh baru dapat di-deploy dengan `azd up` dan mengikuti praktik terbaik
- ✅ Tautan silang dan navigasi dokumentasi diperbarui
- ✅ Contoh mencakup skenario pemula hingga lanjutan, termasuk microservices produksi

#### Catatan
- **Cakupan**: Hanya dokumentasi dan contoh berbahasa Inggris
- **Langkah Berikutnya**: Perluas dengan pola kontainer lanjutan tambahan dan otomatisasi/CI/CD dalam rilis mendatang

### [v3.5.0] - 2025-11-19

#### Rebranding Produk: Microsoft Foundry
**Versi ini menerapkan perubahan nama produk secara menyeluruh dari "Microsoft Foundry" menjadi "Microsoft Foundry" di seluruh dokumentasi berbahasa Inggris, sesuai dengan rebranding resmi Microsoft.**

#### Diubah
- **🔄 Pembaruan Nama Produk**: Rebranding menyeluruh dari "Microsoft Foundry" menjadi "Microsoft Foundry"
  - Memperbarui semua referensi di seluruh dokumentasi berbahasa Inggris dalam `docs/` folder
  - Mengganti nama folder: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Mengganti nama file: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Total: 23 referensi konten diperbarui di 7 file dokumentasi

- **📁 Perubahan Struktur Folder**:
  - `docs/ai-foundry/` diubah namanya menjadi `docs/microsoft-foundry/`
  - Semua referensi silang diperbarui untuk mencerminkan struktur folder yang baru
  - Tautan navigasi divalidasi di seluruh dokumentasi

- **📄 Penggantian Nama File**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Semua tautan internal diperbarui agar merujuk ke nama file yang baru

#### File yang Diperbarui
- **Dokumentasi Bab** (7 file):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 3 pembaruan tautan navigasi
  - `docs/microsoft-foundry/ai-workshop-lab.md` - 4 referensi nama produk diperbarui
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Sudah menggunakan Microsoft Foundry (dari pembaruan sebelumnya)
  - `docs/microsoft-foundry/production-ai-practices.md` - 3 referensi diperbarui (ikhtisar, masukan komunitas, dokumentasi)
  - `docs/getting-started/azd-basics.md` - 4 tautan referensi silang diperbarui
  - `docs/getting-started/first-project.md` - 2 tautan navigasi bab diperbarui
  - `docs/getting-started/installation.md` - 2 tautan ke bab berikutnya diperbarui
  - `docs/troubleshooting/ai-troubleshooting.md` - 3 referensi diperbarui (navigasi, komunitas Discord)
  - `docs/troubleshooting/common-issues.md` - 1 tautan navigasi diperbarui
  - `docs/troubleshooting/debugging.md` - 1 tautan navigasi diperbarui

- **File Struktur Kursus** (2 file):
  - `README.md` - 17 referensi diperbarui (ikhtisar kursus, judul bab, bagian templat, wawasan komunitas)
  - `course-outline.md` - 14 referensi diperbarui (ikhtisar, tujuan pembelajaran, sumber daya bab)

#### Divalidasi
- ✅ Tidak ada lagi referensi jalur folder "ai-foundry" di dokumentasi berbahasa Inggris
- ✅ Tidak ada lagi referensi nama produk "Microsoft Foundry" di dokumentasi berbahasa Inggris
- ✅ Semua tautan navigasi berfungsi dengan struktur folder yang baru
- ✅ Penggantian nama file dan folder berhasil diselesaikan
- ✅ Referensi silang antarbab telah divalidasi

#### Catatan
- **Cakupan**: Perubahan diterapkan hanya pada dokumentasi berbahasa Inggris di `docs/` folder
- **Terjemahan**: Folder terjemahan (`translations/`) tidak diperbarui dalam versi ini
- **Lokakarya**: Materi lokakarya (`workshop/`) tidak diperbarui dalam versi ini
- **Contoh**: File contoh mungkin masih merujuk pada penamaan lama (akan ditangani dalam pembaruan mendatang)
- **Tautan Eksternal**: URL eksternal dan referensi repositori GitHub tidak berubah

#### Panduan Migrasi untuk Kontributor
Jika Anda memiliki cabang lokal atau dokumentasi yang merujuk pada struktur lama:
1. Perbarui referensi folder: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Perbarui referensi file: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Ganti nama produk: "Microsoft Foundry" → "Microsoft Foundry"
4. Validasi bahwa semua tautan dokumentasi internal tetap berfungsi

---

### [v3.4.0] - 2025-10-24

#### Peningkatan Pratinjau Infrastruktur dan Validasi
**Versi ini memperkenalkan dukungan komprehensif untuk fitur pratinjau Azure Developer CLI yang baru dan meningkatkan pengalaman pengguna lokakarya.**

#### Ditambahkan
- **🧪 Dokumentasi Fitur azd provision --preview**: Cakupan komprehensif kemampuan pratinjau infrastruktur yang baru
  - Referensi perintah dan contoh penggunaan dalam lembar contekan
  - Integrasi terperinci dalam panduan penyediaan beserta kasus penggunaan dan manfaatnya
  - Integrasi pemeriksaan pra-penerbangan untuk validasi deployment yang lebih aman
  - Pembaruan panduan memulai dengan praktik deployment yang mengutamakan keselamatan
- **🚧 Spanduk Status Lokakarya**: Spanduk HTML profesional yang menunjukkan status pengembangan lokakarya
  - Desain gradasi dengan indikator konstruksi untuk komunikasi yang jelas kepada pengguna
  - Stempel waktu pembaruan terakhir demi transparansi
  - Desain responsif seluler untuk semua jenis perangkat

#### Disempurnakan
- **Keamanan Infrastruktur**: Fungsionalitas pratinjau diintegrasikan di seluruh dokumentasi deployment
- **Validasi Sebelum Deployment**: Skrip otomatis kini menyertakan pengujian pratinjau infrastruktur
- **Alur Kerja Pengembang**: Urutan perintah diperbarui agar menyertakan pratinjau sebagai praktik terbaik
- **Pengalaman Lokakarya**: Pengguna mendapatkan ekspektasi yang jelas mengenai status pengembangan konten

#### Diubah
- **Praktik Terbaik Deployment**: Alur kerja yang mengutamakan pratinjau kini direkomendasikan
- **Alur Dokumentasi**: Validasi infrastruktur dipindahkan ke tahap lebih awal dalam proses pembelajaran
- **Penyajian Lokakarya**: Komunikasi status profesional dengan linimasa pengembangan yang jelas

#### Ditingkatkan
- **Pendekatan yang Mengutamakan Keselamatan**: Perubahan infrastruktur kini dapat divalidasi sebelum deployment
- **Kolaborasi Tim**: Hasil pratinjau dapat dibagikan untuk ditinjau dan disetujui
- **Kesadaran Biaya**: Pemahaman biaya sumber daya yang lebih baik sebelum penyediaan
- **Mitigasi Risiko**: Kegagalan deployment berkurang berkat validasi sebelumnya

#### Implementasi Teknis
- **Integrasi Multi-Dokumen**: Fitur pratinjau didokumentasikan di 4 file utama
- **Pola Perintah**: Sintaks dan contoh yang konsisten di seluruh dokumentasi
- **Integrasi Praktik Terbaik**: Pratinjau disertakan dalam alur kerja dan skrip validasi
- **Indikator Visual**: Penanda fitur BARU yang jelas agar mudah ditemukan

#### Infrastruktur Lokakarya
- **Komunikasi Status**: Spanduk HTML profesional dengan gaya gradasi
- **Pengalaman Pengguna**: Status pengembangan yang jelas mencegah kebingungan
- **Penyajian Profesional**: Menjaga kredibilitas repositori sekaligus menetapkan ekspektasi
- **Transparansi Linimasa**: Stempel waktu pembaruan terakhir Oktober 2025 sebagai bentuk akuntabilitas

### [v3.3.0] - 2025-09-24

#### Materi Lokakarya yang Disempurnakan dan Pengalaman Pembelajaran Interaktif
**Versi ini memperkenalkan materi lokakarya komprehensif dengan panduan interaktif berbasis browser dan jalur pembelajaran terstruktur.**

#### Ditambahkan
- **🎥 Panduan Lokakarya Interaktif**: Pengalaman lokakarya berbasis browser dengan kemampuan pratinjau MkDocs
- **📝 Petunjuk Lokakarya Terstruktur**: Jalur pembelajaran terpandu 7 langkah, dari penemuan hingga kustomisasi
  - 0-Pengenalan: Ikhtisar dan penyiapan lokakarya
  - 1-Pilih-Templat-AI: Proses penemuan dan pemilihan templat
  - 2-Validasi-Templat-AI: Prosedur deployment dan validasi
  - 3-Uraikan-Templat-AI: Memahami arsitektur templat
  - 4-Konfigurasi-Templat-AI: Konfigurasi dan kustomisasi
  - 5-Kustomisasi-Templat-AI: Modifikasi dan iterasi lanjutan
  - 6-Hapus-Infrastruktur: Pembersihan dan pengelolaan sumber daya
  - 7-Penutup: Ringkasan dan langkah selanjutnya
- **🛠️ Perangkat Lokakarya**: Konfigurasi MkDocs dengan tema Material untuk meningkatkan pengalaman belajar
- **🎯 Jalur Pembelajaran Praktik**: Metodologi 3 langkah (Penemuan → Deployment → Kustomisasi)
- **📱 Integrasi GitHub Codespaces**: Penyiapan lingkungan pengembangan yang lancar

#### Disempurnakan
- **Lab Lokakarya AI**: Diperluas dengan pengalaman belajar terstruktur yang komprehensif selama 2–3 jam
- **Dokumentasi Lokakarya**: Penyajian profesional dengan navigasi dan alat bantu visual
- **Progres Pembelajaran**: Panduan langkah demi langkah yang jelas, mulai dari pemilihan templat hingga deployment produksi
- **Pengalaman Pengembang**: Perangkat terintegrasi untuk alur kerja pengembangan yang lebih efisien

#### Ditingkatkan
- **Aksesibilitas**: Antarmuka berbasis browser dengan pencarian, fungsi salin, dan pengalih tema
- **Pembelajaran Mandiri**: Struktur lokakarya fleksibel yang mengakomodasi kecepatan belajar berbeda
- **Penerapan Praktis**: Skenario deployment templat AI di dunia nyata
- **Integrasi Komunitas**: Integrasi Discord untuk dukungan dan kolaborasi lokakarya

#### Fitur Lokakarya
- **Pencarian Bawaan**: Penemuan kata kunci dan pelajaran secara cepat
- **Salin Blok Kode**: Fungsi salin saat diarahkan untuk semua contoh kode
- **Alihkan Tema**: Gelap/dukungan mode terang untuk preferensi berbeda
- **Aset Visual**: Tangkapan layar dan diagram untuk meningkatkan pemahaman
- **Integrasi Bantuan**: Akses Discord langsung untuk dukungan komunitas

### [v3.2.0] - 2025-09-17

#### Perombakan Besar Navigasi dan Sistem Pembelajaran Berbasis Bab
**Versi ini memperkenalkan struktur pembelajaran berbasis bab yang menyeluruh dengan navigasi yang ditingkatkan di seluruh repositori.**

#### Ditambahkan
- **📚 Sistem Pembelajaran Berbasis Bab**: Menyusun ulang seluruh kursus menjadi 8 bab pembelajaran progresif
  - Bab 1: Dasar-Dasar & Mulai Cepat (⭐ - 30–45 menit)
  - Bab 2: Pengembangan yang Mengutamakan AI (⭐⭐ - 1–2 jam)
  - Bab 3: Konfigurasi & Autentikasi (⭐⭐ - 45–60 menit)
  - Bab 4: Infrastruktur sebagai Kode & Deployment (⭐⭐⭐ - 1–1,5 jam)
  - Bab 5: Solusi AI Multi-Agen (⭐⭐⭐⭐ - 2–3 jam)
  - Bab 6: Validasi & Perencanaan Pra-Deployment (⭐⭐ - 1 jam)
  - Bab 7: Pemecahan Masalah & Debugging (⭐⭐ - 1–1,5 jam)
  - Bab 8: Pola Produksi & Perusahaan (⭐⭐⭐⭐ - 2–3 jam)
- **📚 Sistem Navigasi Menyeluruh**: Header dan footer navigasi yang konsisten di seluruh dokumentasi
- **🎯 Pelacakan Progres**: Daftar periksa penyelesaian kursus dan sistem verifikasi pembelajaran
- **🗺Panduan Jalur Pembelajaran**: Titik awal yang jelas untuk berbagai tingkat pengalaman dan sasaran
- **🔗 Navigasi Referensi Silang**: Bab terkait dan prasyarat ditautkan dengan jelas

#### Disempurnakan
- **Struktur README**: Diubah menjadi platform pembelajaran terstruktur dengan pengaturan berbasis bab
- **Navigasi Dokumentasi**: Setiap halaman kini menyertakan konteks bab dan panduan progres
- **Pengaturan Template**: Contoh dan template dipetakan ke bab pembelajaran yang sesuai
- **Integrasi Sumber Daya**: Lembar contekan, FAQ, dan panduan belajar dihubungkan ke bab yang relevan
- **Integrasi Lokakarya**: Lab praktik dipetakan ke berbagai tujuan pembelajaran bab

#### Diubah
- **Progres Pembelajaran**: Beralih dari dokumentasi linear ke pembelajaran fleksibel berbasis bab
- **Penempatan Konfigurasi**: Memindahkan panduan konfigurasi ke Bab 3 untuk alur pembelajaran yang lebih baik
- **Integrasi Konten AI**: Integrasi konten khusus AI yang lebih baik di sepanjang perjalanan pembelajaran
- **Konten Produksi**: Pola lanjutan dikonsolidasikan di Bab 8 untuk peserta tingkat perusahaan

#### Ditingkatkan
- **Pengalaman Pengguna**: Jejak navigasi yang jelas dan indikator progres bab
- **Aksesibilitas**: Pola navigasi konsisten untuk memudahkan penelusuran kursus
- **Penyajian Profesional**: Struktur kursus bergaya universitas yang sesuai untuk pelatihan akademis dan perusahaan
- **Efisiensi Pembelajaran**: Waktu untuk menemukan konten yang relevan berkurang berkat pengaturan yang lebih baik

#### Implementasi Teknis
- **Header Navigasi**: Navigasi bab distandardisasi di lebih dari 40 file dokumentasi
- **Navigasi Footer**: Panduan progres dan indikator penyelesaian bab yang konsisten
- **Penautan Silang**: Sistem tautan internal menyeluruh yang menghubungkan konsep terkait
- **Pemetaan Bab**: Template dan contoh dikaitkan dengan jelas ke tujuan pembelajaran

#### Penyempurnaan Panduan Belajar
- **📚 Tujuan Pembelajaran Menyeluruh**: Menyusun ulang panduan belajar agar selaras dengan sistem 8 bab
- **🎯 Penilaian Berbasis Bab**: Setiap bab mencakup tujuan pembelajaran khusus dan latihan praktis
- **📋 Pelacakan Progres**: Jadwal belajar mingguan dengan hasil terukur dan daftar periksa penyelesaian
- **❓ Pertanyaan Penilaian**: Pertanyaan validasi pengetahuan untuk setiap bab dengan hasil profesional
- **🛠Latihan Praktis**: Kegiatan praktik dengan skenario deployment nyata dan pemecahan masalah
- **📊 Progres Keterampilan**: Kemajuan yang jelas dari konsep dasar ke pola perusahaan dengan fokus pada pengembangan karier
- **🎓 Kerangka Sertifikasi**: Hasil pengembangan profesional dan sistem pengakuan komunitas
- **⏱Pengelolaan Linimasa**: Rencana pembelajaran terstruktur selama 10 minggu dengan validasi pencapaian

### [v3.1.0] - 2025-09-17

#### Solusi AI Multi-Agen yang Disempurnakan
**Versi ini menyempurnakan solusi ritel multi-agen dengan penamaan agen yang lebih baik dan dokumentasi yang ditingkatkan.**

#### Diubah
- **Terminologi Multi-Agen**: Mengganti "agen Cora" dengan "agen Customer" di seluruh solusi ritel multi-agen agar lebih mudah dipahami
- **Arsitektur Agen**: Memperbarui semua dokumentasi, template ARM, dan contoh kode agar menggunakan penamaan "agen Customer" yang konsisten
- **Contoh Konfigurasi**: Memodernisasi pola konfigurasi agen dengan konvensi penamaan yang diperbarui
- **Konsistensi Dokumentasi**: Memastikan semua referensi menggunakan nama agen yang profesional dan deskriptif

#### Disempurnakan
- **Paket Template ARM**: Memperbarui retail-multiagent-arm-template dengan referensi agen Customer
- **Diagram Arsitektur**: Memperbarui diagram Mermaid dengan penamaan agen yang diperbarui
- **Contoh Kode**: Kelas Python dan contoh implementasi kini menggunakan penamaan CustomerAgent
- **Variabel Lingkungan**: Memperbarui semua skrip deployment agar menggunakan CUSTOMER_AGENT_NAME konvensi

#### Ditingkatkan
- **Pengalaman Developer**: Peran dan tanggung jawab agen dijelaskan dengan lebih baik dalam dokumentasi
- **Kesiapan Produksi**: Keselarasan yang lebih baik dengan konvensi penamaan perusahaan
- **Materi Pembelajaran**: Penamaan agen yang lebih intuitif untuk keperluan pembelajaran
- **Kemudahan Penggunaan Template**: Pemahaman yang lebih mudah tentang fungsi agen dan pola deployment

#### Detail Teknis
- Memperbarui diagram arsitektur Mermaid dengan referensi CustomerAgent
- Mengganti nama kelas CoraAgent dengan CustomerAgent dalam contoh Python
- Mengubah konfigurasi JSON template ARM agar menggunakan jenis agen "customer"
- Memperbarui variabel lingkungan dari CORA_AGENT_* menjadi CUSTOMER_AGENT_* pola
- Memperbarui semua perintah deployment dan konfigurasi kontainer

### [v3.0.0] - 2025-09-12

#### Perubahan Besar - Fokus Developer AI dan Integrasi Microsoft Foundry
**Versi ini mengubah repositori menjadi sumber pembelajaran komprehensif yang berfokus pada AI dengan integrasi Microsoft Foundry.**

#### Ditambahkan
- **🤖 Jalur Pembelajaran yang Mengutamakan AI**: Perombakan menyeluruh yang memprioritaskan developer dan engineer AI
- **Panduan Integrasi Microsoft Foundry**: Dokumentasi menyeluruh untuk menghubungkan AZD dengan layanan Microsoft Foundry
- **Pola Deployment Model AI**: Panduan terperinci tentang pemilihan model, konfigurasi, dan strategi deployment produksi
- **Lab Lokakarya AI**: Lokakarya praktik selama 2–3 jam untuk mengubah aplikasi AI menjadi solusi yang dapat di-deploy dengan AZD
- **Praktik Terbaik AI Produksi**: Pola siap perusahaan untuk menskalakan, memantau, dan mengamankan beban kerja AI
- **Panduan Pemecahan Masalah Khusus AI**: Panduan pemecahan masalah menyeluruh untuk Microsoft Foundry Models, Cognitive Services, dan masalah deployment AI
- **Galeri Template AI**: Koleksi unggulan template Microsoft Foundry beserta tingkat kompleksitasnya
- **Materi Lokakarya**: Struktur lokakarya lengkap dengan lab praktik dan materi referensi

#### Disempurnakan
- **Struktur README**: Berfokus pada developer AI dengan data minat komunitas sebesar 45% dari Discord Microsoft Foundry
- **Jalur Pembelajaran**: Perjalanan khusus developer AI di samping jalur tradisional untuk pelajar dan engineer DevOps
- **Rekomendasi Template**: Template AI unggulan termasuk azure-search-openai-demo, contoso-chat, dan openai-chat-app-quickstart
- **Integrasi Komunitas**: Dukungan komunitas Discord yang ditingkatkan dengan kanal dan diskusi khusus AI

#### Fokus Keamanan & Produksi
- **Pola Managed Identity**: Konfigurasi autentikasi dan keamanan khusus AI
- **Optimalisasi Biaya**: Pelacakan penggunaan token dan kontrol anggaran untuk beban kerja AI
- **Deployment Multiwilayah**: Strategi deployment aplikasi AI global
- **Pemantauan Performa**: Metrik khusus AI dan integrasi Application Insights

#### Kualitas Dokumentasi
- **Struktur Kursus Linear**: Progres logis dari pola deployment AI pemula hingga lanjutan
- **URL Tervalidasi**: Semua tautan repositori eksternal telah diverifikasi dan dapat diakses
- **Referensi Lengkap**: Semua tautan dokumentasi internal telah divalidasi dan berfungsi
- **Siap Produksi**: Pola deployment perusahaan dengan contoh dunia nyata

### [v2.0.0] - 2025-09-09

#### Perubahan Besar - Perombakan Repositori dan Penyempurnaan Profesional
**Versi ini merupakan perombakan signifikan terhadap struktur repositori dan penyajian konten.**

#### Ditambahkan
- **Kerangka Pembelajaran Terstruktur**: Semua halaman dokumentasi kini menyertakan bagian Pendahuluan, Sasaran Pembelajaran, dan Hasil Pembelajaran
- **Sistem Navigasi**: Menambahkan tautan Pelajaran Sebelumnya/dan Pelajaran Berikutnya di seluruh dokumentasi untuk memandu progres pembelajaran
- **Panduan Belajar**: study-guide.md yang menyeluruh dengan tujuan pembelajaran, latihan praktik, dan materi penilaian
- **Penyajian Profesional**: Menghapus semua ikon emoji untuk meningkatkan aksesibilitas dan tampilan profesional
- **Struktur Konten yang Disempurnakan**: Pengaturan dan alur materi pembelajaran yang ditingkatkan

#### Diubah
- **Format Dokumentasi**: Menstandarkan semua dokumentasi dengan struktur konsisten yang berfokus pada pembelajaran
- **Alur Navigasi**: Menerapkan progres logis di seluruh materi pembelajaran
- **Penyajian Konten**: Menghapus elemen dekoratif dan menggantinya dengan format yang jelas dan profesional
- **Struktur Tautan**: Memperbarui semua tautan internal untuk mendukung sistem navigasi baru

#### Ditingkatkan
- **Aksesibilitas**: Menghapus ketergantungan pada emoji agar lebih kompatibel dengan pembaca layar
- **Tampilan Profesional**: Penyajian bersih bergaya akademis yang sesuai untuk pembelajaran perusahaan
- **Pengalaman Pembelajaran**: Pendekatan terstruktur dengan sasaran dan hasil yang jelas untuk setiap pelajaran
- **Pengaturan Konten**: Alur logis yang lebih baik dan keterkaitan antartopik terkait

### [v1.0.0] - 2025-09-09

#### Rilis Awal - Repositori Pembelajaran AZD Menyeluruh

#### Ditambahkan
- **Struktur Dokumentasi Inti**
  - Seri panduan lengkap untuk memulai
  - Dokumentasi deployment dan penyediaan sumber daya yang menyeluruh
  - Sumber daya pemecahan masalah dan panduan debugging terperinci
  - Alat dan prosedur validasi pra-deployment

- **Modul Memulai**
  - Dasar-Dasar AZD: Konsep dan terminologi inti
  - Panduan Instalasi: Petunjuk penyiapan khusus platform
  - Panduan Konfigurasi: Penyiapan lingkungan dan autentikasi
  - Tutorial Proyek Pertama: Pembelajaran praktik langkah demi langkah

- **Modul Deployment dan Penyediaan Sumber Daya**
  - Panduan Deployment: Dokumentasi alur kerja lengkap
  - Panduan Penyediaan Sumber Daya: Infrastruktur sebagai Kode dengan Bicep
  - Praktik terbaik untuk deployment produksi
  - Pola arsitektur multi-layanan

- **Modul Validasi Pra-Deployment**
  - Perencanaan Kapasitas: Validasi ketersediaan sumber daya Azure
  - Pemilihan SKU: Panduan tingkat layanan yang menyeluruh
  - Pemeriksaan Pra-Penerbangan: Skrip validasi otomatis (PowerShell dan Bash)
  - Alat estimasi biaya dan perencanaan anggaran

- **Modul Pemecahan Masalah**
  - Masalah Umum: Masalah yang sering ditemui dan solusinya
  - Panduan Debugging: Metodologi pemecahan masalah sistematis
  - Teknik dan alat diagnostik tingkat lanjut
  - Pemantauan dan optimalisasi performa

- **Sumber Daya dan Referensi**
  - Lembar Contekan Perintah: Referensi cepat untuk perintah penting
  - Glosarium: Definisi terminologi dan akronim yang menyeluruh
  - FAQ: Jawaban terperinci untuk pertanyaan umum
  - Tautan sumber daya eksternal dan koneksi komunitas

- **Contoh dan Template**
  - Contoh Aplikasi Web Sederhana
  - Template deployment Situs Web Statis
  - Konfigurasi Aplikasi Kontainer
  - Pola integrasi basis data
  - Contoh arsitektur microservices
  - Implementasi fungsi serverless

#### Fitur
- **Dukungan Multi-Platform**: Panduan instalasi dan konfigurasi untuk Windows, macOS, dan Linux
- **Berbagai Tingkat Keahlian**: Konten yang dirancang untuk pelajar hingga developer profesional
- **Fokus Praktis**: Contoh praktik dan skenario dunia nyata
- **Cakupan Menyeluruh**: Dari konsep dasar hingga pola perusahaan tingkat lanjut
- **Pendekatan yang Mengutamakan Keamanan**: Praktik terbaik keamanan yang diterapkan di seluruh materi
- **Optimalisasi Biaya**: Panduan untuk deployment hemat biaya dan pengelolaan sumber daya

#### Kualitas Dokumentasi
- **Contoh Kode Terperinci**: Contoh kode praktis yang telah diuji
- **Petunjuk Langkah demi Langkah**: Panduan yang jelas dan dapat ditindaklanjuti
- **Penanganan Kesalahan Menyeluruh**: Pemecahan masalah umum
- **Integrasi Praktik Terbaik**: Standar dan rekomendasi industri
- **Kompatibilitas Versi**: Selalu diperbarui dengan layanan Azure dan fitur azd terbaru

## Penyempurnaan Mendatang yang Direncanakan

### Versi 3.1.0 (Direncanakan)
#### Ekspansi Platform AI
- **Dukungan Multi-Model**: Pola integrasi untuk Hugging Face, Azure Machine Learning, dan model kustom
- **Kerangka Kerja Agen AI**: Template untuk deployment LangChain, Semantic Kernel, dan AutoGen
- **Pola RAG Lanjutan**: Opsi basis data vektor selain Azure AI Search (Pinecone, Weaviate, dll.)
- **Observabilitas AI**: Pemantauan yang ditingkatkan untuk performa model, penggunaan token, dan kualitas respons

#### Pengalaman Developer
- **Ekstensi VS Code**: Pengalaman pengembangan AZD + Microsoft Foundry terintegrasi
- **Integrasi GitHub Copilot**: Pembuatan template AZD dengan bantuan AI
- **Tutorial Interaktif**: Latihan pengodean praktik dengan validasi otomatis untuk skenario AI
- **Konten Video**: Tutorial video pelengkap bagi pembelajar visual yang berfokus pada deployment AI

### Versi 4.0.0 (Direncanakan)
#### Pola AI Perusahaan
- **Kerangka Tata Kelola**: Tata kelola model AI, kepatuhan, dan jejak audit
- **AI Multi-Tenant**: Pola untuk melayani banyak pelanggan dengan layanan AI yang terisolasi
- **Deployment AI Edge**: Integrasi dengan Azure IoT Edge dan instans kontainer
- **AI Cloud Hibrida**: Pola deployment multi-cloud dan hibrida untuk beban kerja AI

#### Fitur Lanjutan
- **Otomatisasi Pipeline AI**: Integrasi MLOps dengan pipeline Azure Machine Learning
- **Keamanan Tingkat Lanjut**: Pola zero-trust, endpoint privat, dan perlindungan ancaman tingkat lanjut
- **Optimalisasi Performa**: Strategi penyetelan dan penskalaan tingkat lanjut untuk aplikasi AI berthroughput tinggi
- **Distribusi Global**: Pola pengiriman konten dan caching edge untuk aplikasi AI

### Versi 3.0.0 (Direncanakan) - Digantikan oleh Rilis Saat Ini
#### Penambahan yang Diusulkan - Kini Diimplementasikan di v3.0.0
- ✅ **Konten Berfokus AI**: Integrasi Microsoft Foundry yang menyeluruh (Selesai)
- ✅ **Tutorial Interaktif**: Lab lokakarya AI praktik (Selesai)
- ✅ **Modul Keamanan Tingkat Lanjut**: Pola keamanan khusus AI (Selesai)
- ✅ **Optimasi Performa**: Strategi penyetelan beban kerja AI (Selesai)

### Versi 2.1.0 (Direncanakan) - Diimplementasikan sebagian di v3.0.0
#### Penyempurnaan Minor - Beberapa Selesai pada Rilis Saat Ini
- ✅ **Contoh Tambahan**: Skenario penerapan yang berfokus pada AI (Selesai)
- ✅ **FAQ yang Diperluas**: Pertanyaan dan pemecahan masalah khusus AI (Selesai)
- **Integrasi Alat**: Panduan integrasi IDE dan editor yang disempurnakan
- ✅ **Perluasan Pemantauan**: Pola pemantauan dan pemberitahuan khusus AI (Selesai)

#### Masih Direncanakan untuk Rilis Mendatang
- **Dokumentasi Ramah Seluler**: Desain responsif untuk pembelajaran melalui perangkat seluler
- **Akses Offline**: Paket dokumentasi yang dapat diunduh
- **Integrasi IDE yang Disempurnakan**: Ekstensi VS Code untuk alur kerja AZD + AI
- **Dasbor Komunitas**: Metrik komunitas dan pelacakan kontribusi secara real-time

## Berkontribusi pada Catatan Perubahan

### Melaporkan Perubahan
Saat berkontribusi pada repositori ini, pastikan entri catatan perubahan mencakup:

1. **Nomor Versi**: Mengikuti pembuatan versi semantik (major.minor.patch)
2. **Tanggal**: Tanggal rilis atau pembaruan dalam format YYYY-MM-DD
3. **Kategori**: Ditambahkan, Diubah, Tidak Berlaku Lagi, Dihapus, Diperbaiki, Keamanan
4. **Deskripsi yang Jelas**: Deskripsi ringkas tentang perubahan yang dilakukan
5. **Penilaian Dampak**: Dampak perubahan terhadap pengguna yang sudah ada

### Kategori Perubahan

#### Ditambahkan
- Fitur, bagian dokumentasi, atau kemampuan baru
- Contoh, templat, atau sumber belajar baru
- Alat, skrip, atau utilitas tambahan

#### Diubah
- Modifikasi pada fungsionalitas atau dokumentasi yang sudah ada
- Pembaruan untuk meningkatkan kejelasan atau akurasi
- Penyusunan ulang konten atau organisasi

#### Tidak Berlaku Lagi
- Fitur atau pendekatan yang mulai dihentikan
- Bagian dokumentasi yang dijadwalkan untuk dihapus
- Metode yang memiliki alternatif lebih baik

#### Dihapus
- Fitur, dokumentasi, atau contoh yang tidak lagi relevan
- Informasi usang atau pendekatan yang tidak berlaku lagi
- Konten yang berulang atau telah digabungkan

#### Diperbaiki
- Koreksi atas kesalahan dalam dokumentasi atau kode
- Penyelesaian masalah atau kendala yang dilaporkan
- Peningkatan akurasi atau fungsionalitas

#### Keamanan
- Penyempurnaan atau perbaikan terkait keamanan
- Pembaruan praktik terbaik keamanan
- Penyelesaian kerentanan keamanan

### Panduan Pembuatan Versi Semantik

#### Versi Mayor (X.0.0)
- Perubahan yang merusak kompatibilitas dan memerlukan tindakan pengguna
- Penyusunan ulang konten atau organisasi secara signifikan
- Perubahan yang mengubah pendekatan atau metodologi mendasar

#### Versi Minor (X.Y.0)
- Fitur atau konten baru yang ditambahkan
- Penyempurnaan yang tetap kompatibel dengan versi sebelumnya
- Contoh, alat, atau sumber daya tambahan

#### Versi Patch (X.Y.Z)
- Perbaikan bug dan koreksi
- Penyempurnaan kecil pada konten yang sudah ada
- Klarifikasi dan penyempurnaan kecil

## Masukan dan Saran Komunitas

Kami sangat mendorong masukan dari komunitas untuk menyempurnakan sumber belajar ini:

### Cara Memberikan Masukan
- **Issue GitHub**: Laporkan masalah atau sarankan penyempurnaan (Masalah khusus AI juga dipersilakan)
- **Diskusi Discord**: Bagikan ide dan berinteraksi dengan komunitas Microsoft Foundry
- **Pull Request**: Berkontribusi langsung untuk menyempurnakan konten, khususnya templat dan panduan AI
- **Discord Microsoft Foundry**: Ikut serta di #kanal Azure untuk diskusi AZD + AI
- **Forum Komunitas**: Ikut serta dalam diskusi yang lebih luas untuk pengembang Azure

### Kategori Masukan
- **Akurasi Konten AI**: Koreksi informasi integrasi dan penerapan layanan AI
- **Pengalaman Belajar**: Saran untuk meningkatkan alur pembelajaran bagi pengembang AI
- **Konten AI yang Belum Tersedia**: Permintaan templat, pola, atau contoh AI tambahan
- **Aksesibilitas**: Penyempurnaan untuk memenuhi beragam kebutuhan belajar
- **Integrasi Alat AI**: Saran untuk integrasi alur kerja pengembangan AI yang lebih baik
- **Pola AI Produksi**: Permintaan pola penerapan AI perusahaan

### Komitmen Respons
- **Respons terhadap Issue**: Dalam 48 jam untuk masalah yang dilaporkan
- **Permintaan Fitur**: Dievaluasi dalam satu minggu
- **Kontribusi Komunitas**: Ditinjau dalam satu minggu
- **Masalah Keamanan**: Prioritas segera dengan respons yang dipercepat

## Jadwal Pemeliharaan

### Pembaruan Berkala
- **Tinjauan Bulanan**: Akurasi konten dan validasi tautan
- **Pembaruan Triwulanan**: Penambahan dan penyempurnaan konten utama
- **Tinjauan Semesteran**: Penyusunan ulang dan penyempurnaan menyeluruh
- **Rilis Tahunan**: Pembaruan versi mayor dengan penyempurnaan signifikan

### Pemantauan dan Jaminan Kualitas
- **Pengujian Otomatis**: Validasi rutin contoh kode dan tautan
- **Integrasi Masukan Komunitas**: Penerapan saran pengguna secara berkala
- **Pembaruan Teknologi**: Penyesuaian dengan layanan Azure dan rilis azd terbaru
- **Audit Aksesibilitas**: Tinjauan berkala terhadap prinsip desain inklusif

## Kebijakan Dukungan Versi

### Dukungan Versi Saat Ini
- **Versi Mayor Terbaru**: Dukungan penuh dengan pembaruan rutin
- **Versi Mayor Sebelumnya**: Pembaruan keamanan dan perbaikan kritis selama 12 bulan
- **Versi Lama**: Hanya dukungan komunitas, tanpa pembaruan resmi

### Panduan Migrasi
Saat versi mayor dirilis, kami menyediakan:
- **Panduan Migrasi**: Petunjuk transisi langkah demi langkah
- **Catatan Kompatibilitas**: Detail tentang perubahan yang merusak kompatibilitas
- **Dukungan Alat**: Skrip atau utilitas untuk membantu migrasi
- **Dukungan Komunitas**: Forum khusus untuk pertanyaan migrasi

---

**Navigasi**
- **Pelajaran Sebelumnya**: [Panduan Belajar](resources/study-guide.md)
- **Pelajaran Berikutnya**: Kembali ke [README Utama](README.md)

**Tetap Terinformasi**: Pantau repositori ini untuk mendapatkan pemberitahuan tentang rilis baru dan pembaruan penting pada materi pembelajaran.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->