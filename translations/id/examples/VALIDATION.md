# Catatan validasi sampel

Tanggal peninjauan: **10 Desember 2026**. Catatan ini membedakan aplikasi lokal yang dapat dieksekusi
dari kerangka infrastruktur, fragmen pelajaran ilustratif, dan
proyek eksternal. Build atau pengujian tiruan yang berhasil tidak membuktikan bahwa aplikasi telah diterapkan.

## Rencana dan baseline rilis

1. Periksa metadata rilis publik dan siklus hidup runtime yang didukung/model.
2. Perbarui empat aplikasi lokal dan infrastruktur retail bila diperlukan.
3. Jalankan pengujian aplikasi terfokus, build kontainer, validasi infrastruktur,
   pemeriksaan tautan berbahasa Inggris, dan build workshop yang ketat.
4. Lakukan pengujian Azure terisolasi jika autentikasi, kuota regional, dan akses jaringan
   memungkinkan; catat hambatan secara eksplisit.
5. Tinjau diff untuk memastikan tidak ada kredensial sebelum mengirim pull request.

Rilis azd stabil saat ini adalah
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
Kontainer dev menetapkan versi CLI inti ini; `azd:0` tag fiturnya adalah
versi terpisah. Versi inti minimum bundel Foundry, **1.37.0**, tetap
merupakan batas minimum, bukan klaim bahwa ini adalah rilis terbaru.

Rilis 1.40.2 mempertahankan tanda kutip, garis miring terbalik, dan baris baru selama substitusi lingkungan Bicep/Terraform
Jalankan ulang `azd pipeline config` untuk pipeline yang sudah ada
dan tinjau penanganan variabel yang dihasilkan ulang. Dukungan penyedia ekstensi di
`azd infra generate` berstatus **pratinjau**, dan bukan persyaratan untuk sampel ini.

