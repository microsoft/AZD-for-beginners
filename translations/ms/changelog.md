# Changelog - AZD Untuk Pemula

## Pengenalan

Changelog ini mendokumentasikan semua perubahan, kemas kini dan penambahbaikan penting pada repositori AZD Untuk Pemula. Kami mengikut prinsip pemversian semantik dan menyelenggara log ini untuk membantu pengguna memahami perubahan antara versi.

## Matlamat Pembelajaran

Dengan menyemak changelog ini, anda akan dapat:
- Mengetahui ciri dan kandungan baharu
- Memahami penambahbaikan yang dibuat pada dokumentasi sedia ada
- Menjejaki pembetulan pepijat untuk memastikan ketepatan
- Mengikuti perkembangan bahan pembelajaran dari semasa ke semasa

## Hasil Pembelajaran

Selepas menyemak entri changelog, anda akan dapat:
- Mengenal pasti kandungan dan sumber baharu yang tersedia untuk pembelajaran
- Memahami bahagian yang telah dikemas kini atau ditambah baik
- Merancang laluan pembelajaran berdasarkan bahan terkini
- Menyumbangkan maklum balas dan cadangan untuk penambahbaikan akan datang

## Sejarah Versi

### [Unreleased] - 2026-12-10

#### Pemodenan dan pengesahan sampel
- Merekodkan azd **1.40.2**, kebergantungan aplikasi setempat semasa, serta perbezaan antara keluaran teras semasa dengan versi minimum himpunan Foundry.
- Memodenkan empat aplikasi setempat dan mengesahkan tingkah laku berasaskan Azure yang didokumenkan: CRUD Flask, get laluan/permintaan produk dan telemetri berkorelasi, pengekalan SQL dengan identiti terurus yang betul, serta sembang tanpa kata laluan dengan sejarah perbualan.
- Membetulkan model runcit/versi/lalai SKU dan menambah pemeriksa inferens berasaskan Entra sintetik dengan perlindungan untuk respons lengkap, jawapan tepat, bentuk embedding, ubah hala dan ralat peribadi. Sebelas ujian regresi runcit dijalankan tanpa kelayakan Azure dalam CI dokumentasi.
- Membina imej ciri bekas pembangunan Bookworm yang lengkap dan membetulkan masalah ciri Docker, pemasangan pakej Node pilihan serta pembungkusan Azure CLI.
- Mengepin sepuluh repositori luaran dan mendokumentasikan kesemua 20 hasil komponen: empat imej, dua kompilasi C# API dan lima binaan modul Java/pemeriksaan ujian selesai; sembilan unit masih tersekat.

#### Dokumentasi dan laluan pembelajaran
- Memautkan [rekod pengesahan sampel](examples/VALIDATION.md) daripada kursus dan halaman permulaan bab, sambil memisahkan semakan bab terdahulu daripada pemeriksaan sampel yang baru dilaksanakan.
- Mengemas kini [panduan belajar](resources/study-guide.md) dan panduan ringkas untuk pemula supaya menggunakan sampel Flask yang diselenggara dan bukannya templat todo yang telah diarkibkan.
- Membezakan aplikasi setempat yang boleh dijalankan, ruang letak runcit, binaan sumber luaran, inferens model dan kerja kesediaan pengeluaran.
- Mendokumentasikan lima pelan penggunaan luaran yang berasingan, input sintetik sahaja, pengesahan tanpa kata laluan dan tanggungjawab pembersihan yang jelas.

#### Batasan dan privasi
- Penyediaan runcit berbilang rantau sepenuhnya masih tersekat disebabkan kapasiti perkhidmatan dan sekatan penyediaan di pihak perkhidmatan. Inferens embedding inventori yang berjaya/tidak mengesahkan keseluruhan aplikasi runcit.
- Penciptaan selepas bekas pembangunan lalai menemui kegagalan TLS PyPI awam; laluan cermin yang mengesahkan sijil secara jelas berjaya. Masa jalan Docker-in-Docker dengan keistimewaan dan permulaan Codespaces interaktif tidak diuji.
- Pemeriksaan binaan luaran menggunakan sumber awam yang bersih, dengan kaedah pengangkutan pakej awam alternatif dilabelkan secara jelas; tiada penggunaan awan luaran, data peribadi, kunci API tersimpan atau kata laluan digunakan.
- Rekod awam tidak menyertakan pengecam sumber/akaun peribadi, nilai titik akhir, dump persekitaran, token, output model dan vektor. Rujukan arkib dan entri changelog lama kekal sebagai rekod sejarah, bukan saranan penggunaan semasa.
- Pembersihan runcit yang diluluskan secara berasingan telah selesai, dengan ketiadaan kumpulan sumber disahkan secara jelas. Kumpulan Foundry sembang khusus masih wujud dan dikekalkan; kumpulan sementara asal dan kumpulan sandaran yang tidak digunakan tiada. Tiada penghantaran semula permintaan pemadaman dan tiada pemadaman sumber yang tidak berkaitan atau pembersihan pemadaman sementara dilakukan.

### [v3.25.0] - 2026-11-09

#### Sambungan Microsoft Foundry 1.0 kini tersedia secara umum

