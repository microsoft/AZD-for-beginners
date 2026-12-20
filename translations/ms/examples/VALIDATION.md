# Rekod pengesahan sampel

Tarikh semakan: **10 Disember 2026**. Rekod ini membezakan aplikasi setempat yang boleh dilaksanakan
daripada rangka infrastruktur, cebisan pelajaran ilustrasi dan
projek luaran. Binaan yang berjaya atau ujian olok-olok tidak membuktikan bahawa penggunaan telah dilakukan.

## Pelan dan garis dasar keluaran

1. Semak metadata keluaran awam dan kitar hayat/model masa jalan yang disokong.
2. Kemas kini empat aplikasi setempat dan infrastruktur runcit jika perlu.
3. Jalankan ujian aplikasi berfokus, binaan bekas, pengesahan infrastruktur,
   semakan pautan bahasa Inggeris dan binaan bengkel ketat.
4. Laksanakan ujian Azure secara berasingan jika pengesahan, kuota rantau dan akses
   rangkaian mengizinkan; catat halangan dengan jelas.
5. Semak perbezaan sebelum menghantar permintaan tarik untuk memastikan tiada kelayakan yang disertakan.

Keluaran azd stabil semasa ialah
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
Bekas pembangunan menetapkan versi teras CLI ini; `azd:0` tag cirinya ialah
versi berasingan. Versi teras minimum bagi himpunan Foundry, **1.37.0**, kekal
sebagai versi minimum, bukannya dakwaan bahawa ini keluaran terkini.

Keluaran 1.40.2 mengekalkan tanda petik, garis sendeng terbalik dan baris baharu semasa penggantian persekitaran Bicep/Terraform
Jalankan semula `azd pipeline config` untuk saluran paip sedia ada
dan semak pengendalian pemboleh ubah yang dijana semula. Sokongan penyedia sambungan dalam
`azd infra generate` ialah **pratonton**, dan bukan keperluan bagi sampel ini.