| Dependensi | Rilis saat ini yang diperiksa | Sumber hulu |
|---|---|---|
| Python | 3.15.3 pada image aplikasi yang diuji | [Unduhan Python](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Rilis Node.js](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Microsoft OpenTelemetry distro | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

Metadata registri bukan bukti bahwa instalasi berhasil. Instalasi dependensi pertama menggunakan
indeks yang tidak memiliki versi OpenAI terbaru. PyPI publik mencantumkan 3.66.0, tetapi roda paketnya
mengalami masalah/saat titik akhir unduh metadata gagal melakukan TLS handshake dari host validasi.
Rilis yang sama **tag rilis GitHub resmi 3.66.0** berhasil diinstal dan lolos
`pip check`, enam regresi tiruan, dan inferensi langsung. Tidak ada pemeriksaan sertifikat yang
dinonaktifkan. Jalur instalasi PyPI standar tetap bergantung pada akses jaringan Anda
ke CDN paket.

## Matriks aplikasi dan infrastruktur

| Sampel | Cakupan | Status validasi |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | Aplikasi CRUD dalam memori | Image Python 3.15 AMD64, regresi CRUD terfokus, HTTP CRUD lokal dan terpasang nyata, konsistensi dependensi, Bicep, pratinjau azd, dan penerapan Azure lengkap berhasil |
| [Microservices](../../../examples/container-app/microservices) | Gateway dan API produk hanya-baca | Image Node 26/dan Python 3.15, regresi terfokus, HTTP nyata/pemulihan kegagalan, pratinjau Azure Bicep/penerapan, ingest permintaan server aktual, dan tiga operasi berkorelasi lintas layanan berhasil |
| [Database](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 regresi kontainer, ODBC 18 native, Gunicorn non-root, skema Bicep/pratinjau Azure dan penerapan West US 3 berhasil. Dua proses bootstrap, verifikasi koneksi baru terhadap lima produk persisten dan identitas SQL yang benar, serta pembacaan HTTP dengan managed identity yang sesungguhnya berhasil |
| [Chat](../../../examples/azure-openai-chat) | CLI lokal, proyek Foundry tanpa kata sandi/model | Enam regresi, konsistensi dependensi, Bicep, validasi templat Azure, pratinjau azd 1.40.2/paket/penyediaan, inferensi langsung, dan riwayat percakapan berhasil |
| [Retail](../../../examples/retail-multiagent-arm-template) | Placeholder infrastruktur dan hello-world | Penerapan standar/satu wilayah di West US 3 dan kedua pemeriksaan HTTP placeholder berhasil. Tindak lanjut: 11 regresi privasi/respons model/dan inventaris nyata/inferensi embedding berhasil; penyediaan multiwilayah lengkap masih terhambat seperti dijelaskan di bawah |

Default chat `gpt-6.1-sol` (`2026-09-29`) dan default inventaris retail
`gpt-5.4-mini` (`2026-03-17`) tercantum sebagai `GenerallyAvailable` dalam katalog East US 2. Embedding retail menggunakan
versi `text-embedding-3-small` bukan model embedding Ada `1`lama
. Ini adalah pengamatan bertanggal, bukan jaminan ketersediaan
di setiap wilayah atau langganan. Periksa setiap wilayah secara terpisah dan kecualikan
versi yang sudah tidak digunakan/sebelum penyediaan.

Akun Foundry khusus yang baru/proyek/model berhasil disediakan. Inferensi v1 aktual tanpa kata sandi mengembalikan kata yang diminta dengan 31 token yang dilaporkan;
permintaan kedua menggunakan konteks percakapan sebelumnya dengan benar. Akun tersebut melaporkan
. Tidak ada kunci API yang diambil atau disimpan.
`disableLocalAuth: true`Pengujian retail menunjukkan mengapa validasi ARM dan kuota model yang berhasil

bukan merupakan reservasi kapasitas: Search East US 2 mengembalikan
Operasi yang gagal diperiksa. Dengan persetujuan eksplisit pengguna, pengujian terpisah standar `InsufficientResourcesAvailable`.
satu wilayah di West US 3
kemudian berhasil disediakan. Titik akhir placeholder kedua pengujian/diperiksa, dan sumber daya Search dari percobaan ulang lengkap
melaporkan penyediaan tingkat standar yang berhasil. Pengujian awal tersebut tidak
memvalidasi penyediaan multiwilayah, inventaris
inferensi embedding, atau aplikasi/agen yang berfungsi. Tindak lanjut di bawah menambahkan pemanggilan inventaris dan embedding aktual
tetapi tidak mengklaim bahwa aplikasi agen berfungsi.
Gerbang model default lengkap juga menemukan cacat konfigurasi yang nyata: model inventaris saat ini

tidak tersedia di West US 2, dan SKU embedding regional yang dipilih
tidak tersedia di France Central. Default kini menggunakan West US 3 untuk inventaris dan
untuk embedding. Pemeriksaan versi model default
`GlobalStandard` keempat/SKU dan kuota agregat/berhasil di ketiga wilayah yang dikonfigurasi. Pemrosesan global tidak
berarti data berada di wilayah akun.
Pembaruan telemetri mengubah perilaku, bukan sekadar meningkatkan dependensi: SDK harus dimulai

sebelum mengimpor framework web. Graf dependensi transitif OpenTelemetry Node
juga memerlukan override API
eksporter kompatibel yang terdokumentasi; mencampur/generasi penyedia secara sembarangan menghasilkan tracing no-op. Regresi span SDK nyata kini mencakup
hal ini, dan image Azure yang dibangun ulang mengeluarkan span server dari kedua layanan dengan ID
operasi bersama. Sampel Flask sederhana tetap hanya mengeluarkan output ke stdout; sumber daya Insights
tidak otomatis menginstrumentasikan aplikasi tersebut.
Pengujian cloud SQL menemukan dua cacat yang tidak terungkap oleh pembacaan tiruan. Pengguna

database harus dipetakan ke
ID klien **managed identity dan koneksi ODBC**, harus memiliki satu transaksi dengan commit eksplisit. Transaksi bertingkat sebelumnya
mencatat keberhasilan tanpa menyimpan skema,
`BEGIN TRANSACTION` baris seed, atau pengguna. Regresi stateful kini mencakup commit dan rollback.
Image yang dibangun ulang menyelesaikan bootstrap dua kali; koneksi administrator baru
kemudian memverifikasi tepat lima baris persisten dan pengguna SQL dengan ID klien. Aplikasi
yang diterapkan mengembalikan respons health yang diharapkan melalui managed identity, lima
produk dengan kolom dan harga JSON yang tepat, detail produk yang sesuai, dan
404 produk tidak ditemukan yang benar. Autentikasi SQL khusus Entra diaktifkan dan
autentikasi administrator registri dinonaktifkan.
Wilayah SQL pertama mengembalikan

; percobaan ulang West US 3 yang disetujui secara eksplisit `ProvisioningDisabled`berhasil. Alamat proksi HTTPS host validasi juga
berbeda dari alamat koneksi SQL-nya. Hanya alamat klien persis yang diamati SQL
yang diizinkan untuk bootstrap; tidak ada token, alamat, atau kesalahan koneksi mentah
yang dipublikasikan.
Sumber daya Foundry khusus dipertahankan atas permintaan pengguna dan dapat

terus menimbulkan biaya. Pembersihan enam grup sumber daya pengujian lainnya
telah diotorisasi dan diajukan. Keenam grup sementara asli kini dipastikan
tidak ada, termasuk grup microservices yang sebelumnya masih tertunda. Sumber daya retail tindak lanjut
awalnya dipertahankan untuk ditinjau; pembersihannya yang disetujui secara terpisah
kini selesai dan ketiadaan grup tersebut telah diverifikasi. Grup cadangan
yang tidak digunakan juga dipastikan tidak ada. Sumber daya Foundry chat khusus
tetap dipertahankan. Tidak ada grup sumber daya lain yang menjadi sasaran.
Cakupan tindak lanjut dan rencana penerapan yang aman

## Tindak lanjut menggunakan teks pengujian yang dihasilkan dan sumber publik bersih, bukan data aplikasi

pribadi. Bukti publik mencakup versi paket, ID commit publik,
pemeriksaan dan hasil; bukti tersebut tidak mencakup kredensial, titik akhir privat, pengenal akun dan
sumber daya, dump lingkungan mentah, teks model, atau nilai vektor.
Build dan pengujian lokal terpisah dari penerapan cloud. Lima rencana penerapan

eksternal di bawah ini
tidak dijalankan atau disetujui untuk penyediaan **masing-masing**; memerlukan pemeriksaan baru atas ketersediaan layanan, kuota, izin, dan privasi.
Pemanggilan inventaris retail dan embedding aktual

### Percobaan multiwilayah yang terisolasi membuat penerapan inventaris di West US 3

dan penerapan embedding di France Central. Model inventaris menjawab dengan benar
pertanyaan SKU produk rekaan
dengan respons yang selesai dan penggunaan token/positif. Model embedding mengembalikan dua vektor yang diindeks secara unik, bernilai hingga, dan bukan nol
dengan
1.536 dimensi **serta penggunaan positif. Kedua pemanggilan menggunakan**, token Entra berumur pendek di memori proses; tidak ada kunci API yang diambil.
Kerangka standar East US 2 tetap mengalami kegagalan kapasitas Search setelah

validasi ARM berhasil dan pratinjau yang hanya membuat sumber daya. Fallback
West US 3 yang disetujui secara eksplisit kemudian terhambat oleh pembatasan penyediaan di sisi layanan;
fallback tersebut tidak membuat grup. Upaya penyediaan lebih lanjut dihentikan. Azure
Support harus menyelesaikan pembatasan tersebut; mengganti identitas, wilayah, atau API
bukan solusi.
Atas permintaan pengguna, kedua orkestrasi ARM asli dibatalkan dan

pembatalannya dikonfirmasi
. Sumber daya tindak lanjut yang sudah selesai awalnya dipertahankan `Canceled`untuk ditinjau. Pengguna kemudian menyetujui penghapusan hanya grup validasi retail yang tersisa
dan secara eksplisit mempertahankan grup Foundry chat khusus.
Penghapusan retail selesai dan pemeriksaan keberadaan eksplisit berikutnya memastikan
grup tersebut tidak ada. Grup Foundry yang dipertahankan masih ada; keenam grup sementara asli
dan grup fallback yang tidak digunakan juga telah diperiksa dan tidak ada.
Pemeriksaan akhir hanya-baca: penghapusan tidak diajukan ulang, item yang dihapus sementara
tidak dihapus permanen, dan tidak ada penyediaan tambahan yang dicoba. Sumber daya Foundry yang dipertahankan
masih dapat menimbulkan biaya; catatan penagihan untuk sumber daya yang dihapus dapat terlambat diperbarui.
Pembuatan akun penilai utama baru

dan kerangka multiwilayah lengkap/belum
**tersertifikasi**. Penerapan Foundry chat yang dipertahankan tidak menjadi sasaran.

Pemeriksa smoke [sintetis yang dapat digunakan kembali](../../../examples/retail-multiagent-arm-template/verify_inference.py)
memerlukan keempat penerapan dan gagal jika ada yang hilang. Pemeriksaan respons,
bentuk embedding, tujuan HTTPS, penolakan pengalihan, dan penyamaran kesalahan
dicakup oleh rangkaian pengujian retail. Respons HTTP yang berhasil tanpa teks yang diharapkan dan lengkap,
penggunaan positif, atau bentuk vektor yang diwajibkan bukanlah kelulusan.

### Build image kontainer dev lengkap

Image fitur lengkap berhasil dibangun di **Python 3.15 Bookworm**. Percobaan
Trixie mengungkap dua cacat penyiapan: fitur Docker memerlukan pemilihan
Docker CE (`moby: false`), dan paket Azure CLI dari distro tersebut memiliki impor
yang rusak `monitor` serta `rdbms` masalah impor. Bookworm memasang Azure CLI Microsoft
dengan lingkungan Python-nya sendiri; CLI dan aplikasi tidak perlu
menggunakan versi interpreter yang sama. Instalasi paket Node opsional juga
disesuaikan untuk menghindari jalur registri npm yang gagal tanpa perlu.

Image yang selesai dibangun
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
melaporkan Python aplikasi **3.15.2**, Azure CLI **2.94.1**, dan Python yang
dikemas bersama CLI **3.14.10**. Patch Python image kontainer dev berbeda dari image aplikasi 3.15.3
yang diuji secara terpisah; tag versi minor yang sama
tidak berarti rilis patch-nya identik.

Perintah post-create **default tetap gagal karena TLS handshake ke host file PyPI publik di jaringan validasi ini
Dengan mirror publik yang dipilih secara eksplisit dan sertifikatnya diverifikasi,**. post-create dan kompilasi workshop ketat
berhasil. Dalam proses tersebut,
, bantuan MySQL dan kompilasi Bicep aktual `az monitor --help`juga berhasil. Mirror tersebut bersifat opsional, bukan bawaan konfigurasi default; lihat
panduan kontainer dev
Tidak ada verifikasi sertifikat yang dinonaktifkan. [Build menggunakan checkout publik yang diekspor tanpa Git](../docs/chapter-01-foundation/dev-containers.md).
status cloud, profil pengguna,

agen SSH, autentikasi registri, file lingkungan privat, atau soket Docker host yang dipasang. Tidak ada kontainer dengan hak istimewa yang dijalankan. Instalasi fitur Docker/dan perangkat klien tercakup; perilaku daemon Docker-in-Docker dengan hak istimewa dan
startup interaktif VS Code
Codespaces
tidak
disertifikasi oleh pemeriksaan ini./Pin sumber eksternal dan cakupan validasi **Tindak lanjut eksternal menggunakan commit publik persis berikut, bukan cabang yang terus berubah.** Build menggunakan checkout publik yang diekspor tanpa Git

### status cloud, profil pengguna,

Agen sumber eksternal dan cakupan validasi.
Penyebutnya adalah **20 unit aplikasi yang dapat diterapkan**: yang dideklarasikan secara terpisah
layanan dihitung terpisah, sedangkan image gabungan API/dan frontend dihitung satu kali.
Kompilasi sumber, pembuatan image kontainer, uji asap HTTP lokal, dan
deployment Azure merupakan tingkat bukti yang berbeda; tidak satu pun menggantikan tingkat berikutnya.

| Repositori eksternal | Diarsipkan | Unit | Commit publik yang dipatok |
|---|---|---:|---|
| todo-nodejs-mongo | Ya | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | Ya | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | Ya | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | Ya | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | Tidak | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | Tidak | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | Tidak | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | Tidak | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | Ya | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | Tidak | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

Sumber yang diarsipkan tetap menjadi referensi historis, terlepas dari berhasil atau tidaknya
build. Kelima rencana di bawah ini hanya berlaku untuk referensi yang masih dipelihara dan tidak
memberi wewenang untuk menjalankan layanan cloud atau mengubah kode upstream-nya.

**Sebelas dari 20 pemeriksaan tingkat unit telah selesai:** empat image kontainer, dua API C# API
kompilasi rilis, dan build lima modul Java/pengujian (tujuh pengujian lulus).
Hanya image Go yang menggunakan jalur paket default; tiga image sukses lainnya
menggunakan mirror Python publik secara eksplisit. Kedua API C# memerlukan endpoint
NuGet v2 resmi alternatif. Ini bukan sebelas kelulusan aplikasi menyeluruh
atau deployment Azure. Hasil Search mencakup image backend-nya, bukan
pengemasan frontend atau hook deployment.

Sembilan unit **lainnya tidak berhasil diselesaikan**. Unduhan Python default gagal karena TLS file publik
npm tetap mengalami kesalahan instalasi internal atau kegagalan TLS
dengan verifikasi sertifikat diaktifkan dan TLS 1.2 dipilih. Kode keluar npm
yang bernilai nol tidak dianggap berhasil ketika alat build yang diwajibkan tidak tersedia.
API todo Python yang diarsipkan juga memiliki masalah dependensi pengujian tersendiri:
requirements yang dideklarasikannya tidak mencantumkan `httpx`, sehingga pengumpulan pengujian gagal sebelum pengujian atau
tindakan database apa pun dilakukan.

### Bukti build eksternal tingkat unit

Jalur sumber di bawah ini relatif terhadap repositori publik yang dipatok. Perintah bahasa
dijalankan di dalam kontainer Linux sementara, dalam direktori yang tercantum;
perintah Java dijalankan dari root repositori. Baris image merujuk pada
`docker build -f Dockerfile .` dari konteks publik yang tercantum, menggunakan konfigurasi klien Docker tanpa autentikasi
kosong dan tanpa memasang socket-nya ke dalam kontainer. Kode aplikasi upstream tidak diubah. Salinan Dockerfile Python hanya
menggunakan penyesuaian transportasi paket.
Hanya dilakukan penyesuaian transportasi paket.
Versi SDK/dasar/runtime yang dideklarasikan oleh sumber eksternal diuji, bukan
dimodernisasi atau disertifikasi terhadap baseline rilis lokal terkini untuk pelatihan ini.

| Unit | Jalur sumber | Perintah dan hasil |
|---|---|---|
| Web todo Node | `src/web` | `npm ci --include=dev`: kode keluar 0 dengan kesalahan internal npm exit-handler; `npm run build`: kode keluar 127, tidak tersedia `tsc` |
| API todo Node | `src/api` | Hasil instalasi sama; `npm run build`: kode keluar 127, prebuild tidak tersedia `eslint` |
| C# API SQL | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` dan `dotnet build Todo.Api.csproj -c Release --no-restore`: keduanya berkode keluar 0, dua peringatan nullable |
| Web C# SQL | `src/web` | `npm ci --include=dev`: kode keluar 0 dengan kesalahan internal; `npm run build`: kode keluar 127, tidak tersedia `tsc` |
| C# API Function | `src/api` | Pemulihan dengan konfigurasi eksplisit yang sama: kode keluar 0; `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: kode keluar 0, termasuk pemulihan WorkerExtensions yang dihasilkan |
| Web C# Function | `src/web` | `npm ci --include=dev`: kode keluar 0 dengan kesalahan internal; `npm run build`: kode keluar 127, tidak tersedia `tsc` |
| API todo Python | `src/api` | Build Docker default: kegagalan TLS PyPI. Build `pip install -r requirements.txt -r requirements-test.txt`dengan mirror: kode keluar 0; `pytest -s -q tests`: kode keluar 4 saat impor, tidak tersedia `httpx`. Tidak ada build image sukses dengan mirror |
| Web todo Python | `src/web` | `npm ci --include=dev`: kode keluar 0 dengan kesalahan internal; `npm run build`: kode keluar 127, tidak tersedia `tsc` |
| Node Store | `node-service` | Build Dockerfile: kode keluar 1 pada `npm install`; tidak ada image |
| Python Store | `python-service` | Build salinan Dockerfile dengan mirror: kode keluar 0 |
| Go Store | `go-service` | Build Dockerfile default: kode keluar 0; lokal terisolasi jaringan `GET /inventory?id=smoke` menghasilkan respons standar yang diharapkan |
| Image gabungan AI Chat | `src` | Salinan Dockerfile dengan mirror: kode keluar 1 pada penyiapan APT NodeSource/setelah dependensi Python. Bootstrap pnpm terpisah gagal karena TLS ketat; build frontend tidak tercapai |
| Image gabungan AI Agents | `src` | Tahap build image dan kegagalan bootstrap pnpm sama; build frontend tidak tercapai |
| Image backend Search | `app/backend` | Build salinan Dockerfile dengan mirror: kode keluar 0; frontend, pengujian, hook, dan uji asap cloud tidak dijalankan |
| Image API Contoso Chat | `src/api` | Build salinan Dockerfile dengan mirror: kode keluar 0; tidak ada evaluasi inferensi/evaluasi |
| Gateway API Java | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: kode keluar 0, empat pengujian |
| Pelanggan Java | `src/spring-petclinic-customers-service` | Perintah Maven yang sama dengan `-pl spring-petclinic-customers-service`: kode keluar 0, satu pengujian |
| Dokter hewan Java | `src/spring-petclinic-vets-service` | Perintah Maven yang sama dengan `-pl spring-petclinic-vets-service`: kode keluar 0, satu pengujian |
| Kunjungan Java | `src/spring-petclinic-visits-service` | Perintah Maven yang sama dengan `-pl spring-petclinic-visits-service`: kode keluar 0, satu pengujian |
| Agen chat Java | `src/spring-petclinic-chat-agent` | Perintah Maven yang sama dengan `-pl spring-petclinic-chat-agent`: kode keluar 0; tidak ada pengujian yang dilaporkan atau model yang dipanggil |

Kelima frontend todo/API yang gagal dikompilasi oleh npm menggunakan
`npm ci --include=dev` dengan `NODE_OPTIONS=--tls-max-v1.2` dan SSL ketat tetap
diaktifkan. Upaya `npm install -g pnpm@10.6.0` bersama untuk dua quickstart AI
keluar dengan kode 1 akibat peringatan handshake TLS. Pemeriksaan sintaks dan instalasi dependensi yang selesai tidak dihitung sebagai build aplikasi yang sukses.
Instalasi dependensi yang selesai bukan build aplikasi yang sukses.

Sumber Python alternatif adalah
`https://pypi.tuna.tsinghua.edu.cn/simple`, dipilih secara eksplisit dengan
`--index-url` di ruang kerja build yang bersih, bukan sebagai pengaturan host permanen.
Verifikasi sertifikat tetap diaktifkan. Mirror publik merupakan keputusan kepercayaan terhadap sumber paket yang terpisah, bukan cara untuk mengirim dependensi privat atau
data aplikasi; gunakan sumber yang disetujui organisasi untuk pekerjaan Anda sendiri.
Gunakan sumber yang disetujui organisasi untuk pekerjaan Anda sendiri.

Kedua build C# menggunakan kontainer .NET 8 SDK dan sumber paket sementara `/workspace/NuGet.Config`
yang daftar sumber paketnya hanya berisi `https://www.nuget.org/api/v2/`.
Build Function juga meneruskan sumber tersebut secara eksplisit untuk pemulihan WorkerExtensions yang dihasilkan. Pengaturan sementara ini tidak dikomit ke upstream.
Pengaturan sementara ini tidak dikomit ke upstream.
Kompilasi sumber yang diarsipkan dengan sukses bukan dukungan terhadap penggunaan runtime-nya.

Tidak ada hook AZD eksternal, deployment cloud, pemanggilan model, mutasi database bersama
atau pengujian runtime dengan hak istimewa yang dijalankan. Kompilasi Java/dan pengujian tidak mengesahkan image kontainer
atau layanannya. Uji asap HTTP Go adalah satu-satunya uji asap runtime layanan eksternal
di sini; pemeriksaan sukses lainnya hanya berupa build/dan pengujian.

### Rencana deployment eksternal: Container Apps Store API

Gunakan grup khusus baru di region yang disetujui secara terpisah. Baseline memerlukan
registry privat, satu lingkungan Container Apps, tiga layanan, Log Analytics,
Application Insights, Cosmos DB, database pesanan, satu/kontainer database, dan state Dapr.
Kontainer Cosmos memiliki batas maksimum autoscale 4.000 RU/s. Nonaktifkan API opsional
Management untuk pengujian pertama, alih-alih menerima default Bicep-nya.

Sebelum provisi, atasi parameter nama pengguna/dan kata sandi registry upstream
serta komponen state berbasis kunci Cosmos. Utamakan pull registry dengan identitas terkelola yang cakupannya dibatasi dan akses state Dapr berbasis Entra yang didukung. Jangan menulis kredensial ke
file parameter atau diam-diam mengubah template eksternal lalu menyebutnya tervalidasi.
Jangan mengubah template eksternal secara diam-diam dan menyebutnya tervalidasi.
Rencana ini memerlukan konfigurasi tanpa kata sandi yang ditinjau secara terpisah sebelum disetujui.
Kemudian build/dan push ketiga image, validasi template yang telah ditinjau beserta pratinjaunya,
lakukan deployment, dan uji `/`, `/inventory?id=smoke`, serta tulis pesanan sintetis yang secara eksplisit
telah disetujui/lalu baca kembali. Pertahankan semua sumber daya sampai ditinjau; hapus hanya
grup khusus yang tepat setelah persetujuan pembersihan terpisah.

### Rencana deployment eksternal: quickstart AI Chat

Gunakan grup baru dan proyek AI, bukan proyek pelatihan yang masih dipertahankan. Baseline upstream
mencakup akun AI/dan proyek, deployment chat, Storage, registry,
pemantauan, lingkungan Container Apps,/aplikasi, identitas beban kerja, dan pemberian peran.
Search bersifat opsional dan dinonaktifkan secara default. Periksa/versi/dan kapasitas model
dalam katalog regional terkini, jangan berasumsi bahwa nilai default-nya masih sesuai.
Jangan berasumsi bahwa nilai default-nya masih sesuai.

Tinjau skrip `preup` validasi lingkungan dan `postdeploy` sebelum dijalankan
`azd up`. Konfirmasikan region, kuota model, izin penetapan peran, dan akses beban kerja tanpa kunci; tetap nonaktifkan perekaman konten GenAI. Setelah validasi template,
pratinjau, dan persetujuan deployment yang eksplisit, uji root UI dan sebuah
pratinjau/serta persetujuan deployment eksplisit, uji root UI dan permintaan
sintetis `/chat` dengan output yang lengkap. Pertahankan sumber daya baru sampai
ditinjau; pembersihan memerlukan persetujuan untuk grup yang tepat, termasuk perilaku soft-delete.

### Rencana deployment eksternal: quickstart AI Agents

Gunakan grup baru lainnya dan/proyek di region yang diizinkan oleh Bicep yang dipatok
(`eastus`, `eastus2`, `swedencentral`, `westus`, atau `westus3`), dengan mempertimbangkan ketersediaan saat ini
agen/dan akun AI/beserta proyek dan modelnya,
Storage, registry, pemantauan, satu lingkungan Container Apps,/aplikasi, identitas beban kerja,
serta pemberian peran. Search opsional dan embeddings dinonaktifkan secara default.
Pengaturan model fallback pada file parameter dan Bicep berbeda; selesaikan perbedaannya secara eksplisit.

Tinjau semua hook AZD, nonaktifkan pelacakan isi pesan, validasi model yang dipilih
model/versi/SKU/dan kapasitas, lalu siapkan pratinjau yang hanya membuat sumber daya sebelum persetujuan.
Kemudian lakukan provisi/dan deployment dengan alur `azd up` yang telah ditinjau, uji `/`, dan jalankan
endpoint sampel `/agent` dengan input sintetis. Evaluasi agen atau alur kerja
red-team merupakan operasi terpisah yang dikenai biaya, bukan pemeriksaan asap otomatis.
Pertahankan sumber daya dan status pengujian sintetis sampai ditinjau; pembersihan
memerlukan otorisasi terpisah untuk grup yang tepat.

### Rencana deployment eksternal: demo Search + OpenAI

Pertama, tentukan target hosting: default Bicep yang dipatok menggunakan App Service dengan
paket B1, meskipun README menyebut Container Apps. Rencana awal mencakup satu
paket B1 baru,/Web App, Search Basic, deployment chat OpenAI,/deployment embedding, Storage, dan
pemantauan. Biarkan Speech opsional, riwayat Cosmos, evaluasi, dan penyerapan cloud tetap
nonaktif. Pilih secara eksplisit nama model, versi, nama deployment, SKU, dan
kapasitas terkini; substitusi lingkungannya bukan default deployment yang tervalidasi.

Tinjau hook AZD dan perilaku pengindeksan, gunakan hanya dokumen yang dihasilkan, dan konfirmasikan
peran Entra untuk akses aplikasi ke Search,/OpenAI,/dan Storage. Setelah pemeriksaan region,
validasi,/pratinjau, dan persetujuan deployment, jalankan alur `azd up`yang telah ditinjau, verifikasi
`/`, dan periksa respons sintetis `/chat` dengan sitasi yang diharapkan. Jangan pernah menaruh
dokumen privat di direktori data awal. Search dapat menimbulkan biaya bahkan
setelah deployment terhenti. Pertahankan grup khusus untuk ditinjau dan
minta persetujuan pembersihan dengan cakupan tepat di kemudian hari.

### Rencana deployment eksternal: Java di Container Apps

Gunakan grup khusus baru di region yang diizinkan upstream. Baseline mencakup
registry, identitas, subnet VNet,/lingkungan Container Apps, tiga komponen Java terkelola,
lima layanan aplikasi, database MySQL Flexible Server,/pemantauan, dan OpenAI.
Default database adalah Burstable B1ms, 20 GB, pencadangan tujuh hari, dan tanpa HA.
Tinjau default embedding lama dan image bertanggal berdasarkan siklus hidup
serta dukungan image terkini sebelum memilih konfigurasi deployment.

Selesaikan ketidakcocokan kedua terlebih dahulu: parameter memilih image MCR prabuat yang bertanggal, sedangkan
menjelaskan build dari sumber dan `azure.yaml` alur kerja kustomnya `up` hanya melakukan provisi. Pilih secara eksplisit image prabuat atau image yang dibangun dari sumber; tidak satu pun
jalur disertifikasi oleh build Maven. Selesaikan juga bootstrap kata sandi administrator
sebelum persetujuan.
serta aturan firewall database Azure-services yang cakupannya luas sebelum persetujuan.
Utamakan akses bootstrap database tanpa kata sandi/jika didukung; tidak ada file kata sandi
atau baris perintah yang memuat rahasia yang diizinkan oleh rencana ini. Setelah
keputusan tersebut, tinjau hook, validasi/pratinjau, deploy jalur image yang dipilih, dan
uji gateway serta rute Petclinic hanya-baca. Panggilan agen obrolan sintetis merupakan
pemeriksaan model yang terpisah. Simpan semuanya untuk ditinjau; pembersihan nanti harus
dibatasi pada grup yang secara khusus diizinkan, bukan sumber daya eksternal yang digunakan ulang.

## Dokumentasi dan batas cakupan

Suite unit link-checker yang ada lulus, dan build workshop MkDocs yang ketat
lulus setelah dipulihkan `requirements-dev.txt` dalam lingkungan terisolasi.
Pemeriksaan akhir bahasa Inggris secara offline melaporkan **67 file, 725 tautan lokal, tanpa kegagalan**;
272 URL eksternal diinventarisasi, bukan diambil.

Bab-bab berbahasa Inggris memuat fragmen Bicep parsial/YAML/integrasi Python, perintah manual,
dan templat eksternal yang dikelola secara independen. Semua itu **tidak semuanya
merupakan aplikasi mandiri yang dapat dijalankan**. Jangan jalankan setiap blok berpagar sebagai skrip
atau menyatakan bahwa proyek eksternal telah diverifikasi oleh pengujian lokal ini. Tinjauan bertanggal pada
November tetap menjadi bukti historis, bukan pengujian Desember yang baru dijalankan.

Inventaris blok berpagar dari audit awal untuk README root, bab-bab berbahasa Inggris,
sumber daya, dan workshop menemukan **42 blok Python**, semuanya dapat di-parse oleh Python 3.13
`ast.parse`. Ini hanya memeriksa
sintaks, bukan impor, kompatibilitas layanan, kode aplikasi di sekitarnya yang hilang,
atau kredensial maupun perilaku saat runtime. Inventaris yang sama mencakup 105 fragmen Bicep,
59 blok YAML, dan 474 blok Bash biasa; semuanya tidak dijalankan secara massal.
Skrip setup Bash/skrip retail dan skrip setup PowerShell lulus pemeriksaan sintaks.
Audit awal tidak membangun image dev-container/fitur secara menyeluruh;
hasil tindak lanjut membedakan build image dari alat yang berfungsi dan eksekusi
setelah pembuatan.

File yang dihasilkan `translations/` serta `translated_images/` tidak diedit.
Kredensial aktif, dump lingkungan, pengenal akun, atau string koneksi
tidak boleh dicantumkan dalam catatan validasi ini.

Kesepuluh repositori eksternal yang ditautkan oleh indeks contoh dapat diakses. Lima di antaranya
diarsipkan: empat `todo-*` tautan dan `contoso-chat`. Kini secara eksplisit ditandai sebagai
referensi historis; panduan mulai cepat root menggunakan API Flask lokal yang terpelihara.
Bukti build yang dipatok di atas tidak membuktikan bahwa lima aplikasi eksternal yang terpelihara
di-deploy atau berjalan secara end-to-end.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->