Himpunan `microsoft.foundry` 1.0 kini **dilancarkan dan tersedia secara umum**, seperti yang diumumkan pada [5 November 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Kursus ini kini mengajar aliran kerja GA yang telah dikeluarkan, bukannya keluaran yang akan datang. Mulakan dengan AZD **1.37.0 atau lebih baharu** dan `azd ext install microsoft.foundry`.

#### Tersedia dalam kemas kini kursus ini
- Panduan bahasa Inggeris menggunakan himpunan GA sebagai laluan pemasangan lalai dan menerangkan tujuh sambungan teras yang mempunyai versi masing-masing secara berasingan.
- Panduan [ejen dihoskan](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) merangkumi sampel upstream Python Agent Framework Responses API, uv semasa, Python 3.13+, pemilihan projek baharu/sedia ada, penggunaan semula model dan semakan/Aliran kerja setempat ke awan merangkumi ujian Agent Inspector, kos panggilan model berasaskan Azure, binaan kod jauh, seruan yang digunakan, penjejakan awan, pratonton penggunaan, log dan diagnostik. `azure.yaml`.
- Panduan penilaian berasingan merangkumi penjanaan dan semakan set data
- rubrik, konfigurasi penilaian bernama, pendaftaran aset dan pemeriksaan hasil. Arahan pengoptimuman/penilaian terdahulu kekal sebagai sejarah migrasi, bukan garis dasar keluaran semasa./CI Foundry
- Panduan CD merangkumi pemasangan sambungan runner, penggunaan yang disahkan, aset penilaian/akses dan get kualiti yang jelas./Panduan pembersihan membezakan projek Foundry yang baru dicipta dengan yang digunakan semula. Bengkel ini memaut ke latihan GA yang berasingan tanpa menggantikan ujian khusus sampelnya.
- Navigasi kursus, objektif pembelajaran, prasyarat persediaan, helaian panduan, FAQ dan panduan belajar mencerminkan aliran kerja GA. Terjemahan yang dijana tidak disunting secara manual.
- Skop semakan

#### Berdasarkan pengumuman GA, panduan Microsoft Learn yang dipautkan dan konfigurasi sampel upstream. Tiada penyediaan Azure langsung, penggunaan, seruan model atau penilaian dilakukan.
- GA himpunan tidak bermakna setiap ciri pilihan, sambungan bebas atau SDK turut GA, dan tidak mengesahkan contoh untuk kegunaan pengeluaran.
- Dibetulkan

### [v3.24.0]- 2026-11-04

#### Membaiki navigasi kursus bahasa Inggeris, laluan halaman yang dipindahkan, sauh yang hilang dan rujukan luaran yang lapuk, termasuk pautan Bab 2 ke panduan AI pengeluaran.
- Menyemak panduan semasa berdasarkan AZD 1.37.2, agents 1.0.0-beta.23 dan evaluations 1.0.0-beta.2 yang diterbitkan. Mendokumentasikan migrasi konfigurasi aliran kerja dan pengoptimuman yang berasingan.
- Membetulkan bendera CLI yang tidak disokong, sempadan pengesahan, panduan rahsia persekitaran teks biasa, kemas kini infrastruktur, konfigurasi model dan contoh pemulihan yang memusnahkan data. `azd ai eval` Mengemas kini bengkel berdasarkan sampel AI Agents semasa, termasuk hook sebenar, input konfigurasi, ujian penilaian, titik permulaan red-teaming dan kebolehcerapan.
- Membetulkan dakwaan tentang pelaksanaan contoh dan membaiki masalah konfigurasi infrastruktur aplikasi yang berkaitan./Memulihkan matriks bahasa CodeQL, memilih Node.js 24 yang disokong untuk bekas pembangunan dan memastikan pengesah persediaan melaporkan arahan versi yang gagal.
- Menambah
- Pemeriksa sauh pautan luar bahasa Inggeris sahaja, ujian regresi dan aliran kerja dokumentasi yang turut membina bengkel dalam mod ketat. Terjemahan yang dijana dan imej terjemahan dikecualikan./Skop pengesahan/Pemeriksaan sumber, sintaks, konfigurasi, tingkah laku setempat dan pautan rangkaian tidak membuktikan kebolehlaksanaan penggunaan Azure secara langsung, kuota, RBAC, ketersediaan model rantau, pengebilan, pematuhan keselamatan atau kesediaan pengeluaran.
- Entri lama di bawah ialah rekod sejarah, bukan arahan perintah atau keluaran semasa.

#### Penyegaran AZD 1.27.1: Kemas Kini Kesemasaaan Versi
- Versi ini mengesahkan semula kursus berdasarkan/Julai 2026, keluaran stabil terkini

#### dan sambungan ejen AI pratonton semasa
- , mengemas kini setiap sepanduk "disahkan berdasarkan" selepas keluaran 1.26.0, 1.27.0 dan 1.27.1
- Perubahan

### [v3.23.0] - 2026-07-13

#### Garis dasar pengesahan dikemas kini
**daripada `azd` `1.27.1` (Jun 2026) kepada `azure.ai.agents` `1.0.0-beta.5`Julai 2026.**

#### merentas README akar, semua README bab, pelajaran bekas pembangunan Bab 1
- **✅ termasuk contoh versi yang dipinkan** , pelajaran templat tersuai Bab 4, pelajaran berbilang ejen Bab 5 dan dokumen bengkel `azd 1.25.6` (Garis dasar Bab 2 disegarkan) daripada `azd 1.27.1` (Mac 2026) kepada (merentas), dan
- **🤖 ; tarikh nota pengesahan dikemas kini kepada 2026-07-13** Versi sambungan ejen AI dinaik taraf `azd 1.23.12` (daripada) kepada `azd 1.27.1` semasa `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`dalam README Bab 2 dan `microsoft-foundry-integration.md`Contoh pengesahan bengkel
- **🧩 output** dikemas kini kepada `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` Nota tentang keluaran azd yang berkaitan `1.0.0-beta.5` Sokongan Go untuk Azure Functions pada Flex Consumption, `agents.md`
- **🧪 penapis langganan mengikut penyewa, himpunan sambungan kendiri** (`azd version` , dan) memodelkan projek Azure AI Foundry `1.27.1`

#### ejen secara langsung dalam (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Bicep tanpa `azd config sub-filter` init tanpa Terraform (`azd x pack --bundle`), sokongan penggunaan bekas untuk App Service `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** , terus/untuk `azure.yaml` (perintah, dan/bendera untuk), model yang ditamatkan tidak disertakan dalam katalog (`host: appservice` + `language: docker`)gesaan kuota secara lalai, serta beberapa pembetulan pepijat `-s/--source` Fail Dikemas Kini `azd extension` Mengisi Jurang untuk Pemula `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` 2: Pengarangan Templat, Bekas Pembangunan, Pulumi, Azure DevOps, Prinsipal Perkhidmatan dan Banyak Lagi `azd extension install`Versi ini menutup jurang peringkat pertengahan yang masih berbaki dan dikenal pasti melalui analisis azd-coverage: cara mengarang dan menerbitkan templat sendiri, persekitaran bekas pembangunan/Codespaces yang boleh dihasilkan semula, penyedia infrastruktur Pulumi, panduan CI/CD Azure DevOps, pengesahan prinsipal perkhidmatan, panduan pemilihan hos, penerangan AKS/Spring Apps, pengendalian ralat hook dan amalan persekitaran kongsi pasukan/Ditambah

#### Pelajaran Bab 4 baharu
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

#### — mengarang templat azd sendiri: struktur yang diperlukan #, medan
**, memparameterkan infrastruktur dengan token sumber/dan teg/, menguji secara setempat dengan (, menerbitkan ke GitHub dan menghantar kepada galeri Awesome AZD/Pelajaran Bab 1 baharu), `azd restore`/`azd package` — persekitaran azd yang boleh dihasilkan semula dengan Dev Containers dan GitHub Codespaces:/minimum menggunakan ciri rasmi.**

#### , ciri khusus bahasa,
- **🧱 untuk hos kontena dan** `docs/chapter-04-infrastructure/custom-templates.md` untuk log masuk jauh (`azure.yaml`, `infra/`, `src/`)Pulumi dengan azd `metadata.template` bahagian dalam `uniqueString()` , susun atur folder Pulumi, tindanan dipetakan kepada persekitaran azd, output yang diperlukan `azd-env-name` pengetegan dan aliran kerja `azd init --template <local-path>`yang serupa
- **📦 Panduan pemilihan hos** `docs/chapter-01-foundation/dev-containers.md` dalam `.devcontainer/devcontainer.json` — perbandingan mesra pemula antara `ghcr.io/azure/azure-dev/azd` , dan `docker-in-docker` , dengan panduan tentang masa untuk memilih AKS atau Azure Spring Apps `azd auth login --use-device-code` ️ Panduan CI/CD Azure DevOps
- **🧩 dalam** , sambungan perkhidmatan dengan persekutuan identiti beban kerja `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`(OIDC)/, `azd up` / `azd down` yang dijana
- **🎯 , dan persediaan kumpulan pemboleh ubah** Prinsipal Perkhidmatan `docs/chapter-04-infrastructure/provisioning.md` Corak 4 `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`ditambah kepada `springapp`,
- **🛠tanpa interaksi/dengan rahsia klien berbanding kelayakan OIDC bersekutu, bila perlu digunakan dan penyimpanan kelayakan yang selamat** Pengendalian ralat hook `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`subbahagian dalam (— kod keluar dan), menguji hook secara berasingan dengan `azure-dev.yml`, shell khusus OS dan
- **🔑 Pasukan (persekitaran kongsi)** bahagian dalam `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`— perkara yang disimpan dalam `azd auth login` , perkara yang perlu diabaikan oleh git, persekitaran setiap pembangun,/, dan menyediakan nilai persekitaran dalam CI/CD
- **🪝 — menggunakan penapis pembekal infrastruktur** — untuk hos kontena `docs/chapter-04-infrastructure/deployment-guide.md` — untuk log masuk jauh `set -e`, `continueOnError`— susunan folder `azd hooks run`— set tindanan `--debug`
- **👥 — pemilihan hos / — persediaan persekutuan identiti beban kerja** — persediaan kumpulan pemboleh ubah `docs/chapter-03-configuration/configuration.md` — storan kelayakan yang selamat `.azure/`— menjalankan hook secara berasingan `azd env list`/`select`— persekitaran setiap pembangun/— amalan CI/CD
- **🧰 `azd restore` dan diperluas `azd package`** penerangan dalam `resources/cheat-sheet.md` — memulihkan kebergantungan dan membina artifak yang boleh digunakan tanpa menggunakannya

#### Diubah
- **🧭 jadual pelajaran Bab 4** dikemas kini untuk menyertakan pelajaran baharu "Mengarang Templat Anda Sendiri" (Pelajaran 3)
- **🧭 jadual pelajaran Bab 1** dikemas kini untuk menyertakan pelajaran baharu "Dev Containers & Codespaces" (Pelajaran 5); pengaki navigasi kini dipautkan antara `bring-your-own-app.md` dan `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Pelajaran Praktikal Mengisi Jurang untuk Pemula: Multi-Ejen, "Bawa Aplikasi Anda Sendiri," Terraform dan CI/Panduan CD
**Versi ini menutup jurang terbesar untuk panduan pemula yang lengkap dengan menambah dua pelajaran praktikal baharu (panduan multi-ejen yang boleh digunakan dan menambahkan azd pada aplikasi sedia ada), pengenalan hooks yang mesra pemula, bahagian Terraform dengan azd, panduan langkah demi langkah untuk saluran paip GitHub Actions, penerangan tentang sambungan pratonton baharu dan senarai semak pengesahan penggunaan yang jelas.**

#### Ditambahkan
- **🤝 Pelajaran Bab 5 baharu** `docs/chapter-05-multi-agent/multi-agent-basics.md` — panduan praktikal sepenuhnya untuk dua ejen yang boleh digunakan (penyelaras + pakar) menggunakan templat sebenar (`contoso-creative-writer`), merangkumi bila perlu menggunakan multi-ejen, `azd up` aliran kerja, memahami sumber yang digunakan, penjejakan merentas ejen, penyesuaian dan pembersihan
- **📦 Pelajaran Bab 1 baharu** `docs/chapter-01-foundation/bring-your-own-app.md` — cara menambahkan azd pada projek sedia ada dengan `azd init` ("gunakan kod dalam direktori semasa"), memahami `azure.yaml` dan `infra/`, `azd infra generate`, pengesanan hos dan penggunaan dengan `azd up`
- **🌐 Terraform dengan azd** bahagian ditambahkan pada `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` konfigurasi, `.tf` susun atur folder, `AZURE_*` output yang diperlukan dan `azd-env-name` pengetagan, serta `azd up` / `azd down` aliran kerja (menutup jurang apabila sokongan Terraform disebut tetapi hanya Bicep ditunjukkan)
- **⚙️ Panduan langkah demi langkah GitHub Actions** dalam `docs/chapter-08-production/production-ai-practices.md` — daripada repositori GitHub hingga penggunaan automatik: `azd pipeline config`, kelayakan bersekutu OIDC (tiada rahsia tersimpan), yang dijana `azure-dev.yml`, serta panduan tentang rahsia berbanding pemboleh ubah
- **🪝 Pengenalan untuk pemula "Baru dengan hooks?"** dalam `docs/chapter-04-infrastructure/deployment-guide.md` — maksud hook, jadual peringkat hook, hook pertama yang ringkas dan cara menjalankan hooks secara manual dengan `azd hooks run`
- **✅ "Senarai semak "Sahkan Penggunaan Anda"** ditambahkan pada Langkah 5 `docs/chapter-01-foundation/first-project.md` — ujian ringkas, pemeriksaan titik akhir kesihatan dan kriteria kejayaan yang jelas
- **🧩 Penerangan tentang sambungan pratonton baharu** `azure.ai.skills` dan `azure.ai.connections` (apa itu sambungan tersebut dan bila perlu menggunakannya) dalam `docs/chapter-08-production/production-ai-practices.md`

#### Diubah
- **🧭 jadual pelajaran Bab 5** dibetulkan: `multi-agent-basics.md` kini ialah Pelajaran 1 (satu-satunya pelajaran yang sepenuhnya bersifat praktikal), dengan pelabelan yang jelas bahawa Pelajaran 2 terdapat dalam Bab 6 dan senario Retail ialah pelan tindakan seni bina, bukannya templat satu arahan
- **🧭 jadual pelajaran Bab 1** kini menyertakan pelajaran baharu "Bawa Aplikasi Anda Sendiri" (Pelajaran 4)
- **🔗 Pengaki navigasi** dikemas kini: `first-project.md` kini memaut ke hadapan ke `bring-your-own-app.md`

#### Dibetulkan
- **🧱 Jurang Terraform yang "disebut tetapi tiada" telah ditutup** — kursus sebelum ini merujuk kepada sokongan Terraform tanpa menunjukkannya
- **🔀 Pautan silang Bab 5 yang mengelirukan dibetulkan** kerana memberi gambaran bahawa pelaksanaan multi-ejen yang lengkap tersedia sedangkan yang ada hanyalah pelan tindakan seni bina

#### Fail Dikemas Kini
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(baharu)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(baharu)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### Penyegaran AZD 1.25.6, Arahan Kitar Hayat Ejen Lengkap & Penjenamaan Semula Aspire
**Versi ini mengesahkan semula kursus berdasarkan `azd` `1.25.6` (Jun 2026) serta sambungan `azure.ai.agents` `0.1.40-preview` , dan memperluas panduan AI daripada "bina rangka ejen" kepada kitar hayat ejen yang lengkap (uji → nilai → optimumkan → periksa → padam), mengetengahkan sambungan `azure.ai.skills` dan `azure.ai.connections` pratonton baharu serta mencatat penjenamaan semula produk daripada ".NET Aspire" kepada "Aspire".**

#### Ditambahkan
- **🔁 Liputan kitar hayat ejen yang lengkap** untuk pemula dan jurutera AI merentas dokumentasi:
  - `docs/chapter-01-foundation/azd-basics.md` — Jadual kitar hayat (bina rangka → uji → ukur → tingkatkan → periksa → bersihkan) ditambahkan pada bahagian Sambungan dan Arahan AI
  - `docs/chapter-08-production/production-ai-practices.md` — Bahagian "Mengurus Kitar Hayat Ejen" baharu yang merangkumi `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, dan `delete --force`
  - `resources/cheat-sheet.md` — Arahan Ejen AI diperluas dengan `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, dan `delete --force`
- **🧩 Sambungan pratonton baharu** didokumenkan: `azure.ai.skills` (kemahiran ejen yang boleh digunakan semula) dan `azure.ai.connections` (sambungan Foundry) ditambahkan pada jadual sambungan dan helaian panduan ringkas
- **⏱️ Panduan masa respons** — `azd ai agent invoke` contoh kini menyatakan bahawa arahan itu memaparkan jumlah kependaman dan masa hingga bait pertama
- **📌 Sepanduk versi** dalam README akar yang mengarahkan pelajar kepada `azd version` dan `azd upgrade`

#### Diubah
- **✅ Asas pengesahan dikemas kini** daripada `azd 1.23.12` (Mac 2026) kepada `azd 1.25.6` (Jun 2026) merentas semua README bab dan dokumentasi bengkel
- **🤖 Nota sambungan Bab 2** dikemas kini daripada `azure.ai.agents` `0.1.18-preview` kepada `0.1.40-preview`
- **🧪 Output contoh pengesahan bengkel** (`azd version` output) dikemas kini untuk `1.25.6`
- **🧭 README "Apa yang Baharu dalam azd Hari Ini"** disegarkan untuk mengetengahkan kitar hayat ejen hujung ke hujung, sambungan AI baharu dan pembaikan kemudahan terkini (`azd init` keidempotenan, `azd auth login` pembersihan token lapuk, `azd tool` gesaan larian pertama)
- **📖 agents.md Bab 2 (Pilihan 4)** kini mengarahkan pelajar kepada arahan kitar hayat selepas penggunaan dan bukan berhenti pada `azd up`

#### Dibetulkan
- **🏷️ Penamaan produk** — nota penjenamaan semula Aspire ditambahkan (".NET Aspire" kini hanya disebut "Aspire"); sokongan Aspire oleh azd tidak berubah
- **🔎 Pengesahan keluaran langsung** disahkan berdasarkan suapan keluaran Azure Developer CLI: CLI stabil `1.25.6` (2026-06-12) dan `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Fail Dikemas Kini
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

#### Penjelasan Orientasi Pemula, Pengesahan Persediaan & Pembersihan Akhir Arahan AZD
**Versi ini menyusuli semakan pengesahan AZD 1.23 dengan semakan dokumentasi yang berfokus pada pemula: memperjelas panduan pengesahan yang mengutamakan AZD, menambahkan skrip pengesahan persediaan setempat, mengesahkan arahan utama terhadap AZD CLI langsung dan mengalih keluar rujukan arahan sumber bahasa Inggeris yang lapuk di luar log perubahan.**

#### Ditambahkan
- **🧪 Skrip pengesahan persediaan untuk pemula** dengan `validate-setup.ps1` dan `validate-setup.sh` supaya pelajar dapat mengesahkan alat yang diperlukan sebelum memulakan Bab 1
- **✅ Langkah pengesahan persediaan awal** dalam README akar dan README Bab 1 supaya prasyarat yang tiada dikenal pasti sebelum `azd up`

#### Diubah
- **🔐 Panduan pengesahan untuk pemula** kini secara konsisten mengutamakan `azd auth login` sebagai laluan utama untuk aliran kerja AZD, dengan `az login` dinyatakan sebagai pilihan melainkan arahan Azure CLI digunakan secara langsung
- **📚 Aliran orientasi Bab 1** kini mengarahkan pelajar untuk mengesahkan persediaan setempat mereka sebelum pemasangan, pengesahan dan langkah penggunaan pertama
- **🛠️ Mesej pengesah** kini membezakan dengan jelas keperluan wajib daripada amaran Azure CLI pilihan untuk laluan pemula yang menggunakan AZD sahaja
- **📖 Dokumentasi konfigurasi, penyelesaian masalah dan contoh** kini membezakan antara pengesahan AZD yang wajib dengan log masuk Azure CLI yang pilihan apabila kedua-duanya sebelum ini disampaikan tanpa konteks

#### Dibetulkan
- **📋 Rujukan arahan dalam sumber bahasa Inggeris yang masih berbaki** dikemas kini kepada bentuk AZD semasa, termasuk `azd config show` dalam helaian panduan ringkas dan `azd monitor --overview` apabila panduan gambaran keseluruhan Portal Azure dimaksudkan
- **🧭 Dakwaan untuk pemula dalam Bab 1** dilembutkan supaya tidak menjanjikan secara berlebihan bahawa semua templat dan sumber Azure akan sentiasa bebas ralat atau menyokong tindakan undur
- **🔎 Pengesahan CLI langsung** mengesahkan sokongan semasa untuk `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, dan `azd down --force --purge`

#### Fail Dikemas Kini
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

#### Pengesahan AZD 1.23.12, Pengembangan Persekitaran Bengkel & Penyegaran Model AI
**Versi ini menjalankan semakan pengesahan dokumentasi berdasarkan `azd` `1.23.12`, mengemas kini contoh arahan AZD yang lapuk, menyegarkan panduan model AI agar menggunakan tetapan lalai semasa dan memperluas arahan bengkel melangkaui GitHub Codespaces untuk turut menyokong dev containers dan klon setempat.**

#### Ditambahkan
- **✅ Nota pengesahan merentas bab teras dan dokumentasi bengkel** untuk menjelaskan asas AZD yang telah diuji kepada pelajar yang menggunakan binaan CLI lebih baharu atau lebih lama
- **⏱️ Panduan tamat masa penggunaan** untuk penggunaan aplikasi AI yang mengambil masa lama dengan `azd deploy --timeout 1800`
- **🔎 Langkah pemeriksaan sambungan** dengan `azd extension show azure.ai.agents` dalam dokumentasi aliran kerja AI
- **🌐 Panduan persekitaran bengkel yang lebih luas** meliputi GitHub Codespaces, dev containers dan klon setempat dengan MkDocs

#### Diubah
- **📚 README pengenalan bab** kini secara konsisten menyatakan pengesahan berdasarkan `azd 1.23.12` merentas bahagian asas, konfigurasi, infrastruktur, multi-ejen, pra-penggunaan, penyelesaian masalah dan pengeluaran
- **🛠️ Rujukan arahan AZD** dikemas kini kepada bentuk semasa merentas dokumentasi:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` atau `azd env get-value(s)` bergantung pada konteks
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` apabila gambaran keseluruhan Application Insights dimaksudkan
- **🧪 Contoh peruntukan pratonton** dipermudah kepada penggunaan semasa yang disokong seperti `azd provision --preview` dan `azd provision --preview -e production`
- **🧭 Aliran bengkel** dikemas kini supaya pelajar dapat menyelesaikan makmal dalam Codespaces, dev container atau klon setempat, bukannya menganggap pelaksanaan hanya dilakukan dalam Codespaces
- **🔐 Panduan pengesahan** kini mengutamakan `azd auth login` untuk aliran kerja AZD, dengan `az login` diletakkan sebagai pilihan apabila arahan Azure CLI digunakan secara langsung

#### Dibetulkan
- **🪟 Arahan pemasangan Windows** diseragamkan dengan huruf besar dan kecil pakej semasa dalam panduan pemasangan `winget` huruf besar dan kecil pakej
- **🐧 Panduan pemasangan Linux** dibetulkan supaya tidak memberikan arahan pengurus pakej khusus distro yang tidak disokong, sebaliknya merujuk kepada aset keluaran apabila sesuai `azd` arahan pengurus pakej
- **📦 contoh model AI** dikemas kini daripada tetapan lalai lama seperti `gpt-35-turbo` dan `text-embedding-ada-002` kepada contoh semasa seperti `gpt-4.1-mini`, `gpt-4.1`, dan `text-embedding-3-large`
- **📋 Petikan penggunaan dan diagnostik** dibetulkan supaya menggunakan perintah persekitaran dan status semasa dalam log, skrip dan langkah penyelesaian masalah
- **⚙Panduan GitHub Actions** dikemas kini daripada `Azure/setup-azd@v1.0.0` kepada `Azure/setup-azd@v2`
- **🤖 MCP/Panduan persetujuan Copilot** dikemas kini daripada `azd mcp consent` kepada `azd copilot consent list`

#### Penambahbaikan
- **🧠 Panduan bab AI** kini menerangkan dengan lebih baik `azd ai` tingkah laku yang sensitif kepada pratonton, log masuk khusus penyewa, penggunaan sambungan semasa dan cadangan penggunaan model yang dikemas kini
- **🧪 Arahan bengkel** kini menggunakan contoh versi yang lebih realistik dan bahasa persediaan persekitaran yang lebih jelas untuk makmal amali
- **📈 Dokumentasi pengeluaran dan penyelesaian masalah** kini lebih sejajar dengan contoh pemantauan, model sandaran dan peringkat kos semasa

#### Fail Dikemas Kini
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

#### Perintah AZD AI CLI, Pengesahan Kandungan & Pengembangan Templat
**Versi ini menambahkan `azd ai`, `azd extension`, dan `azd mcp` liputan perintah merentas semua bab berkaitan AI, membetulkan pautan rosak dan kod lapuk dalam agents.md, mengemas kini helaian rujukan ringkas, serta membaik pulih bahagian Templat Contoh dengan perihalan yang disahkan dan templat Azure AI AZD baharu.**

#### Ditambahkan
- **🤖 Liputan AZD AI CLI** merentas 7 fail (sebelum ini hanya terdapat dalam Bab 8):
  - `docs/chapter-01-foundation/azd-basics.md` — Bahagian baharu "Sambungan dan Perintah AI" yang memperkenalkan `azd extension`, `azd ai agent init`, dan `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — Pilihan 4: `azd ai agent init` dengan jadual perbandingan (pendekatan templat berbanding manifes)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — Subseksyen "Sambungan AZD untuk Foundry" dan "Penggunaan Berteraskan Ejen"
  - `docs/chapter-05-multi-agent/README.md` — Mula Pantas kini menunjukkan laluan penggunaan berasaskan templat dan manifes
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Bahagian Penggunaan kini merangkumi pilihan `azd ai agent init` — Subseksyen "Perintah Sambungan AI AZD untuk Diagnostik"
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — Subseksyen "Perintah Sambungan AI AZD untuk Diagnostik"
  - `resources/cheat-sheet.md` — Bahagian baharu "Perintah AI & Sambungan" dengan `azd extension`, `azd ai agent init`, `azd mcp`, dan `azd infra generate`
- **📦 Templat contoh AZD AI baharu** dalam `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — Sembang RAG .NET dengan Blazor WebAssembly, Semantic Kernel dan sokongan sembang suara
  - **azure-search-openai-demo-java** — Sembang RAG Java menggunakan Langchain4J dengan ACA/pilihan penggunaan AKS
  - **contoso-creative-writer** — Aplikasi penulisan kreatif berbilang ejen menggunakan Azure AI Agent Service, Bing Grounding dan Prompty
  - **serverless-chat-langchainjs** — RAG tanpa pelayan menggunakan Azure Functions + LangChain.js + Cosmos DB dengan sokongan pembangunan setempat Ollama
  - **chat-with-your-data-solution-accelerator** — Pemecut RAG perusahaan dengan portal pentadbir, penyepaduan Teams dan PostgreSQL/pilihan Cosmos DB
  - **azure-ai-travel-agents** — Aplikasi rujukan penyelarasan MCP berbilang ejen dengan pelayan dalam .NET, Python, Java dan TypeScript
  - **azd-ai-starter** — Templat permulaan Bicep infrastruktur Azure AI minimum
  - **🔗 Pautan Galeri Awesome AZD AI** — Rujukan kepada [galeri awesome-azd AI](https://azure.github.io/awesome-azd/?tags=ai) (lebih 80 templat)

#### Dibetulkan
- **🔗 Navigasi agents.md**: Pautan Sebelum dan/Seterusnya kini sepadan dengan susunan pelajaran README Bab 2 (Penyepaduan Microsoft Foundry → Ejen → Penggunaan Model AI)
- **🔗 pautan agents.md yang rosak**: `production-ai-practices.md` dibetulkan kepada `../chapter-08-production/production-ai-practices.md` (3 kejadian)
- **📦 kod agents.md yang lapuk**: Digantikan `opencensus` dengan `azure-monitor-opentelemetry` + SDK OpenTelemetry
- **🐛 API agents.md yang tidak sah**: Dialihkan `max_tokens` daripada `create_agent()` kepada `create_run()` sebagai `max_completion_tokens`
- **🔢 pengiraan token agents.md**: Menggantikan anggaran kasar `len//4` dengan anggaran `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: Membetulkan perkhidmatan daripada "Cognitive Search + App Service" kepada "Azure AI Search + Azure Container Apps" (hos lalai ditukar pada Okt 2024)
- **contoso-chat**: Perihalan dikemas kini untuk merujuk Azure AI Foundry + Prompty, agar sepadan dengan tajuk dan tindanan teknologi repositori sebenar

#### Dibuang
- **ai-document-processing**: Rujukan templat yang tidak berfungsi dibuang (repositori tidak boleh diakses secara umum sebagai templat AZD)

#### Ditambah baik
- **📝 latihan agents.md**: Latihan 1 kini menunjukkan output yang dijangka dan `azd monitor` langkah; Latihan 2 merangkumi kod pendaftaran `FunctionTool` penuh; Latihan 3 menggantikan panduan yang kabur dengan perintah `prepdocs.py` konkrit
- **📚 sumber agents.md**: Pautan dokumentasi dikemas kini kepada dokumentasi dan panduan mula pantas Azure AI Agent Service semasa
- **📋 Jadual Langkah Seterusnya agents.md**: Pautan Makmal Bengkel AI ditambahkan untuk liputan bab yang lengkap

#### Fail Dikemas Kini
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Penambahbaikan Navigasi Kursus
**Versi ini menambah baik navigasi bab README.md dengan format jadual yang dipertingkatkan.**

#### Diubah
- **Jadual Peta Kursus**: Dipertingkatkan dengan pautan pelajaran langsung, anggaran tempoh dan penarafan kerumitan
- **Pembersihan Folder**: Folder lama yang berlebihan dibuang (deployment/, getting-started/, pre-deployment/, troubleshooting/)
- **Pengesahan Pautan**: Semua 21+ pautan dalaman dalam jadual Peta Kursus telah disahkan

### [v3.16.0] - 2026-02-05

#### Kemas Kini Nama Produk
**Versi ini mengemas kini rujukan produk kepada penjenamaan Microsoft semasa.**

#### Diubah
- **Microsoft Foundry → Microsoft Foundry**: Semua rujukan dikemas kini merentas fail bukan terjemahan
- **Azure AI Agent Service → Foundry Agents**: Nama perkhidmatan dikemas kini agar mencerminkan penjenamaan semasa

#### Fail Dikemas Kini
- `README.md` - Halaman utama kursus
- `changelog.md` - Sejarah versi
- `course-outline.md` - Struktur kursus
- `docs/chapter-02-ai-development/agents.md` - Panduan ejen AI
- `examples/README.md` - Dokumentasi contoh
- `workshop/README.md` - Halaman utama bengkel
- `workshop/docs/index.md` - Indeks bengkel
- `workshop/docs/instructions/*.md` - Semua fail arahan bengkel

---

### [v3.15.0] - 2026-02-05

#### Penstrukturan Semula Repositori Utama: Nama Folder Berasaskan Bab
**Versi ini menyusun semula dokumentasi ke dalam folder bab khusus untuk navigasi yang lebih jelas.**

#### Penamaan Semula Folder
Folder lama telah digantikan dengan folder bernombor bab:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Ditambahkan baharu: `docs/chapter-05-multi-agent/`

#### Pemindahan Fail
| Fail | Daripada | Kepada |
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
| Semua fail prapenggunaan | pre-deployment/ | chapter-06-pre-deployment/ |
| Semua fail penyelesaian masalah | troubleshooting/ | chapter-07-troubleshooting/ |

#### Ditambahkan
- **📚 Fail README bab**: README.md dicipta dalam setiap folder bab dengan:
  - Objektif pembelajaran dan tempoh
  - Jadual pelajaran dengan perihalan
  - Perintah mula pantas
  - Navigasi ke bab lain

#### Diubah
- **🔗 Semua pautan dalaman dikemas kini**: 78+ laluan dikemas kini merentas semua fail dokumentasi
- **🗺️ README.md utama**: Peta Kursus dikemas kini dengan struktur bab baharu
- **📝 contoh/README.md**: Rujukan silang ke folder bab dikemas kini

#### Dibuang
- Struktur folder lama (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### Penstrukturan Semula Repositori: Navigasi Bab
**Versi ini menambahkan fail README navigasi bab (digantikan oleh v3.15.0).**

---

### [v3.13.0] - 2026-02-05

#### Panduan Ejen AI Baharu
**Versi ini menambahkan panduan menyeluruh untuk menggunakan ejen AI dengan Azure Developer CLI.**

#### Ditambahkan
- **🤖 docs/microsoft-foundry/agents.md**: Panduan lengkap yang merangkumi:
  - Apakah ejen AI dan perbezaannya daripada chatbot
  - Tiga templat ejen mula pantas (Foundry Agents, Prompty, RAG)
  - Corak seni bina ejen (ejen tunggal, RAG, berbilang ejen)
  - Konfigurasi dan penyesuaian alat
  - Pemantauan dan penjejakan metrik
  - Pertimbangan kos dan pengoptimuman
  - Senario penyelesaian masalah yang lazim
  - Tiga latihan amali dengan kriteria kejayaan

#### Struktur Kandungan
- **Pengenalan**: Konsep ejen untuk pemula
- **Mula Pantas**: Gunakan ejen dengan `azd init --template get-started-with-ai-agents`
- **Corak Seni Bina**: Gambar rajah visual corak ejen
- **Konfigurasi**: Persediaan alat dan pemboleh ubah persekitaran
- **Pemantauan**: Penyepaduan Application Insights
- **Latihan**: Pembelajaran amali berperingkat (20–45 minit setiap satu)

---

### [v3.12.0] - 2026-02-05

#### Kemas Kini Persekitaran DevContainer
**Versi ini mengemas kini konfigurasi bekas pembangunan dengan alat moden dan tetapan lalai yang lebih baik untuk pengalaman pembelajaran AZD.**

#### Diubah
- **🐳 Imej Asas**: Dikemas kini daripada `python:3.12-bullseye` kepada `python:3.12-bookworm` (Debian stabil terkini)
- **📛 Nama Bekas**: Dinamakan semula daripada "Python 3" kepada "AZD untuk Pemula" agar lebih jelas

#### Ditambahkan
- **🔧 Ciri Dev Container Baharu**:
  - `azure-cli` dengan sokongan Bicep didayakan
  - `node:20` (versi LTS untuk templat AZD)
  - `github-cli` untuk pengurusan templat
  - `docker-in-docker` untuk penggunaan aplikasi kontena

- **🔌 Pemajuan Port**: Port yang diprakonfigurasi untuk pembangunan lazim:
  - 8000 (Pratonton MkDocs)
  - 3000 (Aplikasi web)
  - 5000 (Python Flask)
  - 8080 (API)

- **🧩 Sambungan VS Code Baharu**:
  - `ms-python.vscode-pylance` - IntelliSense Python yang dipertingkatkan
  - `ms-azuretools.vscode-azurefunctions` - Sokongan Azure Functions
  - `ms-azuretools.vscode-docker` - Sokongan Docker
  - `ms-azuretools.vscode-bicep` - Sokongan bahasa Bicep
  - `ms-azure-devtools.azure-resource-groups` - Pengurusan sumber Azure
  - `yzhang.markdown-all-in-one` - Penyuntingan Markdown
  - `DavidAnson.vscode-markdownlint` - Pemeriksaan lint Markdown
  - `bierner.markdown-mermaid` - Sokongan rajah Mermaid
  - `redhat.vscode-yaml` - Sokongan YAML (untuk azure.yaml)
  - `eamodio.gitlens` - Visualisasi Git
  - `mhutchie.git-graph` - Sejarah Git

- **⚙Tetapan VS Code**: Menambahkan tetapan lalai untuk pentafsir Python, pemformatan semasa menyimpan dan pemangkasan ruang kosong

- **📦 requirements-dev.txt yang dikemas kini**:
  - Menambahkan pemalam peminimuman MkDocs
  - Menambahkan pre-commit untuk kualiti kod
  - Menambahkan pakej Azure SDK (azure-identity, azure-mgmt-resource)

#### Dibaiki
- **Perintah Selepas Penciptaan**: Kini mengesahkan pemasangan AZD dan Azure CLI apabila bekas dimulakan

---

### [v3.11.0] - 2026-02-05

#### Penambahbaikan Menyeluruh README agar Mesra Pemula
**Versi ini meningkatkan README.md dengan ketara agar lebih mudah diakses oleh pemula dan menambahkan sumber penting untuk pembangun AI.**

#### Ditambahkan
- **🆚 Perbandingan Azure CLI dengan AZD**: Penjelasan yang jelas tentang masa untuk menggunakan setiap alat, berserta contoh praktikal
- **🌟 Pautan Awesome AZD**: Pautan terus ke galeri templat komuniti dan sumber sumbangan:
  - [Galeri Awesome AZD](https://azure.github.io/awesome-azd/) - Lebih 200 templat sedia untuk digunakan
  - [Serahkan Templat](https://github.com/Azure/awesome-azd/issues) - Sumbangan komuniti
- **🎯 Panduan Mula Pantas**: Bahagian permulaan 3 langkah yang dipermudah (Pasang → Log masuk → Sebarkan)
- **📊 Jadual Navigasi Berdasarkan Pengalaman**: Panduan yang jelas tentang tempat untuk bermula berdasarkan pengalaman pembangun

#### Diubah
- **Struktur README**: Disusun semula untuk pendedahan berperingkat - maklumat penting didahulukan
- **Bahagian Pengenalan**: Ditulis semula untuk menerangkan “Keajaiban `azd up`” kepada pemula sepenuhnya
- **Kandungan Pendua Dibuang**: Bahagian penyelesaian masalah pendua dihapuskan
- **Perintah Penyelesaian Masalah**: Dibaiki `azd logs` rujukan untuk menggunakan `azd monitor --logs`

#### Dibaiki
- **🔐 Perintah Pengesahan**: Menambahkan `azd auth login` dan `azd auth logout` ke cheat-sheet.md
- **Rujukan Perintah Tidak Sah**: Baki `azd logs` dibuang daripada bahagian penyelesaian masalah README

#### Nota
- **Skop**: Perubahan digunakan pada README utama dan sumber/cheat-sheet.md
- **Sasaran Pembaca**: Penambahbaikan khusus untuk pembangun yang baharu menggunakan AZD

---

### [v3.10.0] - 2026-02-05

#### Kemas Kini Ketepatan Perintah Azure Developer CLI
**Versi ini membetulkan perintah AZD yang tidak wujud di seluruh dokumentasi, bagi memastikan semua contoh kod menggunakan sintaks Azure Developer CLI yang sah.**

#### Dibaiki
- **🔧 Perintah AZD yang Tidak Wujud Dibuang**: Audit menyeluruh dan pembetulan perintah tidak sah:
  - `azd logs` (tidak wujud) → digantikan dengan `azd monitor --logs` atau alternatif Azure CLI
  - `azd service` subperintah (tidak wujud) → digantikan dengan `azd show` dan Azure CLI
  - `azd infra import/export/validate` (tidak wujud) → dibuang atau digantikan dengan alternatif yang sah
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` bendera (tidak wujud) → dibuang
  - `azd provision --what-if/--rollback` bendera (tidak wujud) → dikemas kini supaya menggunakan `--preview`
  - `azd config validate` (tidak wujud) → digantikan dengan `azd config list`
  - `azd info`, `azd history`, `azd metrics` (tidak wujud) → dibuang

- **📚 Fail Dikemas Kini dengan Pembetulan Perintah**:
  - `resources/cheat-sheet.md`: Rujukan perintah dirombak secara menyeluruh
  - `docs/deployment/deployment-guide.md`: Strategi undur dan penggunaan diperbaiki
  - `docs/troubleshooting/debugging.md`: Bahagian analisis log dibetulkan
  - `docs/troubleshooting/common-issues.md`: Perintah penyelesaian masalah dikemas kini
  - `docs/troubleshooting/ai-troubleshooting.md`: Bahagian nyahpepijat AZD diperbaiki
  - `docs/getting-started/azd-basics.md`: Perintah pemantauan dibetulkan
  - `docs/getting-started/first-project.md`: Contoh pemantauan dan nyahpepijat dikemas kini
  - `docs/getting-started/installation.md`: Contoh bantuan dan versi diperbaiki
  - `docs/pre-deployment/application-insights.md`: Perintah melihat log dibetulkan
  - `docs/pre-deployment/coordination-patterns.md`: Perintah nyahpepijat ejen diperbaiki

- **📝 Rujukan Versi Dikemas Kini**: 
  - `docs/getting-started/installation.md`: Versi `1.5.0` berkod keras ditukar kepada versi generik `1.x.x` dengan pautan ke keluaran

#### Diubah
- **Strategi Undur**: Dokumentasi dikemas kini supaya menggunakan undur berasaskan Git (AZD tidak mempunyai fungsi undur terbina dalam)
- **Paparan Log**: Rujukan `azd logs` digantikan dengan `azd monitor --logs`, `azd monitor --live`, dan perintah Azure CLI
- **Bahagian Prestasi**: Bendera selari/dan penggunaan tambahan yang tidak wujud dibuang; alternatif yang sah diberikan

#### Butiran Teknikal
- **Perintah AZD yang Sah**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Bendera azd monitor yang Sah**: `--live`, `--logs`, `--overview`
- **Ciri yang Dibuang**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Nota
- **Pengesahan**: Perintah disahkan berdasarkan Azure Developer CLI v1.23.x

---

### [v3.9.0] - 2026-02-05

#### Kemas Kini Penyiapan Bengkel dan Kualiti Dokumentasi
**Versi ini melengkapkan modul bengkel interaktif, membetulkan semua pautan dokumentasi yang rosak dan meningkatkan kualiti kandungan keseluruhan untuk pembangun AI yang menggunakan Microsoft AZD.**

#### Ditambahkan
- **📝 CONTRIBUTING.md**: Dokumen garis panduan sumbangan baharu yang merangkumi:
  - Arahan yang jelas untuk melaporkan isu dan mencadangkan perubahan
  - Piawaian dokumentasi untuk kandungan baharu
  - Garis panduan contoh kod dan konvensyen mesej komit
  - Maklumat penglibatan komuniti

#### Disiapkan
- **🎯 Modul Bengkel 7 (Rumusan)**: Modul rumusan yang disiapkan sepenuhnya, merangkumi:
  - Ringkasan menyeluruh pencapaian bengkel
  - Bahagian konsep utama yang dikuasai, meliputi AZD, templat dan Microsoft Foundry
  - Saranan untuk meneruskan perjalanan pembelajaran
  - Latihan cabaran bengkel dengan penarafan kesukaran
  - Pautan maklum balas dan sokongan komuniti

- **📚 Modul Bengkel 3 (Huraikan)**: Objektif pembelajaran dikemas kini dengan:
  - Panduan mengaktifkan GitHub Copilot dengan pelayan MCP
  - Pemahaman tentang struktur folder templat AZD
  - Infrastruktur sebagai kod (Bicep) corak penyusunan
  - Arahan makmal amali

- **🔧 Modul Bengkel 6 (Peleraian)**: Disiapkan dengan:
  - Objektif pembersihan sumber dan pengurusan kos
  - `azd down` penggunaan untuk nyahperuntukan infrastruktur dengan selamat
  - Panduan pemulihan perkhidmatan kognitif yang dipadam secara lembut
  - Cadangan penerokaan bonus untuk GitHub Copilot dan Azure Portal

#### Dibaiki
- **🔗 Pembaikan Pautan Rosak**: Lebih 15 pautan dokumentasi dalaman yang rosak diselesaikan:
  - `docs/ai-foundry/ai-model-deployment.md`: Laluan ke microsoft-foundry-integration.md diperbaiki
  - `docs/troubleshooting/ai-troubleshooting.md`: Laluan ai-model-deployment.md dan production-ai-practices.md dibetulkan
  - `docs/getting-started/first-project.md`: cicd-integration.md yang tidak wujud digantikan dengan deployment-guide.md
  - `examples/retail-scenario.md`: Laluan ke FAQ dan panduan penyelesaian masalah diperbaiki
  - `examples/container-app/microservices/README.md`: Laluan ke halaman utama kursus dan panduan penggunaan dibetulkan
  - `resources/faq.md` dan `resources/glossary.md`: Rujukan bab AI dikemas kini
  - `course-outline.md`: Rujukan kepada panduan pengajar dan makmal bengkel AI diperbaiki

- **📅 Sepanduk Status Bengkel**: Dikemas kini daripada “Dalam Pembinaan” kepada status bengkel aktif dengan tarikh Februari 2026

- **🔗 Navigasi Bengkel**: Pautan navigasi rosak dalam README.md bengkel yang menunjuk ke folder lab-1-azd-basics yang tidak wujud telah diperbaiki

#### Diubah
- **Pembentangan Bengkel**: Amaran “dalam pembinaan” dibuang; bengkel kini lengkap dan sedia digunakan
- **Ketekalan Navigasi**: Memastikan semua modul bengkel mempunyai navigasi antara modul yang betul
- **Rujukan Laluan Pembelajaran**: Rujukan silang bab dikemas kini supaya menggunakan laluan microsoft-foundry yang betul

#### Disahkan
- ✅ Semua fail Markdown bahasa Inggeris mempunyai pautan dalaman yang sah
- ✅ Modul bengkel 0-7 lengkap dengan objektif pembelajaran
- ✅ Navigasi antara bab dan modul berfungsi dengan betul
- ✅ Kandungan sesuai untuk pembangun AI yang menggunakan Microsoft AZD
- ✅ Bahasa dan struktur mesra pemula dikekalkan di seluruh kandungan
- ✅ CONTRIBUTING.md menyediakan panduan yang jelas untuk penyumbang komuniti

#### Pelaksanaan Teknikal
- **Pengesahan Pautan**: Skrip PowerShell automatik mengesahkan semua pautan dalaman .md
- **Audit Kandungan**: Semakan manual terhadap kelengkapan bengkel dan kesesuaiannya untuk pemula
- **Sistem Navigasi**: Corak navigasi bab dan modul yang konsisten digunakan

#### Nota
- **Skop**: Perubahan hanya digunakan pada dokumentasi bahasa Inggeris
- **Terjemahan**: Folder terjemahan tidak dikemas kini dalam versi ini (terjemahan automatik akan disegerakkan kemudian)
- **Tempoh Bengkel**: Bengkel lengkap kini menyediakan 3-4 jam pembelajaran amali

---

### [v3.8.0] - 2025-11-19

#### Dokumentasi Lanjutan: Pemantauan, Keselamatan dan Corak Berbilang Ejen
**Versi ini menambahkan pelajaran gred A yang menyeluruh tentang integrasi Application Insights, corak pengesahan dan penyelarasan berbilang ejen untuk penggunaan pengeluaran.**

#### Ditambahkan
- **📊 Pelajaran Integrasi Application Insights**: dalam `docs/pre-deployment/application-insights.md`:
  - penggunaan tertumpu AZD dengan peruntukan automatik
  - Templat Bicep lengkap untuk Application Insights + Log Analytics
  - Aplikasi Python berfungsi dengan telemetri tersuai (Lebih 1,200 baris)
  - AI/corak pemantauan LLM (token model Microsoft Foundry/penjejakan kos)
  - 6 rajah Mermaid (seni bina, pengesanan teragih, aliran telemetri)
  - 3 latihan amali (makluman, papan pemuka, pemantauan AI)
  - Contoh pertanyaan Kusto dan strategi pengoptimuman kos
  - Penstriman metrik langsung dan nyahpepijat masa nyata
  - Tempoh pembelajaran 40-50 minit dengan corak sedia untuk pengeluaran

- **🔐 Pelajaran Corak Pengesahan & Keselamatan**: dalam `docs/getting-started/authsecurity.md`:
  - 3 corak pengesahan (rentetan sambungan, Key Vault, identiti terurus)
  - Templat infrastruktur Bicep lengkap untuk penggunaan yang selamat
  - Kod aplikasi Node.js dengan integrasi Azure SDK
  - 3 latihan lengkap (mendayakan identiti terurus, identiti yang ditetapkan pengguna, penggiliran Key Vault)
  - Amalan terbaik keselamatan dan konfigurasi RBAC
  - Panduan penyelesaian masalah dan analisis kos
  - Corak pengesahan tanpa kata laluan yang sedia untuk pengeluaran

- **🤖 Pelajaran Corak Penyelarasan Berbilang Ejen**: dalam `docs/pre-deployment/coordination-patterns.md`:
  - 5 corak penyelarasan (berjujukan, selari, hierarki, dipacu peristiwa, konsensus)
  - Pelaksanaan perkhidmatan penyelaras yang lengkap (Python/Flask, lebih 1,500 baris)
  - 3 pelaksanaan ejen khusus (Penyelidik, Penulis, Editor)
  - Integrasi Service Bus untuk baris gilir mesej
  - Pengurusan keadaan Cosmos DB untuk sistem teragih
  - 6 rajah Mermaid yang menunjukkan interaksi ejen
  - 3 latihan lanjutan (pengendalian tamat masa, logik percubaan semula, pemutus litar)
  - Pecahan kos ($240-565/bulan) dengan strategi pengoptimuman
  - Integrasi Application Insights untuk pemantauan

#### Dipertingkatkan
- **Bab Sebelum Penggunaan**: Kini merangkumi corak pemantauan dan penyelarasan yang menyeluruh
- **Bab Bermula**: Dipertingkatkan dengan corak pengesahan profesional
- **Kesediaan Pengeluaran**: Liputan lengkap daripada keselamatan hingga kebolehcerapan
- **Rangka Kursus**: Dikemas kini untuk merujuk pelajaran baharu dalam Bab 3 dan 6

#### Diubah
- **Perkembangan Pembelajaran**: Penyepaduan keselamatan dan pemantauan yang lebih baik di seluruh kursus
- **Kualiti Dokumentasi**: Piawaian gred A yang konsisten (95-97%) merentas pelajaran baharu
- **Corak Pengeluaran**: Liputan hujung-ke-hujung yang lengkap untuk penggunaan perusahaan

#### Dipertingkatkan
- **Pengalaman Pembangun**: Laluan yang jelas daripada pembangunan kepada pemantauan pengeluaran
- **Piawaian Keselamatan**: Corak profesional untuk pengurusan pengesahan dan rahsia
- **Kebolehcerapan**: Integrasi Application Insights yang lengkap dengan AZD
- **Beban Kerja AI**: Pemantauan khusus untuk Model Microsoft Foundry dan sistem berbilang ejen

#### Disahkan
- ✅ Semua pelajaran merangkumi kod berfungsi yang lengkap (bukan sekadar cebisan kod)
- ✅ Rajah Mermaid untuk pembelajaran visual (19 keseluruhan merentas 3 pelajaran)
- ✅ Latihan amali dengan langkah pengesahan (9 keseluruhan)
- ✅ Templat Bicep sedia untuk pengeluaran yang boleh digunakan melalui `azd up`
- ✅ Analisis kos dan strategi pengoptimuman
- ✅ Panduan penyelesaian masalah dan amalan terbaik
- ✅ Semakan pengetahuan dengan perintah pengesahan

#### Hasil Penarafan Dokumentasi
- **docs/pra-penggunaan/application-insights.md**: - Panduan pemantauan menyeluruh
- **docs/getting-started/authsecurity.md**: - Corak keselamatan profesional
- **docs/pra-penggunaan/coordination-patterns.md**: - Seni bina berbilang ejen lanjutan
- **Kandungan Baharu Keseluruhan**: - Piawaian kualiti tinggi yang konsisten

#### Pelaksanaan Teknikal
- **Application Insights**: Log Analytics + telemetri tersuai + penjejakan teragih
- **Pengesahan**: Identiti Terurus + Key Vault + corak RBAC
- **Berbilang Ejen**: Service Bus + Cosmos DB + Container Apps + orkestrasi
- **Pemantauan**: Metrik langsung + pertanyaan Kusto + amaran + papan pemuka
- **Pengurusan Kos**: Strategi pensampelan, dasar pengekalan, kawalan belanjawan

### [v3.7.0] - 2025-11-19

#### Penambahbaikan Kualiti Dokumentasi dan Contoh Model Microsoft Foundry Baharu
**Versi ini meningkatkan kualiti dokumentasi di seluruh repositori dan menambah contoh pelaksanaan Model Microsoft Foundry yang lengkap dengan antara muka sembang gpt-4.1.**

#### Ditambahkan
- **🤖 Contoh Sembang Model Microsoft Foundry**: Pelaksanaan gpt-4.1 lengkap dengan implementasi berfungsi dalam `examples/azure-openai-chat/`:
  - Infrastruktur Model Microsoft Foundry yang lengkap (Pelaksanaan model gpt-4.1)
  - Antara muka sembang baris perintah Python dengan sejarah perbualan
  - Integrasi Key Vault untuk penyimpanan kunci API yang selamat
  - Penjejakan penggunaan token dan anggaran kos
  - Pengehadan kadar dan pengendalian ralat
  - README komprehensif dengan panduan pelaksanaan 35–45 minit
  - 11 fail sedia untuk produksi (Templat Bicep, aplikasi Python, konfigurasi)
- **📚 Latihan Dokumentasi**: Latihan amali ditambah pada panduan konfigurasi:
  - Latihan 1: Konfigurasi berbilang persekitaran (15 minit)
  - Latihan 2: Amalan pengurusan rahsia (10 minit)
  - Kriteria kejayaan dan langkah pengesahan yang jelas
- **✅ Pengesahan Pelaksanaan**: Bahagian pengesahan ditambah pada panduan pelaksanaan:
  - Prosedur pemeriksaan kesihatan
  - Senarai semak kriteria kejayaan
  - Output yang dijangka bagi semua arahan pelaksanaan
  - Rujukan ringkas penyelesaian masalah

#### Dipertingkatkan
- **contoh/README.md**: Dikemas kini kepada kualiti gred A (93%):
  - azure-openai-chat ditambahkan pada semua bahagian yang berkaitan
  - Bilangan contoh tempatan dikemas kini daripada 3 kepada 4
  - Ditambahkan pada jadual Contoh Aplikasi AI
  - Disepadukan ke dalam Mula Pantas untuk Pengguna Pertengahan
  - Ditambahkan pada bahagian Templat Microsoft Foundry
  - Matriks Perbandingan dan bahagian penemuan teknologi dikemas kini
- **Kualiti Dokumentasi**: B+ dipertingkatkan (87%) → A- (92%) di seluruh folder docs:
  - Output yang dijangka ditambahkan pada contoh arahan penting
  - Langkah pengesahan disertakan untuk perubahan konfigurasi
  - Pembelajaran amali dipertingkatkan dengan latihan praktikal

#### Diubah
- **Perkembangan Pembelajaran**: Penyepaduan contoh AI yang lebih baik untuk pelajar peringkat pertengahan
- **Struktur Dokumentasi**: Latihan yang lebih boleh dilaksanakan dengan hasil yang jelas
- **Proses Pengesahan**: Kriteria kejayaan yang jelas ditambahkan pada aliran kerja utama

#### Dipertingkatkan
- **Pengalaman Pembangun**: Pelaksanaan Model Microsoft Foundry kini mengambil masa 35–45 minit (berbanding 60–90 minit untuk alternatif yang rumit)
- **Ketelusan Kos**: Anggaran kos yang jelas ($50-200/bulan) untuk contoh Model Microsoft Foundry
- **Laluan Pembelajaran**: Pembangun AI mempunyai titik permulaan yang jelas dengan azure-openai-chat
- **Piawaian Dokumentasi**: Output yang dijangka dan langkah pengesahan yang konsisten

#### Disahkan
- ✅ Contoh Model Microsoft Foundry berfungsi sepenuhnya dengan `azd up`
- ✅ Kesemua 11 fail pelaksanaan betul dari segi sintaks
- ✅ Arahan README sepadan dengan pengalaman pelaksanaan sebenar
- ✅ Pautan dokumentasi dikemas kini di lebih 8 lokasi
- ✅ Indeks contoh mencerminkan 4 contoh tempatan dengan tepat
- ✅ Tiada pautan luaran pendua dalam jadual
- ✅ Semua rujukan navigasi adalah betul

#### Pelaksanaan Teknikal
- **Seni Bina Model Microsoft Foundry**: Corak gpt-4.1 + Key Vault + Container Apps
- **Keselamatan**: Sedia untuk Identiti Terurus, rahsia dalam Key Vault
- **Pemantauan**: Integrasi Application Insights
- **Pengurusan Kos**: Penjejakan token dan pengoptimuman penggunaan
- **Pelaksanaan**: Satu `azd up` arahan untuk persediaan lengkap

### [v3.6.0] - 2025-11-19

#### Kemas Kini Utama: Contoh Pelaksanaan Container App
**Versi ini memperkenalkan contoh pelaksanaan aplikasi kontena yang komprehensif dan sedia untuk produksi menggunakan Azure Developer CLI (AZD), dengan dokumentasi lengkap dan penyepaduan ke dalam laluan pembelajaran.**

#### Ditambahkan
- **🚀 Contoh Container App**: Contoh tempatan baharu dalam `examples/container-app/`:
  - [Panduan Induk](examples/container-app/README.md): Gambaran keseluruhan lengkap pelaksanaan berkontena, mula pantas, produksi dan corak lanjutan
  - [API Flask Ringkas](../../examples/container-app/simple-flask-api): API REST mesra pemula dengan penskalaan hingga sifar, probe kesihatan, pemantauan dan penyelesaian masalah
  - [Seni Bina Perkhidmatan Mikro](../../examples/container-app/microservices): Pelaksanaan berbilang perkhidmatan sedia untuk produksi (Gerbang API, Produk, Pesanan, Pengguna, Pemberitahuan), pemesejan tak segerak, Service Bus, Cosmos DB, Azure SQL, penjejakan teragih, biru-hijau/pelaksanaan kenari
- **Amalan Terbaik**: Keselamatan, pemantauan, pengoptimuman kos dan CI/Panduan CD untuk beban kerja berkontena
- **Contoh Kod**: Lengkap `azure.yaml`, templat Bicep dan pelaksanaan perkhidmatan berbilang bahasa (Python, Node.js, C#, Go)
- **Pengujian dan Penyelesaian Masalah**: Senario ujian hujung ke hujung, arahan pemantauan, panduan penyelesaian masalah

#### Diubah
- **README.md**: Dikemas kini untuk menampilkan dan memautkan contoh aplikasi kontena baharu di bawah "Contoh Tempatan - Aplikasi Kontena"
- **contoh/README.md**: Dikemas kini untuk menonjolkan contoh aplikasi kontena, menambah entri matriks perbandingan dan mengemas kini rujukan teknologi/seni bina
- **Rangka Kursus dan Panduan Pembelajaran**: Dikemas kini untuk merujuk contoh aplikasi kontena baharu dan corak pelaksanaan dalam bab yang berkaitan

#### Disahkan
- ✅ Semua contoh baharu boleh dilaksanakan dengan `azd up` dan mengikut amalan terbaik
- ✅ Pautan silang dokumentasi dan navigasi dikemas kini
- ✅ Contoh meliputi senario daripada peringkat pemula hingga lanjutan, termasuk perkhidmatan mikro produksi

#### Nota
- **Skop**: Dokumentasi dan contoh bahasa Inggeris sahaja
- **Langkah Seterusnya**: Kembangkan dengan corak kontena lanjutan tambahan dan automasi CI/CD dalam keluaran akan datang

### [v3.5.0] - 2025-11-19

#### Penjenamaan Semula Produk: Microsoft Foundry
**Versi ini melaksanakan perubahan nama produk secara menyeluruh daripada "Microsoft Foundry" kepada "Microsoft Foundry" di seluruh dokumentasi bahasa Inggeris, selaras dengan penjenamaan semula rasmi Microsoft.**

#### Diubah
- **🔄 Kemas Kini Nama Produk**: Penjenamaan semula sepenuhnya daripada "Microsoft Foundry" kepada "Microsoft Foundry"
  - Semua rujukan dikemas kini dalam dokumentasi bahasa Inggeris di seluruh `docs/` folder
  - Nama folder ditukar: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Nama fail ditukar: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Jumlah: 23 rujukan kandungan dikemas kini merentasi 7 fail dokumentasi

- **📁 Perubahan Struktur Folder**:
  - `docs/ai-foundry/` dinamakan semula kepada `docs/microsoft-foundry/`
  - Semua rujukan silang dikemas kini untuk mencerminkan struktur folder baharu
  - Pautan navigasi disahkan di seluruh dokumentasi

- **📄 Penamaan Semula Fail**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Semua pautan dalaman dikemas kini untuk merujuk nama fail baharu

#### Fail yang Dikemas Kini
- **Dokumentasi Bab** (7 fail):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 3 kemas kini pautan navigasi
  - `docs/microsoft-foundry/ai-workshop-lab.md` - 4 rujukan nama produk dikemas kini
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Sudah menggunakan Microsoft Foundry (daripada kemas kini terdahulu)
  - `docs/microsoft-foundry/production-ai-practices.md` - 3 rujukan dikemas kini (gambaran keseluruhan, maklum balas komuniti, dokumentasi)
  - `docs/getting-started/azd-basics.md` - 4 pautan rujukan silang dikemas kini
  - `docs/getting-started/first-project.md` - 2 pautan navigasi bab dikemas kini
  - `docs/getting-started/installation.md` - 2 pautan bab seterusnya dikemas kini
  - `docs/troubleshooting/ai-troubleshooting.md` - 3 rujukan dikemas kini (navigasi, komuniti Discord)
  - `docs/troubleshooting/common-issues.md` - 1 pautan navigasi dikemas kini
  - `docs/troubleshooting/debugging.md` - 1 pautan navigasi dikemas kini

- **Fail Struktur Kursus** (2 fail):
  - `README.md` - 17 rujukan dikemas kini (gambaran keseluruhan kursus, tajuk bab, bahagian templat, pandangan komuniti)
  - `course-outline.md` - 14 rujukan dikemas kini (gambaran keseluruhan, objektif pembelajaran, sumber bab)

#### Disahkan
- ✅ Tiada lagi rujukan laluan folder "ai-foundry" dalam dokumen bahasa Inggeris
- ✅ Tiada lagi rujukan nama produk "Microsoft Foundry" dalam dokumen bahasa Inggeris
- ✅ Semua pautan navigasi berfungsi dengan struktur folder baharu
- ✅ Penamaan semula fail dan folder berjaya diselesaikan
- ✅ Rujukan silang antara bab disahkan

#### Nota
- **Skop**: Perubahan digunakan pada dokumentasi bahasa Inggeris dalam `docs/` folder sahaja
- **Terjemahan**: Folder terjemahan (`translations/`) tidak dikemas kini dalam versi ini
- **Bengkel**: Bahan bengkel (`workshop/`) tidak dikemas kini dalam versi ini
- **Contoh**: Fail contoh mungkin masih merujuk penamaan lama (akan ditangani dalam kemas kini akan datang)
- **Pautan Luaran**: URL luaran dan rujukan repositori GitHub kekal tidak berubah

#### Panduan Migrasi untuk Penyumbang
Jika anda mempunyai cabang tempatan atau dokumentasi yang merujuk struktur lama:
1. Kemas kini rujukan folder: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Kemas kini rujukan fail: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Gantikan nama produk: "Microsoft Foundry" → "Microsoft Foundry"
4. Sahkan bahawa semua pautan dokumentasi dalaman masih berfungsi

---

### [v3.4.0] - 2025-10-24

#### Penambahbaikan Pratonton dan Pengesahan Infrastruktur
**Versi ini memperkenalkan sokongan komprehensif untuk ciri pratonton Azure Developer CLI yang baharu dan meningkatkan pengalaman pengguna bengkel.**

#### Ditambahkan
- **🧪 Dokumentasi Ciri azd provision --preview**: Liputan komprehensif tentang keupayaan pratonton infrastruktur yang baharu
  - Rujukan arahan dan contoh penggunaan dalam helaian ringkas
  - Penyepaduan terperinci dalam panduan penyediaan dengan kes penggunaan dan manfaat
  - Penyepaduan pemeriksaan pra-penerbangan untuk pengesahan pelaksanaan yang lebih selamat
  - Kemas kini panduan permulaan dengan amalan pelaksanaan yang mengutamakan keselamatan
- **🚧 Sepanduk Status Bengkel**: Sepanduk HTML profesional yang menunjukkan status pembangunan bengkel
  - Reka bentuk gradien dengan penanda pembinaan untuk komunikasi pengguna yang jelas
  - Cap masa kemas kini terakhir untuk ketelusan
  - Reka bentuk responsif mudah alih untuk semua jenis peranti

#### Dipertingkatkan
- **Keselamatan Infrastruktur**: Fungsi pratonton disepadukan di seluruh dokumentasi pelaksanaan
- **Pengesahan Sebelum Pelaksanaan**: Skrip automatik kini menyertakan pengujian pratonton infrastruktur
- **Aliran Kerja Pembangun**: Urutan arahan dikemas kini untuk menyertakan pratonton sebagai amalan terbaik
- **Pengalaman Bengkel**: Jangkaan pengguna tentang status pembangunan kandungan ditetapkan dengan jelas

#### Diubah
- **Amalan Terbaik Pelaksanaan**: Aliran kerja yang mengutamakan pratonton kini disyorkan
- **Aliran Dokumentasi**: Pengesahan infrastruktur dialihkan lebih awal dalam proses pembelajaran
- **Penyampaian Bengkel**: Komunikasi status profesional dengan garis masa pembangunan yang jelas

#### Dipertingkatkan
- **Pendekatan Mengutamakan Keselamatan**: Perubahan infrastruktur kini boleh disahkan sebelum pelaksanaan
- **Kerjasama Pasukan**: Hasil pratonton boleh dikongsi untuk semakan dan kelulusan
- **Kesedaran Kos**: Pemahaman yang lebih baik tentang kos sumber sebelum penyediaan
- **Pengurangan Risiko**: Kegagalan pelaksanaan dikurangkan melalui pengesahan awal

#### Pelaksanaan Teknikal
- **Penyepaduan Berbilang Dokumen**: Ciri pratonton didokumentasikan dalam 4 fail utama
- **Corak Arahan**: Sintaks dan contoh yang konsisten di seluruh dokumentasi
- **Penyepaduan Amalan Terbaik**: Pratonton disertakan dalam aliran kerja dan skrip pengesahan
- **Petunjuk Visual**: Penanda ciri BAHARU yang jelas untuk memudahkan penemuan

#### Infrastruktur Bengkel
- **Komunikasi Status**: Sepanduk HTML profesional dengan gaya gradien
- **Pengalaman Pengguna**: Status pembangunan yang jelas mengelakkan kekeliruan
- **Penyampaian Profesional**: Mengekalkan kredibiliti repositori sambil menetapkan jangkaan
- **Ketelusan Garis Masa**: Cap masa kemas kini terakhir Oktober 2025 demi akauntabiliti

### [v3.3.0] - 2025-09-24

#### Bahan Bengkel dan Pengalaman Pembelajaran Interaktif yang Dipertingkatkan
**Versi ini memperkenalkan bahan bengkel yang komprehensif dengan panduan interaktif berasaskan pelayar dan laluan pembelajaran berstruktur.**

#### Ditambahkan
- **🎥 Panduan Bengkel Interaktif**: Pengalaman bengkel berasaskan pelayar dengan keupayaan pratonton MkDocs
- **📝 Arahan Bengkel Berstruktur**: Laluan pembelajaran berpandu 7 langkah daripada penerokaan hingga penyesuaian
  - 0-Introduction: Gambaran keseluruhan dan persediaan bengkel
  - 1-Select-AI-Template: Proses penerokaan dan pemilihan templat
  - 2-Validate-AI-Template: Prosedur pelaksanaan dan pengesahan
  - 3-Deconstruct-AI-Template: Memahami seni bina templat
  - 4-Configure-AI-Template: Konfigurasi dan penyesuaian
  - 5-Customize-AI-Template: Pengubahsuaian dan iterasi lanjutan
  - 6-Teardown-Infrastructure: Pembersihan dan pengurusan sumber
  - 7-Wrap-up: Ringkasan dan langkah seterusnya
- **🛠️ Peralatan Bengkel**: Konfigurasi MkDocs dengan tema Material untuk pengalaman pembelajaran yang dipertingkatkan
- **🎯 Laluan Pembelajaran Amali**: Metodologi 3 langkah (Penerokaan → Pelaksanaan → Penyesuaian)
- **📱 Penyepaduan GitHub Codespaces**: Persediaan persekitaran pembangunan yang lancar

#### Dipertingkatkan
- **Makmal Bengkel AI**: Diperluas dengan pengalaman pembelajaran berstruktur yang komprehensif selama 2–3 jam
- **Dokumentasi Bengkel**: Penyampaian profesional dengan navigasi dan bantuan visual
- **Perkembangan Pembelajaran**: Panduan langkah demi langkah yang jelas daripada pemilihan templat hingga pelaksanaan produksi
- **Pengalaman Pembangun**: Peralatan bersepadu untuk aliran kerja pembangunan yang lebih lancar

#### Dipertingkatkan
- **Kebolehcapaian**: Antara muka berasaskan pelayar dengan carian, fungsi salin dan togol tema
- **Pembelajaran Kendiri**: Struktur bengkel fleksibel yang menyesuaikan diri dengan kelajuan pembelajaran berbeza
- **Aplikasi Praktikal**: Senario pelaksanaan templat AI dunia sebenar
- **Penyepaduan Komuniti**: Penyepaduan Discord untuk sokongan dan kerjasama bengkel

#### Ciri Bengkel
- **Carian Terbina Dalam**: Penemuan kata kunci dan pelajaran dengan pantas
- **Salin Blok Kod**: Fungsi salin dengan mengarahkan kursor ke atas semua contoh kod
- **Togol Tema**: Gelap/sokongan mod cerah untuk pilihan yang berbeza
- **Aset Visual**: Tangkapan skrin dan rajah untuk pemahaman yang lebih baik
- **Penyepaduan Bantuan**: Akses terus ke Discord untuk sokongan komuniti

### [v3.2.0] - 2025-09-17

#### Penstrukturan Semula Navigasi Utama dan Sistem Pembelajaran Berasaskan Bab
**Versi ini memperkenalkan struktur pembelajaran berasaskan bab yang menyeluruh dengan navigasi yang dipertingkatkan di seluruh repositori.**

#### Ditambah
- **📚 Sistem Pembelajaran Berasaskan Bab**: Menyusun semula keseluruhan kursus kepada 8 bab pembelajaran progresif
  - Bab 1: Asas dan Mula Pantas (⭐ - 30–45 minit)
  - Bab 2: Pembangunan AI-First (⭐⭐ - 1–2 jam)
  - Bab 3: Konfigurasi dan Pengesahan (⭐⭐ - 45–60 minit)
  - Bab 4: Infrastruktur sebagai Kod dan Penggunaan (⭐⭐⭐ - 1–1.5 jam)
  - Bab 5: Penyelesaian AI Berbilang Ejen (⭐⭐⭐⭐ - 2–3 jam)
  - Bab 6: Pengesahan dan Perancangan Sebelum Penggunaan (⭐⭐ - 1 jam)
  - Bab 7: Penyelesaian Masalah dan Penyahpepijatan (⭐⭐ - 1–1.5 jam)
  - Bab 8: Corak Pengeluaran dan Perusahaan (⭐⭐⭐⭐ - 2–3 jam)
- **📚 Sistem Navigasi Menyeluruh**: Pengepala dan pengaki navigasi yang konsisten merentas semua dokumentasi
- **🎯 Penjejakan Kemajuan**: Senarai semak penyiapan kursus dan sistem pengesahan pembelajaran
- **🗺Panduan Laluan Pembelajaran**: Titik permulaan yang jelas untuk pelbagai tahap pengalaman dan matlamat
- **🔗 Navigasi Rujukan Silang**: Bab berkaitan dan prasyarat dipautkan dengan jelas

#### Dipertingkatkan
- **Struktur README**: Diubah menjadi platform pembelajaran berstruktur dengan susunan berasaskan bab
- **Navigasi Dokumentasi**: Setiap halaman kini menyertakan konteks bab dan panduan kemajuan
- **Susunan Templat**: Contoh dan templat dipetakan kepada bab pembelajaran yang sesuai
- **Penyepaduan Sumber**: Helaian rujukan, FAQ dan panduan belajar dihubungkan dengan bab yang berkaitan
- **Penyepaduan Bengkel**: Makmal amali dipetakan kepada objektif pembelajaran beberapa bab

#### Diubah
- **Kemajuan Pembelajaran**: Beralih daripada dokumentasi linear kepada pembelajaran berasaskan bab yang fleksibel
- **Penempatan Konfigurasi**: Panduan konfigurasi dialihkan menjadi Bab 3 demi aliran pembelajaran yang lebih baik
- **Penyepaduan Kandungan AI**: Penyepaduan kandungan khusus AI yang lebih baik sepanjang perjalanan pembelajaran
- **Kandungan Pengeluaran**: Corak lanjutan disatukan dalam Bab 8 untuk pelajar perusahaan

#### Dipertingkatkan
- **Pengalaman Pengguna**: Serbuk roti navigasi dan penunjuk kemajuan bab yang jelas
- **Kebolehcapaian**: Corak navigasi yang konsisten untuk memudahkan penerokaan kursus
- **Persembahan Profesional**: Struktur kursus gaya universiti yang sesuai untuk latihan akademik dan korporat
- **Kecekapan Pembelajaran**: Masa untuk mencari kandungan yang berkaitan dikurangkan melalui penyusunan yang lebih baik

#### Pelaksanaan Teknikal
- **Pengepala Navigasi**: Navigasi bab diseragamkan merentas lebih 40 fail dokumentasi
- **Navigasi Pengaki**: Panduan kemajuan dan penunjuk penyiapan bab yang konsisten
- **Pemautan Silang**: Sistem pemautan dalaman menyeluruh yang menghubungkan konsep berkaitan
- **Pemetaan Bab**: Templat dan contoh dikaitkan dengan jelas kepada objektif pembelajaran

#### Penambahbaikan Panduan Belajar
- **📚 Objektif Pembelajaran Menyeluruh**: Panduan belajar disusun semula agar selaras dengan sistem 8 bab
- **🎯 Penilaian Berasaskan Bab**: Setiap bab merangkumi objektif pembelajaran khusus dan latihan praktikal
- **📋 Penjejakan Kemajuan**: Jadual pembelajaran mingguan dengan hasil yang boleh diukur dan senarai semak penyiapan
- **❓ Soalan Penilaian**: Soalan pengesahan pengetahuan bagi setiap bab dengan hasil profesional
- **🛠Latihan Praktikal**: Aktiviti amali dengan senario penggunaan sebenar dan penyelesaian masalah
- **📊 Kemajuan Kemahiran**: Perkembangan yang jelas daripada konsep asas kepada corak perusahaan dengan tumpuan pada pembangunan kerjaya
- **🎓 Rangka Kerja Pensijilan**: Hasil pembangunan profesional dan sistem pengiktirafan komuniti
- **⏱Pengurusan Garis Masa**: Pelan pembelajaran 10 minggu yang tersusun dengan pengesahan pencapaian penting

### [v3.1.0] - 2025-09-17

#### Penyelesaian AI Berbilang Ejen yang Dipertingkatkan
**Versi ini menambah baik penyelesaian runcit berbilang ejen dengan penamaan ejen yang lebih baik dan dokumentasi yang dipertingkatkan.**

#### Diubah
- **Istilah Berbilang Ejen**: Menggantikan "ejen Cora" dengan "ejen pelanggan" di seluruh penyelesaian runcit berbilang ejen demi pemahaman yang lebih jelas
- **Seni Bina Ejen**: Mengemas kini semua dokumentasi, templat ARM dan contoh kod supaya menggunakan penamaan "ejen pelanggan" yang konsisten
- **Contoh Konfigurasi**: Memodenkan corak konfigurasi ejen dengan konvensyen penamaan yang dikemas kini
- **Konsistensi Dokumentasi**: Memastikan semua rujukan menggunakan nama ejen yang profesional dan deskriptif

#### Dipertingkatkan
- **Pakej Templat ARM**: Mengemas kini retail-multiagent-arm-template dengan rujukan ejen pelanggan
- **Rajah Seni Bina**: Memperbaharui rajah Mermaid dengan penamaan ejen yang dikemas kini
- **Contoh Kod**: Kelas Python dan contoh pelaksanaan kini menggunakan penamaan CustomerAgent
- **Pemboleh Ubah Persekitaran**: Mengemas kini semua skrip penggunaan supaya menggunakan konvensyen CUSTOMER_AGENT_NAME yang ditetapkan

#### Dipertingkatkan
- **Pengalaman Pembangun**: Peranan dan tanggungjawab ejen dalam dokumentasi lebih jelas
- **Kesediaan untuk Pengeluaran**: Keselarasan yang lebih baik dengan konvensyen penamaan perusahaan
- **Bahan Pembelajaran**: Penamaan ejen yang lebih intuitif untuk tujuan pendidikan
- **Kebolehgunaan Templat**: Pemahaman yang lebih mudah tentang fungsi ejen dan corak penggunaan

#### Butiran Teknikal
- Mengemas kini rajah seni bina Mermaid dengan rujukan CustomerAgent
- Menggantikan nama kelas CoraAgent dengan CustomerAgent dalam contoh Python
- Mengubah konfigurasi JSON templat ARM supaya menggunakan jenis ejen "customer"
- Mengemas kini pemboleh ubah persekitaran daripada CORA_AGENT_* kepada CUSTOMER_AGENT_* corak
- Memperbaharui semua arahan penggunaan dan konfigurasi kontena

### [v3.0.0] - 2025-09-12

#### Perubahan Utama - Fokus pada Pembangun AI dan Penyepaduan Microsoft Foundry
**Versi ini mengubah repositori menjadi sumber pembelajaran berfokuskan AI yang menyeluruh dengan penyepaduan Microsoft Foundry.**

#### Ditambah
- **🤖 Laluan Pembelajaran AI-First**: Penstrukturan semula menyeluruh yang mengutamakan pembangun dan jurutera AI
- **Panduan Penyepaduan Microsoft Foundry**: Dokumentasi menyeluruh untuk menyambungkan AZD dengan perkhidmatan Microsoft Foundry
- **Corak Penggunaan Model AI**: Panduan terperinci yang merangkumi pemilihan model, konfigurasi dan strategi penggunaan pengeluaran
- **Makmal Bengkel AI**: Bengkel amali selama 2–3 jam untuk menukar aplikasi AI kepada penyelesaian yang boleh digunakan dengan AZD
- **Amalan Terbaik AI untuk Pengeluaran**: Corak sedia perusahaan untuk menskalakan, memantau dan melindungi beban kerja AI
- **Panduan Penyelesaian Masalah Khusus AI**: Panduan penyelesaian masalah menyeluruh untuk Microsoft Foundry Models, Cognitive Services dan isu penggunaan AI
- **Galeri Templat AI**: Koleksi pilihan templat Microsoft Foundry berserta penarafan kerumitan
- **Bahan Bengkel**: Struktur bengkel lengkap dengan makmal amali dan bahan rujukan

#### Dipertingkatkan
- **Struktur README**: Berfokuskan pembangun AI dengan data minat komuniti sebanyak 45% daripada Discord Microsoft Foundry
- **Laluan Pembelajaran**: Perjalanan khusus untuk pembangun AI di samping laluan tradisional untuk pelajar dan jurutera DevOps
- **Syor Templat**: Templat AI pilihan termasuk azure-search-openai-demo, contoso-chat dan openai-chat-app-quickstart
- **Penyepaduan Komuniti**: Sokongan komuniti Discord dipertingkatkan dengan saluran dan perbincangan khusus AI

#### Fokus pada Keselamatan dan Pengeluaran
- **Corak Identiti Terurus**: Konfigurasi pengesahan dan keselamatan khusus AI
- **Pengoptimuman Kos**: Penjejakan penggunaan token dan kawalan belanjawan untuk beban kerja AI
- **Penggunaan Berbilang Wilayah**: Strategi penggunaan aplikasi AI secara global
- **Pemantauan Prestasi**: Metrik khusus AI dan penyepaduan Application Insights

#### Kualiti Dokumentasi
- **Struktur Kursus Linear**: Kemajuan logik daripada corak penggunaan AI peringkat pemula kepada peringkat lanjutan
- **URL yang Disahkan**: Semua pautan repositori luaran telah disahkan dan boleh diakses
- **Rujukan Lengkap**: Semua pautan dokumentasi dalaman telah disahkan dan berfungsi
- **Sedia untuk Pengeluaran**: Corak penggunaan perusahaan dengan contoh dunia sebenar

### [v2.0.0] - 2025-09-09

#### Perubahan Utama - Penstrukturan Semula Repositori dan Penambahbaikan Profesional
**Versi ini merupakan rombakan ketara terhadap struktur repositori dan penyampaian kandungan.**

#### Ditambah
- **Rangka Kerja Pembelajaran Berstruktur**: Semua halaman dokumentasi kini merangkumi bahagian Pengenalan, Matlamat Pembelajaran dan Hasil Pembelajaran
- **Sistem Navigasi**: Ditambah/pautan pelajaran Sebelumnya dan Seterusnya di seluruh dokumentasi untuk kemajuan pembelajaran berpandu
- **Panduan Belajar**: study-guide.md yang menyeluruh dengan objektif pembelajaran, latihan amali dan bahan penilaian
- **Persembahan Profesional**: Semua ikon emoji dibuang demi kebolehcapaian dan penampilan profesional yang lebih baik
- **Struktur Kandungan Dipertingkatkan**: Penyusunan dan aliran bahan pembelajaran dipertingkatkan

#### Diubah
- **Format Dokumentasi**: Semua dokumentasi diseragamkan dengan struktur berfokuskan pembelajaran yang konsisten
- **Aliran Navigasi**: Kemajuan logik dilaksanakan merentas semua bahan pembelajaran
- **Penyampaian Kandungan**: Unsur hiasan dibuang dan digantikan dengan pemformatan yang jelas dan profesional
- **Struktur Pautan**: Semua pautan dalaman dikemas kini untuk menyokong sistem navigasi baharu

#### Dipertingkatkan
- **Kebolehcapaian**: Kebergantungan pada emoji dibuang demi keserasian yang lebih baik dengan pembaca skrin
- **Penampilan Profesional**: Persembahan bersih bergaya akademik yang sesuai untuk pembelajaran perusahaan
- **Pengalaman Pembelajaran**: Pendekatan berstruktur dengan objektif dan hasil yang jelas bagi setiap pelajaran
- **Penyusunan Kandungan**: Aliran logik dan hubungan antara topik berkaitan yang lebih baik

### [v1.0.0] - 2025-09-09

#### Keluaran Awal - Repositori Pembelajaran AZD yang Menyeluruh

#### Ditambah
- **Struktur Dokumentasi Teras**
  - Siri panduan permulaan lengkap
  - Dokumentasi penggunaan dan penyediaan yang menyeluruh
  - Sumber penyelesaian masalah dan panduan penyahpepijatan yang terperinci
  - Alat dan prosedur pengesahan sebelum penggunaan

- **Modul Permulaan**
  - Asas AZD: Konsep dan istilah teras
  - Panduan Pemasangan: Arahan persediaan khusus platform
  - Panduan Konfigurasi: Persediaan persekitaran dan pengesahan
  - Tutorial Projek Pertama: Pembelajaran amali langkah demi langkah

- **Modul Penggunaan dan Penyediaan**
  - Panduan Penggunaan: Dokumentasi aliran kerja lengkap
  - Panduan Penyediaan: Infrastruktur sebagai Kod dengan Bicep
  - Amalan terbaik untuk penggunaan pengeluaran
  - Corak seni bina berbilang perkhidmatan

- **Modul Pengesahan Sebelum Penggunaan**
  - Perancangan Kapasiti: Pengesahan ketersediaan sumber Azure
  - Pemilihan SKU: Panduan menyeluruh tentang peringkat perkhidmatan
  - Semakan Pra-Penerbangan: Skrip pengesahan automatik (PowerShell dan Bash)
  - Alat anggaran kos dan perancangan belanjawan

- **Modul Penyelesaian Masalah**
  - Isu Lazim: Masalah yang kerap ditemui dan penyelesaiannya
  - Panduan Penyahpepijatan: Kaedah penyelesaian masalah yang sistematik
  - Teknik dan alat diagnostik lanjutan
  - Pemantauan dan pengoptimuman prestasi

- **Sumber dan Rujukan**
  - Helaian Rujukan Perintah: Rujukan pantas untuk perintah penting
  - Glosari: Takrif istilah dan akronim yang menyeluruh
  - FAQ: Jawapan terperinci kepada soalan lazim
  - Pautan sumber luaran dan hubungan komuniti

- **Contoh dan Templat**
  - Contoh Aplikasi Web Ringkas
  - Templat penggunaan Laman Web Statik
  - Konfigurasi Aplikasi Kontena
  - Corak penyepaduan pangkalan data
  - Contoh seni bina perkhidmatan mikro
  - Pelaksanaan fungsi tanpa pelayan

#### Ciri-ciri
- **Sokongan Berbilang Platform**: Panduan pemasangan dan konfigurasi untuk Windows, macOS dan Linux
- **Pelbagai Tahap Kemahiran**: Kandungan direka untuk pelajar hingga pembangun profesional
- **Fokus Praktikal**: Contoh amali dan senario dunia sebenar
- **Liputan Menyeluruh**: Daripada konsep asas hingga corak perusahaan lanjutan
- **Pendekatan Mengutamakan Keselamatan**: Amalan terbaik keselamatan diterapkan di seluruh kandungan
- **Pengoptimuman Kos**: Panduan untuk penggunaan yang menjimatkan kos dan pengurusan sumber

#### Kualiti Dokumentasi
- **Contoh Kod Terperinci**: Contoh kod praktikal yang telah diuji
- **Arahan Langkah demi Langkah**: Panduan yang jelas dan boleh dilaksanakan
- **Pengendalian Ralat Menyeluruh**: Penyelesaian masalah untuk isu lazim
- **Penerapan Amalan Terbaik**: Piawaian dan syor industri
- **Keserasian Versi**: Dikemas kini dengan perkhidmatan Azure dan ciri azd terkini

## Penambahbaikan Masa Hadapan yang Dirancang

### Versi 3.1.0 (Dirancang)
#### Pengembangan Platform AI
- **Sokongan Berbilang Model**: Corak penyepaduan untuk Hugging Face, Azure Machine Learning dan model tersuai
- **Rangka Kerja Ejen AI**: Templat untuk penggunaan LangChain, Semantic Kernel dan AutoGen
- **Corak RAG Lanjutan**: Pilihan pangkalan data vektor selain Azure AI Search (Pinecone, Weaviate dan sebagainya)
- **Kebolehcerapan AI**: Pemantauan dipertingkatkan untuk prestasi model, penggunaan token dan kualiti respons

#### Pengalaman Pembangun
- **Sambungan VS Code**: Pengalaman pembangunan AZD + Microsoft Foundry bersepadu
- **Penyepaduan GitHub Copilot**: Penjanaan templat AZD dengan bantuan AI
- **Tutorial Interaktif**: Latihan pengekodan amali dengan pengesahan automatik untuk senario AI
- **Kandungan Video**: Tutorial video tambahan untuk pembelajar visual yang memfokuskan penggunaan AI

### Versi 4.0.0 (Dirancang)
#### Corak AI Perusahaan
- **Rangka Kerja Tadbir Urus**: Tadbir urus model AI, pematuhan dan jejak audit
- **AI Berbilang Penyewa**: Corak untuk menyediakan perkhidmatan kepada berbilang pelanggan dengan perkhidmatan AI yang terasing
- **Penggunaan AI di Pinggir**: Penyepaduan dengan Azure IoT Edge dan tika kontena
- **AI Awan Hibrid**: Corak penggunaan berbilang awan dan hibrid untuk beban kerja AI

#### Ciri Lanjutan
- **Automasi Aliran Kerja AI**: Penyepaduan MLOps dengan aliran kerja Azure Machine Learning
- **Keselamatan Lanjutan**: Corak sifar kepercayaan, titik akhir persendirian dan perlindungan ancaman lanjutan
- **Pengoptimuman Prestasi**: Strategi penalaan dan penskalaan lanjutan untuk aplikasi AI berdaya pemprosesan tinggi
- **Pengedaran Global**: Corak penghantaran kandungan dan cache pinggir untuk aplikasi AI

### Versi 3.0.0 (Dirancang) - Digantikan oleh Keluaran Semasa
#### Cadangan Tambahan - Kini Dilaksanakan dalam v3.0.0
- ✅ **Kandungan Berfokuskan AI**: Penyepaduan Microsoft Foundry yang menyeluruh (Selesai)
- ✅ **Tutorial Interaktif**: Makmal bengkel AI amali (Selesai)
- ✅ **Modul Keselamatan Lanjutan**: Corak keselamatan khusus AI (Selesai)
- ✅ **Pengoptimuman Prestasi**: Strategi penalaan beban kerja AI (Selesai)

### Versi 2.1.0 (Dirancang) - Dilaksanakan sebahagiannya dalam v3.0.0
#### Penambahbaikan Kecil - Sebahagiannya Selesai dalam Keluaran Semasa
- ✅ **Contoh Tambahan**: Senario penggunaan berfokuskan AI (Selesai)
- ✅ **Soalan Lazim Lanjutan**: Soalan khusus AI dan penyelesaian masalah (Selesai)
- **Penyepaduan Alat**: Panduan penyepaduan IDE dan editor yang dipertingkatkan
- ✅ **Pengembangan Pemantauan**: Corak pemantauan dan pemberitahuan khusus AI (Selesai)

#### Masih Dirancang untuk Keluaran Akan Datang
- **Dokumentasi Mesra Mudah Alih**: Reka bentuk responsif untuk pembelajaran mudah alih
- **Akses Luar Talian**: Pakej dokumentasi yang boleh dimuat turun
- **Penyepaduan IDE yang Dipertingkatkan**: Sambungan VS Code untuk aliran kerja AZD + AI
- **Papan Pemuka Komuniti**: Metrik komuniti masa nyata dan penjejakan sumbangan

## Menyumbang kepada Log Perubahan

### Melaporkan Perubahan
Apabila menyumbang kepada repositori ini, sila pastikan entri log perubahan merangkumi:

1. **Nombor Versi**: Mengikut pemversian semantik (major.minor.patch)
2. **Tarikh**: Tarikh keluaran atau kemas kini dalam format YYYY-MM-DD
3. **Kategori**: Ditambah, Diubah, Dikecam, Dialih keluar, Dibetulkan, Keselamatan
4. **Penerangan Jelas**: Penerangan ringkas tentang perkara yang berubah
5. **Penilaian Kesan**: Cara perubahan memberi kesan kepada pengguna sedia ada

### Kategori Perubahan

#### Ditambah
- Ciri, bahagian dokumentasi atau keupayaan baharu
- Contoh, templat atau sumber pembelajaran baharu
- Alat, skrip atau utiliti tambahan

#### Diubah
- Pengubahsuaian pada fungsi atau dokumentasi sedia ada
- Kemas kini untuk meningkatkan kejelasan atau ketepatan
- Penyusunan semula kandungan atau organisasi

#### Dikecam
- Ciri atau pendekatan yang sedang dihentikan secara berperingkat
- Bahagian dokumentasi yang dijadualkan untuk dialih keluar
- Kaedah yang mempunyai alternatif lebih baik

#### Dialih keluar
- Ciri, dokumentasi atau contoh yang tidak lagi relevan
- Maklumat lapuk atau pendekatan yang dikecam
- Kandungan berlebihan atau yang telah digabungkan

#### Dibetulkan
- Pembetulan ralat dalam dokumentasi atau kod
- Penyelesaian isu atau masalah yang dilaporkan
- Penambahbaikan pada ketepatan atau fungsi

#### Keselamatan
- Penambahbaikan atau pembetulan berkaitan keselamatan
- Kemas kini kepada amalan terbaik keselamatan
- Penyelesaian kelemahan keselamatan

### Garis Panduan Pemversian Semantik

#### Versi Utama (X.0.0)
- Perubahan yang memecahkan keserasian dan memerlukan tindakan pengguna
- Penyusunan semula kandungan atau organisasi yang ketara
- Perubahan yang mengubah pendekatan atau metodologi asas

#### Versi Minor (X.Y.0)
- Ciri atau kandungan baharu yang ditambahkan
- Penambahbaikan yang mengekalkan keserasian ke belakang
- Contoh, alat atau sumber tambahan

#### Versi Tampalan (X.Y.Z)
- Pembetulan pepijat dan pembetulan lain
- Penambahbaikan kecil pada kandungan sedia ada
- Penjelasan dan penambahbaikan kecil

## Maklum Balas dan Cadangan Komuniti

Kami amat menggalakkan maklum balas komuniti untuk menambah baik sumber pembelajaran ini:

### Cara Memberikan Maklum Balas
- **Isu GitHub**: Laporkan masalah atau cadangkan penambahbaikan (Isu khusus AI dialu-alukan)
- **Perbincangan Discord**: Kongsi idea dan berinteraksi dengan komuniti Microsoft Foundry
- **Permintaan Tarik**: Sumbangkan penambahbaikan secara langsung pada kandungan, terutamanya templat dan panduan AI
- **Discord Microsoft Foundry**: Sertai #saluran Azure untuk perbincangan AZD + AI
- **Forum Komuniti**: Sertai perbincangan pembangun Azure yang lebih luas

### Kategori Maklum Balas
- **Ketepatan Kandungan AI**: Pembetulan maklumat penyepaduan dan penggunaan perkhidmatan AI
- **Pengalaman Pembelajaran**: Cadangan untuk menambah baik aliran pembelajaran pembangun AI
- **Kandungan AI yang Tiada**: Permintaan untuk templat, corak atau contoh AI tambahan
- **Kebolehcapaian**: Penambahbaikan untuk pelbagai keperluan pembelajaran
- **Penyepaduan Alat AI**: Cadangan untuk penyepaduan aliran kerja pembangunan AI yang lebih baik
- **Corak AI Pengeluaran**: Permintaan corak penggunaan AI perusahaan

### Komitmen Respons
- **Respons Isu**: Dalam tempoh 48 jam untuk masalah yang dilaporkan
- **Permintaan Ciri**: Penilaian dalam tempoh satu minggu
- **Sumbangan Komuniti**: Semakan dalam tempoh satu minggu
- **Isu Keselamatan**: Keutamaan segera dengan respons dipercepat

## Jadual Penyelenggaraan

### Kemas Kini Berkala
- **Semakan Bulanan**: Ketepatan kandungan dan pengesahan pautan
- **Kemas Kini Suku Tahunan**: Penambahan dan penambahbaikan kandungan utama
- **Semakan Setiap Enam Bulan**: Penyusunan semula dan penambahbaikan menyeluruh
- **Keluaran Tahunan**: Kemas kini versi utama dengan penambahbaikan ketara

### Pemantauan dan Jaminan Kualiti
- **Pengujian Automatik**: Pengesahan berkala contoh kod dan pautan
- **Penyepaduan Maklum Balas Komuniti**: Penggabungan cadangan pengguna secara berkala
- **Kemas Kini Teknologi**: Penjajaran dengan perkhidmatan Azure dan keluaran azd terkini
- **Audit Kebolehcapaian**: Semakan berkala terhadap prinsip reka bentuk inklusif

## Dasar Sokongan Versi

### Sokongan Versi Semasa
- **Versi Utama Terkini**: Sokongan penuh dengan kemas kini berkala
- **Versi Utama Sebelumnya**: Kemas kini keselamatan dan pembetulan kritikal selama 12 bulan
- **Versi Legasi**: Sokongan komuniti sahaja, tiada kemas kini rasmi

### Panduan Migrasi
Apabila versi utama dikeluarkan, kami menyediakan:
- **Panduan Migrasi**: Arahan peralihan langkah demi langkah
- **Nota Keserasian**: Butiran tentang perubahan yang memecahkan keserasian
- **Sokongan Alat**: Skrip atau utiliti untuk membantu migrasi
- **Sokongan Komuniti**: Forum khusus untuk soalan migrasi

---

**Navigasi**
- **Pelajaran Sebelumnya**: [Panduan Pembelajaran](resources/study-guide.md)
- **Pelajaran Seterusnya**: Kembali ke [README Utama](README.md)

**Ikuti Kemas Kini**: Ikuti repositori ini untuk menerima pemberitahuan tentang keluaran baharu dan kemas kini penting pada bahan pembelajaran.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->