| Kebergantungan | Keluaran semasa yang disemak | Sumber huluan |
|---|---|---|
| Python | 3.15.3 dalam imej aplikasi yang diuji | [Muat turun Python](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Keluaran Node.js](https://nodejs.org/en/about/previous-releases) |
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

Metadata pendaftaran bukan bukti pemasangan. Pemasangan kebergantungan pertama menggunakan
indeks yang tidak mempunyai versi OpenAI terkini. PyPI awam menyenaraikan 3.66.0, tetapi titik akhir
metadata/muat turun wheel-nya gagal semasa jabat tangan TLS daripada hos pengesahan.
Tag keluaran rasmi GitHub **3.66.0 yang sama** berjaya dipasang dan lulus
`pip check`, enam regresi olok-olok dan inferens langsung. Semakan sijil
tidak dilumpuhkan. Laluan pemasangan PyPI standard masih bergantung pada akses rangkaian anda
kepada CDN pakej.

## Matriks aplikasi dan infrastruktur

| Sampel | Skop | Status pengesahan |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | Aplikasi CRUD dalam memori | Imej AMD64 Python 3.15, regresi CRUD berfokus, HTTP CRUD setempat dan yang digunakan sebenar, ketekalan kebergantungan, Bicep, pratonton azd dan penggunaan penuh Azure lulus |
| [Microservices](../../../examples/container-app/microservices) | Gerbang dan API produk baca sahaja | Imej Node 26/dan Python 3.15, regresi berfokus, HTTP sebenar/pemulihan kegagalan, pratonton Azure Bicep/penggunaan, pengingesan permintaan pelayan sebenar dan tiga operasi berkorelasi merentas perkhidmatan lulus |
| [Pangkalan data](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 regresi bekas, ODBC 18 natif, Gunicorn bukan root, Bicep/skema, pratonton Azure dan penggunaan West US 3 lulus. Dua pelaksanaan bootstrap, pengesahan sambungan baharu bagi lima produk yang dikekalkan dan identiti SQL yang betul, serta bacaan HTTP identiti terurus sebenar lulus |
| [Sembang](../../../examples/azure-openai-chat) | CLI setempat, projek Foundry tanpa kata laluan/model | Enam regresi, ketekalan kebergantungan, Bicep, pengesahan templat Azure, pratonton azd 1.40.2/pakej/peruntukan, inferens langsung dan sejarah perbualan lulus |
| [Runcit](../../../examples/retail-multiagent-arm-template) | Infrastruktur dan ruang letak hello-world | Standard/penggunaan satu rantau di West US 3 serta kedua-dua semakan HTTP ruang letak lulus. Susulan: 11 regresi privasi/respons/dan inferens/benaman inventori sebenar lulus; peruntukan berbilang rantau yang lengkap masih disekat seperti yang diperincikan di bawah |

Lalai sembang `gpt-6.1-sol` (`2026-09-29`) dan lalai inventori runcit
`gpt-5.4-mini` (`2026-03-17`) disenaraikan sebagai `GenerallyAvailable` dalam katalog
East US 2. Benaman runcit menggunakan `text-embedding-3-small` versi `1`, bukan model benaman Ada legasi. Ini pemerhatian bertarikh, bukannya jaminan ketersediaan
di setiap rantau atau langganan. Semak setiap rantau secara berasingan dan kecualikan
versi yang telah
ditamatkan sokongannya/sebelum peruntukan.

Akaun Foundry khusus baharu/dan projek/berjaya diperuntukkan. Inferens v1 sebenar
tanpa kata laluan memulangkan perkataan yang diminta dengan 31 token yang dilaporkan;
permintaan kedua menggunakan konteks perbualan terdahulu dengan betul. Akaun melaporkan
`disableLocalAuth: true`. Tiada kunci API diperoleh atau disimpan.

Ujian runcit menunjukkan sebab pengesahan ARM dan kuota model yang berjaya bukan
tempahan kapasiti: Search di East US 2 memulangkan `InsufficientResourcesAvailable`.
Operasi yang gagal telah diperiksa. Dengan kelulusan jelas daripada pengguna, ujian
standard satu rantau di West US 3 yang berasingan/kemudian berjaya diperuntukkan. Titik akhir ruang letak bagi kedua-dua ujian
telah disemak, dan sumber Search bagi percubaan semula lengkap
melaporkan peruntukan peringkat standard yang berjaya. Ujian awal tersebut tidak
mengesahkan peruntukan berbilang rantau, inferens/benaman inventori atau aplikasi
agen yang berfungsi. Susulan di bawah menambah panggilan inventori dan benaman sebenar
tetapi tidak mendakwa bahawa aplikasi agen berfungsi.

Gerbang model lalai yang lengkap turut mengesan kecacatan konfigurasi sebenar: model inventori semasa
tiada di West US 2, dan SKU benaman rantau yang dipilih
tiada di France Central. Lalai kini menggunakan West US 3 untuk inventori dan
`GlobalStandard` untuk benaman. Keempat-empat lalai model/versi/SKU dan semakan kuota agregat
lulus merentas tiga rantau yang dikonfigurasikan. Pemprosesan global tidak
bererti data kekal di rantau akaun.

Kemas kini telemetri melibatkan perubahan tingkah laku, bukan sekadar peningkatan kebergantungan: SDK mesti dimulakan
sebelum mengimport rangka kerja webnya. Graf transitif OpenTelemetry Node
juga memerlukan penggantian API pengeksport yang serasi seperti yang didokumenkan/; mencampurkan generasi penyedia secara membuta tuli menghasilkan penjejakan tanpa operasi. Regresi rentang SDK sebenar kini meliputi
hal ini, dan imej Azure yang dibina semula mengeluarkan rentang pelayan bagi kedua-dua perkhidmatan dengan ID operasi
yang dikongsi. Sampel Flask ringkas masih hanya mengeluarkan stdout; sumber Insights
tidak melengkapi aplikasi itu secara automatik.
Ujian awan SQL menemukan dua kecacatan yang tidak didedahkan oleh bacaan olok-olok. Pengguna pangkalan data

mesti dipetakan kepada ID klien identiti terurus
dan sambungan ODBC **mesti memiliki satu transaksi tunggal dengan komit yang jelas. Transaksi bersarang**, sebelum ini
merekodkan kejayaan tanpa mengekalkan skema,
`BEGIN TRANSACTION` baris benih atau pengguna. Regresi berkeadaan kini meliputi komit dan gulung balik.
Imej yang dibina semula menyelesaikan bootstrap dua kali; sambungan pentadbir baharu
kemudian mengesahkan tepat lima baris yang dikekalkan dan pengguna SQL ID klien. Aplikasi yang
digunakan memulangkan respons kesihatan yang dijangka melalui identiti terurusnya, lima
produk dengan medan dan harga JSON yang tepat, butiran produk yang sepadan dan
404 yang betul bagi produk yang tiada. Pengesahan SQL Entra sahaja didayakan dan
pengesahan pentadbir pendaftaran dilumpuhkan.
Rantau SQL pertama memulangkan

; percubaan semula di West US 3 yang diluluskan secara jelas `ProvisioningDisabled`berjaya. Alamat proksi HTTPS hos pengesahan juga
berbeza daripada alamat sambungan SQL. Hanya alamat klien yang diperhatikan oleh SQL
secara tepat dibenarkan untuk bootstrap; tiada token, alamat atau ralat sambungan mentah
diterbitkan.
Sumber Foundry khusus dikekalkan atas permintaan pengguna dan mungkin terus dikenakan caj. Pembersihan kesemua enam kumpulan sumber ujian yang lain telah

dibenarkan dan dimulakan. Kesemua enam kumpulan sementara asal kini disahkan
tiada, termasuk kumpulan microservices yang sebelum ini masih tertangguh. Sumber susulan
runcit pada mulanya dikekalkan untuk semakan; pembersihannya yang diluluskan secara berasingan
kini selesai dan ketiadaan kumpulan itu telah disahkan. Kumpulan sandaran yang tidak digunakan
juga disahkan tiada. Sumber Foundry khusus sembang
kekal disimpan. Tiada kumpulan sumber yang tidak berkaitan disasarkan.
Liputan susulan dan pelan penggunaan selamat
Susulan menggunakan teks ujian yang dijana dan sumber awam yang bersih, bukan data aplikasi

## peribadi. Bukti awam merangkumi versi pakej, ID komit awam,

semakan dan hasil; ia mengecualikan kelayakan, titik akhir peribadi, pengecam akaun dan
sumber, longgokan persekitaran mentah, teks model dan nilai vektor.
Binaan dan ujian setempat diasingkan daripada penggunaan awan. Lima pelan penggunaan
luaran di bawah

tidak dilaksanakan atau diluluskan untuk peruntukan
; setiap satunya **memerlukan semakan baharu bagi ketersediaan perkhidmatan, kuota, kebenaran dan privasi.**; Panggilan inventori runcit dan benaman sebenar
Percubaan berbilang rantau yang diasingkan mencipta penggunaan inventori di West US 3

### dan penggunaan benaman di France Central. Model inventori menjawab soalan SKU

produk rekaan dengan betul
dengan respons lengkap dan penggunaan
token positif. Model benaman memulangkan dua vektor terindeks unik, bernilai terhingga dan bukan sifar/berdimensi
1,536
dengan penggunaan positif. Kedua-dua panggilan menggunakan token Entra **jangka pendek dalam memori proses; tiada kunci API diperoleh.**, Rangka di East US 2 standard masih mengalami kegagalan kapasiti Search selepas
pengesahan ARM dan pratonton yang hanya mencipta sumber berjaya. Sandaran West US 3

yang diluluskan secara jelas kemudian disekat oleh sekatan peruntukan di pihak perkhidmatan;
ia tidak mencipta kumpulan sandaran. Percubaan peruntukan seterusnya dihentikan. Azure
Support mesti menyelesaikan sekatan itu; menukar identiti, rantau atau API bukanlah
penyelesaian.
Atas permintaan pengguna, kedua-dua orkestrasi ARM asal dibatalkan dan
pembatalannya disahkan

. Sumber susulan yang telah diselesaikan pada mulanya dikekalkan
untuk semakan. Pengguna kemudian meluluskan pemadaman hanya kumpulan pengesahan `Canceled`runcit yang masih ada dan secara jelas mengekalkan kumpulan Foundry sembang khusus.
Pemadaman runcit selesai dan semakan kewujudan jelas yang dibuat selepas itu mengesahkan
kumpulan itu tiada. Kumpulan Foundry yang dikekalkan masih wujud; keenam-enam kumpulan
sementara asal dan kumpulan sandaran yang tidak digunakan juga telah disemak dan tiada.
Semakan terakhir adalah baca sahaja: pemadaman tidak dihantar semula, item yang dipadam lembut
tidak dipadam secara kekal dan tiada peruntukan tambahan dicuba. Sumber Foundry yang dikekalkan
masih boleh dikenakan caj; rekod pengebilan bagi sumber yang dipadam mungkin lewat dikemas kini.
Penciptaan akaun penilai utama baharu
dan rangka berbilang rantau yang lengkap

tidak diperakui/Penggunaan Foundry sembang yang dikekalkan tidak disasarkan.
**Pemeriksa asap**. sintetik boleh guna semula

memerlukan keempat-empat penggunaan dan gagal jika mana-mana satu tiada. Respons, [bentuk benaman, destinasi HTTPS, penolakan lencongan dan semakan penyamaran ralat](../../../examples/retail-multiagent-arm-template/verify_inference.py)
diliputi oleh suite ujian runcit. Kejayaan HTTP tanpa teks jangkaan yang lengkap,
penggunaan positif atau bentuk vektor yang diperlukan bukanlah lulus.
Binaan imej bekas pembangunan lengkap
Imej ciri penuh berjaya dibina pada

### Bookworm Python 3.15

Percubaan **Trixie mendedahkan dua kecacatan persediaan: ciri Docker memerlukan pilihan**. Docker CE
, dan pakej Azure CLI distro itu mempunyai import yang
rosak (`moby: false`). Bookworm memasang pakej Azure CLI Microsoft
dengan persekitaran Python tersendiri; CLI dan aplikasi tidak perlu `monitor` menggunakan versi pentafsir yang sama. Pemasangan pakej Node pilihan juga `rdbms` diubah supaya laluan pendaftaran npm yang gagal tanpa perlu dapat dielakkan.
Imej yang selesai dibina
melaporkan Python aplikasi
Azure CLI

dan Python CLI yang
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
dibungkus **3.15.2**, . Tampalan Python imej bekas pembangunan berbeza daripada **2.94.1**, imej aplikasi 3.15.3 yang diuji secara berasingan; tag versi minor yang sama
tidak bermakna keluaran tampalan yang serupa. **3.14.10**. Perintah pascapenciptaan lalai masih gagal disebabkan jabat tangan TLS hos fail PyPI awam
pada rangkaian pengesahan ini.
Dengan cermin awam yang dipilih secara jelas dan sijilnya disahkan, kompilasi pascapenciptaan serta bengkel ketat

lulus. Dalam pelaksanaan itu, **, bantuan MySQL dan kompilasi Bicep sebenar
juga lulus. Cermin itu pilihan pengguna dan tidak terbina dalam konfigurasi lalai; rujuk**. panduan
bekas pembangunan
. Pengesahan sijil tidak dilumpuhkan. `az monitor --help`Binaan menggunakan salinan awam yang dieksport tanpa Git
keadaan awan, profil pengguna,
ejen SSH, pengesahan pendaftaran, fail persekitaran peribadi atau soket Docker hos yang dipasang. [Tiada bekas berkeistimewaan dijalankan. Pemasangan ciri Docker](../docs/chapter-01-foundation/dev-containers.md).
dan alat klien diliputi; tingkah laku daemon Docker-in-Docker berkeistimewaan dan

permulaan interaktif VS Code/Codespaces
tidak
diperakui oleh semakan ini.
Pin sumber luaran dan skop pengesahan
Susulan luaran menggunakan komit awam tepat berikut, bukannya cabang yang sentiasa berubah./Semakan **pautan** bahasa Inggeris

### dan

binaan bengkel ketat
Penyebutnya ialah **20 unit aplikasi yang boleh digunakan**: yang diisytiharkan secara berasingan
perkhidmatan dikira secara berasingan, manakala imej API/frontend gabungan dikira sekali.
Penyusunan sumber, penciptaan imej kontena, ujian ringkas HTTP setempat dan
pelaksanaan Azure ialah tahap bukti yang berbeza; tiada satu pun menggantikan tahap seterusnya.

| Repositori luaran | Diarkibkan | Unit | Komit awam yang dipinkan |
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

Sumber yang diarkibkan kekal sebagai rujukan sejarah tanpa mengira sama ada binaan
berjaya. Lima rancangan di bawah hanya terpakai kepada rujukan yang diselenggara dan tidak
membenarkan pelaksanaan awan atau perubahan pada kod huluannya.

**Sebelas daripada 20 semakan peringkat unit telah selesai:** empat imej kontena, dua# API
kompilasi Release dan binaan lima modul Java/ujian (tujuh ujian lulus).
Hanya imej Go menggunakan laluan pakej lalai; tiga imej lain yang berjaya
menggunakan cermin Python awam yang dinyatakan secara jelas. Kedua-dua API C# memerlukan titik hujung NuGet v2 rasmi yang
alternatif. Ini bukan sebelas ujian lulus aplikasi hujung ke hujung
atau pelaksanaan Azure. Hasil Search meliputi imej backendnya sahaja, bukan
pakej frontend atau cangkuk pelaksanaan.

Sembilan **unit yang lain tidak berjaya diselesaikan**. Muat turun Python lalai gagal kerana
TLS fail awam; npm masih menghasilkan ralat pemasangan dalaman atau kegagalan TLS
dengan pengesahan sijil diaktifkan dan TLS 1.2 dipilih. Kod keluar npm bernilai
sifar tidak diterima sebagai kejayaan apabila alat binaan yang diperlukan tiada.
API todo Python yang diarkibkan juga mempunyai kecacatan kebergantungan ujian tersendiri:
keperluan yang diisytiharkan tidak menyertakan `httpx`, maka pengumpulan ujian gagal sebelum sebarang
ujian atau tindakan pangkalan data dijalankan.

### Bukti binaan peringkat unit luaran

Laluan sumber di bawah adalah relatif kepada repositori awam yang dipinkan. Perintah bahasa
dijalankan di dalam kontena Linux sementara, dalam direktori yang disenaraikan;
perintah Java dijalankan dari akar repositori. Baris imej merujuk kepada
`docker build -f Dockerfile .` daripada konteks awam yang disenaraikan, menggunakan
konfigurasi klien Docker tanpa pengesahan dan tanpa memasang soketnya ke dalam
kontena. Tiada kod aplikasi huluan diubah. Salinan Dockerfile Python menggunakan
pelarasan pengangkutan pakej sahaja.
Versi SDK,/imej asas dan/masa jalan yang diisytiharkan oleh sumber luaran telah diuji, bukan
dimodenkan atau diperakui berbanding garis dasar keluaran setempat semasa kursus ini.

| Unit | Laluan sumber | Perintah dan hasil |
|---|---|---|
| Web todo Node | `src/web` | `npm ci --include=dev`: kod keluar 0 dengan ralat pengendali keluar dalaman npm; `npm run build`: kod keluar 127, tiada `tsc` |
| API todo Node | `src/api` | Hasil pemasangan yang sama; `npm run build`: kod keluar 127, tiada prabinaan `eslint` |
| API# SQL C | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` dan `dotnet build Todo.Api.csproj -c Release --no-restore`: kedua-duanya kod keluar 0, dua amaran nullable |
| Web# SQL C | `src/web` | `npm ci --include=dev`: kod keluar 0 dengan ralat dalaman; `npm run build`: kod keluar 127, tiada `tsc` |
| API Fungsi C# Pemulihan dengan konfigurasi eksplisit yang sama: kod keluar 0; | `src/api` | : kod keluar 0, termasuk pemulihan WorkerExtensions yang dijana `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`. |
| Web Fungsi C# : kod keluar 0 dengan ralat dalaman; | `src/web` | `npm ci --include=dev`: kod keluar 127, tiada `npm run build`API todo Python `tsc` |
| Binaan Docker lalai: kegagalan TLS PyPI. Dengan cermin, | `src/api` | : kod keluar 0; `pip install -r requirements.txt -r requirements-test.txt`: kod keluar 4 semasa import, tiada `pytest -s -q tests`. Tiada binaan imej dengan cermin yang berjaya `httpx`Web todo Python |
| : kod keluar 0 dengan ralat dalaman; | `src/web` | `npm ci --include=dev`: kod keluar 127, tiada `npm run build`Node Store `tsc` |
| Binaan Dockerfile: kod keluar 1 pada | `node-service` | ; tiada imej `npm install`Python Store |
| Binaan salinan Dockerfile dengan cermin: kod keluar 0 | `python-service` | Go Store |
| Binaan Dockerfile lalai: kod keluar 0; setempat yang diasingkan daripada rangkaian | `go-service` | mengembalikan respons stok yang dijangka `GET /inventory?id=smoke` Imej gabungan AI Chat |
| Imej gabungan AI Agents | `src` | Salinan Dockerfile dengan cermin: kod keluar 1 pada persediaan APT NodeSource/selepas kebergantungan Python. Butstrap pnpm berasingan gagal kerana TLS ketat; binaan frontend tidak dicapai |
| Imej backend Search | `src` | Binaan salinan Dockerfile dengan cermin: kod keluar 0; frontend, ujian, cangkuk dan ujian ringkas awan tidak dijalankan |
| Imej API Contoso Chat | `app/backend` | Binaan salinan Dockerfile dengan cermin: kod keluar 0; tiada penilaian inferens |
| Gerbang API Java | `src/api` | : kod keluar 0, empat ujian/Pelanggan Java |
| Perintah Maven yang sama dengan | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: kod keluar 0, satu ujian |
| Doktor haiwan Java | `src/spring-petclinic-customers-service` | Perintah Maven yang sama dengan `-pl spring-petclinic-customers-service`: kod keluar 0, satu ujian |
| Lawatan Java | `src/spring-petclinic-vets-service` | Perintah Maven yang sama dengan `-pl spring-petclinic-vets-service`: kod keluar 0, satu ujian |
| Ejen sembang Java | `src/spring-petclinic-visits-service` | Perintah Maven yang sama dengan `-pl spring-petclinic-visits-service`: kod keluar 0; tiada ujian dilaporkan atau model dipanggil |
| Lima frontend todo | `src/spring-petclinic-chat-agent` | API yang gagal dikompilasi dengan npm menggunakan `-pl spring-petclinic-chat-agent`dengan |

SSL ketat masih/diaktifkan. Percubaan kongsi
`npm ci --include=dev` untuk dua permulaan pantas AI `NODE_OPTIONS=--tls-max-v1.2` berakhir dengan kod keluar 1 akibat amaran jabat tangan TLS. Semakan sintaks dan pemasangan kebergantungan yang selesai
tidak dikira sebagai binaan aplikasi yang berjaya. `npm install -g pnpm@10.6.0` Sumber Python alternatif ialah
, dipilih secara jelas menggunakan
dalam ruang kerja binaan yang bersih, bukan sebagai tetapan hos kekal.

Pengesahan sijil kekal diaktifkan. Cermin awam ialah keputusan kepercayaan bekalan pakej yang berasingan,
`https://pypi.tuna.tsinghua.edu.cn/simple`bukan cara untuk menghantar kebergantungan peribadi atau
`--index-url` data aplikasi; gunakan sumber yang diluluskan organisasi untuk kerja anda sendiri.
Kedua-dua binaan C
menggunakan kontena .NET 8 SDK dan fail sementara
yang senarai sumber pakejnya hanya mengandungi

Binaan Fungsi juga menghantar sumber itu secara jelas untuk pemulihan WorkerExtensions yang dijana. Tetapan sementara ini tidak dikomit ke huluan.# Kompilasi sumber yang diarkibkan dengan jayanya bukan pengesahan sokongan masa jalan. `/workspace/NuGet.Config`
Tiada cangkuk AZD luaran, pelaksanaan awan, panggilan model, perubahan pangkalan data kongsi `https://www.nuget.org/api/v2/`.
atau ujian masa jalan berkeistimewaan dijalankan. Kompilasi Java
dan ujian tidak memperakui imej
kontena atau perkhidmatannya. Ujian ringkas HTTP Go ialah satu-satunya ujian ringkas masa jalan perkhidmatan luaran

di sini; semakan lain yang berjaya hanyalah binaan
dan ujian sahaja./Rancangan pelaksanaan luaran: API Store Container Apps
Gunakan kumpulan khusus baharu di rantau yang diluluskan secara berasingan. Garis dasar memerlukan
pendaftaran peribadi, satu persekitaran Container Apps, tiga perkhidmatan, Log Analytics,/Application Insights, Cosmos DB, kontena pangkalan data pesanan

### dan keadaan Dapr.

Kontena Cosmos mempunyai maksimum autoskala 4,000 RU
s. Nyahdayakan API pilihan
Management untuk ujian pertama dan bukannya menerima nilai lalai Bicep./Sebelum menyediakan sumber, selesaikan parameter nama pengguna
dan kata laluan pendaftaran huluan/serta komponen keadaan berasaskan kunci Cosmos. Utamakan tarik pendaftaran melalui identiti terurus berskop
dan akses keadaan Dapr berasaskan Entra yang disokong. Jangan tulis kelayakan ke dalam fail

parameter atau ubah suai templat luaran secara senyap lalu menganggapnya telah disahkan./Rancangan ini memerlukan konfigurasi tanpa kata laluan yang disemak secara berasingan sebelum kelulusan.
Kemudian bina
dan tolak tiga imej, sahkan templat yang telah disemak dan pratonton,
laksanakan dan uji
, serta penulisan pesanan sintetik yang diluluskan secara jelas
dan bacaan. Kekalkan semua sumber sehingga semakan pengguna; padam hanya kumpulan/khusus yang tepat selepas kelulusan pembersihan berasingan.
Rancangan pelaksanaan luaran: permulaan pantas AI Chat `/`, `/inventory?id=smoke`Gunakan kumpulan dan projek AI baharu, bukan projek kursus yang dikekalkan. Garis dasar huluan
merangkumi akaun AI/projek dan pelaksanaan sembang, Storage, pendaftaran,
pemantauan, persekitaran Container Apps

### aplikasi, identiti beban kerja dan pemberian peranan.

Search adalah pilihan dan dimatikan secara lalai. Semak versi model huluan
dan kapasiti/berdasarkan katalog rantau semasa, bukannya menganggap nilai lalainya masih
sesuai./Semak skrip
pengesahan persekitaran dan/sebelum menjalankannya. Sahkan rantau, kuota model, kebenaran penetapan peranan dan/akses beban kerja tanpa kunci; pastikan rakaman kandungan GenAI dinyahdayakan. Selepas pengesahan templat
pratonton dan kelulusan pelaksanaan yang jelas, uji akar UI dan
permintaan sintetik

yang outputnya telah selesai. Kekalkan sumber baharu sehingga `preup` semakan; pembersihan memerlukan kelulusan kumpulan tepat, termasuk tingkah laku pemadaman lembut. `postdeploy` Rancangan pelaksanaan luaran: permulaan pantas AI Agents
`azd up`Gunakan kumpulan
dan projek baharu yang lain di rantau yang dibenarkan oleh Bicep yang dipinkan
, atau/, tertakluk kepada ketersediaan model
ejen semasa. Garis dasar mempunyai akaun AI `/chat` projek, model,
Storage, pendaftaran, pemantauan, satu persekitaran Container Apps

### aplikasi, identiti beban

kerja dan pemberian peranan. Search dan embeddings pilihan dimatikan secara lalai./Tetapan model sandaran dalam fail parameter dan Bicep berbeza; selesaikannya secara jelas.
(`eastus`, `eastus2`, `swedencentral`, `westus`Semak semua cangkuk AZD, nyahdayakan pengesanan kandungan mesej, sahkan model yang dipilih `westus3`)versi
SKU/kapasiti dan sediakan pratonton penciptaan sahaja sebelum kelulusan./Kemudian sediakan sumber
dan laksanakan menggunakan aliran/yang telah disemak, uji
, dan cuba
titik hujung sampel dengan input sintetik. Penilaian ejen atau

aliran kerja red-team ialah operasi berasingan yang dikenakan bayaran, bukan ujian ringkas
automatik. Kekalkan sumber dan sebarang keadaan ujian sintetik sehingga semakan; pembersihan/memerlukan kebenaran berasingan untuk kumpulan tepat./Rancangan pelaksanaan luaran: demo Search + OpenAI/Mula-mula pilih sasaran pengehosan: nilai lalai Bicep yang dipinkan ialah App Service dengan pelan
B1, walaupun README menyebut Container Apps. Rancangan awal ialah satu/pelan B1 baharu `azd up` Web App, Basic Search, pelaksanaan sembang OpenAI `/`dan embeddings, Storage serta
pemantauan. Pastikan Speech pilihan, sejarah Cosmos, penilaian dan pengingesan awan `/agent` dimatikan. Pilih nama model, versi, nama pelaksanaan, SKU dan
kapasiti semasa secara jelas; penggantian persekitarannya bukan nilai lalai pelaksanaan yang telah disahkan.
Semak cangkuk AZD dan tingkah laku pengindeksan, gunakan dokumen yang dijana sahaja dan sahkan
peranan Entra untuk akses Search

### dan OpenAI

serta Storage aplikasi. Selepas semakan rantau,
pengesahan
pratonton dan kelulusan pelaksanaan, jalankan aliran/yang disemak, sahkan/dan periksa respons sintetik dengan petikan yang dijangka. Jangan sekali-kali meletakkan
dokumen peribadi dalam direktori data benih. Search boleh dikenakan caj walaupun
selepas pelaksanaan terganggu. Kekalkan kumpulan khusus untuk semakan dan
minta kelulusan pembersihan skop tepat kemudian.

Rancangan pelaksanaan luaran: Java pada Container Apps
Gunakan kumpulan khusus baharu di rantau yang dibenarkan huluan. Garis dasar mempunyai/pendaftaran, identiti, VNet/subnet, persekitaran Container Apps, tiga komponen Java terurus
dan lima perkhidmatan aplikasi, pelayan MySQL Flexible Server/pangkalan data, pemantauan dan `azd up`OpenAI. Nilai lalai pangkalan data ialah Burstable B1ms, 20 GB, sandaran tujuh hari dan tiada HA.
`/`Semak nilai lalai embedding legasi dan imej bertarikh berbanding kitar hayat semasa `/chat` serta sokongan imej sebelum memilih konfigurasi pelaksanaan.
Selesaikan dahulu ketidakpadanan kedua: parameter memilih imej MCR prabina yang bertarikh, manakala
menerangkan binaan sumber dan aliran kerja tersuainya
hanya menyediakan sumber. Pilih secara jelas antara imej prabina dengan imej yang dibina daripada sumber; tiada satu pun

### laluan diperakui oleh binaan Maven. Selesaikan juga proses permulaan

kata laluan pentadbir dan peraturan tembok api pangkalan data Azure Services yang terlalu luas sebelum kelulusan.
Gunakan kumpulan khusus baharu di rantau yang dibenarkan huluan. Garis dasar mempunyai/pendaftaran, identiti, subnet VNet, persekitaran Container Apps, tiga komponen Java terurus
dan lima perkhidmatan aplikasi, pangkalan data MySQL Flexible Server/pemantauan dan
OpenAI. Nilai lalai pangkalan data ialah Burstable B1ms, 20 GB, sandaran tujuh hari dan tiada HA.
Semak nilai lalai embedding legasi dan imej bertarikh berbanding kitar hayat semasa
serta sokongan imej sebelum memilih konfigurasi pelaksanaan.

Selesaikan dahulu ketidakpadanan kedua: parameter memilih imej MCR prabina yang bertarikh, manakala
menghuraikan binaan daripada sumber dan aliran kerja tersuainya `azure.yaml` hanya menyediakan sumber. Pilih secara jelas antara imej prabina dengan imej yang dibina daripada sumber; tiada satu pun `up` laluan diperakui oleh binaan Maven. Selesaikan juga proses permulaan kata laluan pentadbir
dan peraturan tembok api pangkalan data Azure Services yang terlalu luas sebelum kelulusan.
Selesaikan proses permulaan kata laluan pentadbir
dan peraturan tembok api pangkalan data Azure Services yang terlalu luas sebelum kelulusan.
Utamakan akses bootstrap pangkalan data tanpa kata laluan/jika disokong; tiada kata laluan
fail atau baris perintah yang mengandungi rahsia dibenarkan oleh pelan ini. Selepas keputusan tersebut,
semak hook, sahkan/pratonton, lancarkan laluan imej yang dipilih, dan
uji get laluan serta laluan Petclinic baca sahaja. Panggilan ejen sembang sintetik ialah
semakan model yang berasingan. Simpan semuanya untuk semakan; pembersihan kemudian mestilah
terhad kepada kumpulan yang dibenarkan secara khusus, bukan sumber luaran yang digunakan semula.

## Batas dokumentasi dan liputan

Suit unit link-checker sedia ada lulus, dan binaan bengkel MkDocs yang ketat
lulus selepas memulihkan `requirements-dev.txt` dalam persekitaran terpencil.
Semakan akhir luar talian dalam bahasa Inggeris melaporkan **67 fail, 725 pautan setempat, sifar kegagalan**;
272 URL luarannya disenaraikan dalam inventori, bukan diambil.

Bab bahasa Inggeris mengandungi fragmen Bicep/YAML/Python untuk integrasi, arahan
manual dan templat luaran yang diselenggara secara berasingan. Semua ini **bukan semuanya
aplikasi kendiri yang boleh dijalankan**. Jangan jalankan setiap blok berpagar sebagai skrip
atau dakwa projek luaran telah disahkan oleh ujian setempat ini. Semakan bertarikh sedia ada dari
November kekal sebagai bukti sejarah, bukannya ujian bulan Disember yang baru dijalankan.

Inventori blok berpagar dalam audit awal README akar, bab bahasa Inggeris,
sumber dan bengkel menemukan **42 blok Python**, yang semuanya boleh dihuraikan oleh Python 3.13
`ast.parse`. Ini hanya menyemak
sintaks, bukan import, keserasian perkhidmatan, kod aplikasi sekeliling yang tiada,
kredensial atau tingkah laku masa jalan. Inventori yang sama merangkumi 105
fragmen Bicep, 59 blok YAML dan 474 blok Bash biasa; semuanya tidak dijalankan secara pukal.
Skrip persediaan Bash untuk/retail dan skrip persediaan PowerShell lulus semakan sintaks.
Audit awal tidak membina imej dev-container/dan ciri-cirinya dari hujung ke hujung;
hasil susulan membezakan binaan imej daripada alat yang berfungsi dan pelaksanaan
selepas penciptaan.

Fail yang dijana `translations/` dan `translated_images/` tidak disunting.
Kredensial langsung, lambakan persekitaran, pengecam akaun atau rentetan sambungan
tidak sepatutnya dimasukkan dalam rekod pengesahan ini.

Kesemua sepuluh repositori luaran yang dipautkan oleh indeks contoh boleh dicapai. Lima diarkibkan: empat
pautan `todo-*` dan `contoso-chat`. Kini semua itu dinyatakan dengan jelas sebagai
rujukan sejarah; panduan mula pantas akar menggunakan API Flask setempat yang diselenggara.
Bukti binaan berpinkan di atas tidak membuktikan bahawa lima aplikasi luaran yang diselenggara
dilancarkan atau berjalan dari hujung ke hujung.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->