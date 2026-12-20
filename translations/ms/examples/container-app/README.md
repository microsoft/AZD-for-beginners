# Contoh Penggunaan App Kontena dengan AZD

Direktori ini mengandungi dua contoh pembelajaran dengan kod sumber, Dockerfiles,
infrastruktur Bicep, dan `azure.yaml`. Kedua-duanya tidak disediakan untuk pengeluaran.

## Pilih satu contoh

| Sampel | Apa yang dilaksanakan | Prasyarat |
|---|---|---|
| [Simple Flask API](../../../../examples/container-app/simple-flask-api) | API CRUD Python tunggal, item dalam memori, pemeriksaan kesihatan, penskalaan HTTP | Pengetahuan asas CLI dan HTTP |
| [Mikroservis dua perkhidmatan](../../../../examples/container-app/microservices) | Gateway Node.js, perkhidmatan produk baca sahaja Python dalaman, telemetri dan penskalaan | Selesaikan sampel perkhidmatan tunggal dulu |

Benarkan 30–60 minit termasuk penyediaan dan pengesahan. Masa penyediaan Azure berbeza-beza.

## Prasyarat

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) untuk arahan pengesahan
- Docker dengan daemon berjalan untuk membina imej kontena ini
- Langganan Azure dengan keizinan penciptaan sumber dan kuota wilayah yang mencukupi
- Bash untuk contoh shell, atau arahan PowerShell setara

```bash
azd version
az version
docker info
azd auth login
az login
```

Kedua-dua alat mempunyai sesi log masuk yang berasingan. Gunakan azd stabil terkini; keluaran semasa
yang disahkan pada masa semakan (2026-12-10) ialah 1.40.1. Dakwaan versi minimum yang lebih lama bukan satu
jaminan keserasian.

## Mula dengan cepat

Dari akar repositori:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Dijangka: HTTP 200 dengan `"status": "healthy"`. Ikuti README sampel untuk mencipta,
membaca, mengemas kini, dan memadam item, serta untuk memeriksa log.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

Penyediaan awal menggunakan imej hello-world awam pada port 80. Fail parameter Bicep
khusus perkhidmatan membolehkan `azd deploy` menggantikannya dengan imej aplikasi yang dibina
dan port/probe apl yang betul (8000 untuk Flask/produk, 8080 untuk gateway).
Simpan fail ini dengan tetapan `azure.yaml` `module` mereka.

## Konfigurasi: apa yang mengubah apa

`azure.yaml` memilih direktori sumber, bahasa, hos, dan modul penyebaran.
CPU/memori kontena, ingress, probe, bilangan replika, dan peraturan skala ditentukan
dalam **Bicep**, bukan sifat perkhidmatan `resources`, `scale`, atau `regions` yang sewenang-wenangnya.

`azd env set SOME_VALUE ...` menyimpan nilai secara tempatan. Ia hanya mengubah sumber yang telah disebarkan
apabila parameter, pemetaan persekitaran, atau hook secara eksplisit menggunakan nilai itu.
Contoh ini tidak menggunakan `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`, atau tetapan canary tersuai daripada nilai persekitaran azd.
Sunting Bicep yang berkaitan dan jalankan `azd up` untuk penyediaan semula dan penyebaran.

Jangan letakkan sumber aplikasi di bawah `infra/`. `project` mesti menunjuk ke direktori sumber
yang mengandungi Dockerfile dan manifest pergantungan.

## Pemantauan dan kos

- `azd monitor --logs` membuka paparan portal; ia bukan strim log terminal.
  Gunakan `az containerapp logs show --follow` dengan nama sumber sebenar.
- API ringkas menulis log stdout yang dikumpulkan melalui Container Apps/Log Analytics.
  Sumber Application Insights yang diperuntukkan tidak dilengkapi instrumentasi secara automatik.
- Gerbang perkhidmatan mikro menggunakan SDK Application Insights Node.js; perkhidmatan Python
  menggunakan distro Microsoft OpenTelemetry yang disokong untuk permintaan Flask,
  kebergantungan yang disokong dan log aplikasi apabila rentetan sambungannya ditetapkan.
- Penskalaan ke sifar boleh mengurangkan caj pengiraan, tetapi pengingesan log dan/storan
  masih boleh dikenakan bayaran. Tetapan lalai perkhidmatan mikro memastikan replika terus berjalan.
  Anggarkan rantau dan penggunaan anda dalam
  [kalkulator harga Azure](https://azure.microsoft.com/pricing/calculator/).

## Corak lanjutan — pelaksanaan tidak termasuk

Ini adalah garis panduan reka bentuk, bukan projek tempatan tambahan atau potongan salin-dan-jalankan:

- **Data berterusan dan pengesahan:** gantikan stor memori dan tambah
  pengesahan/pengesahan Microsoft Entra ID sebelum pengeluaran.
- **Blue-green/canary:** gunakan mod revisi-berganda Container Apps, label revisi,
  berat trafik, pengesahan kesihatan, dan prosedur rollback.
  Tiada konfigurasi `deploymentStrategy: canary` azd dalam sampel ini.
  Lihat [pengurusan revisi](https://learn.microsoft.com/azure/container-apps/revisions).
- **Multi-wilayah:** bina persekitaran dan aplikasi berasingan dalam Bicep dan reka bentuk
  penentuan laluan global dan konsistensi data. Senarai `regions` perkhidmatan
  bukan mekanisme penyebaran azd.
- **Pekerja barisan:** tambah sumber pekerja, pergantungan, sumber barisan, pengurusan
  identiti dengan peranan pesawat data, dan peraturan skala yang diautentasikan. Jangan salin
  laluan `src/worker` kosong dan jangkakan projek yang boleh dijalankan.
- **Dapr:** sediakan komponen, konfigurasikan sidecar, pasang SDK yang sepadan,
  dan laksanakan pengendalian ralat state/pub-sub.
- **Rahsia:** gunakan identiti terurus dan peranan yang diperuntukkan jika boleh. Hanya
  mencipta Key Vault tidak memberi akses kepada aplikasi atau memuat rahsia.

## Versi dan semakan regresi setempat

Imej menggunakan Node.js 26 LTS dan Python 3.15. Microsoft OpenTelemetry 1.6.0
mengisytiharkan `Python >=3.10` tanpa had atas; pengelas PyPI-nya pada masa ini
menyenaraikan versi sehingga 3.14, yang bukan pengecualian eksplisit bagi 3.15.
Kebergantungan dipinkan kepada keluaran stabil yang disahkan pada 2026-12-10.

• **API Python**: Flask 3.1.3, Werkzeug 3.1.9 dan Gunicorn 27.0.1.
• **Gerbang**: Express 5.3.0, Axios 1.22.0 dan Application Insights 3.17.1.
  `npm ci` menggunakan fail lock yang dikomit dan integritinya disahkan.
  Penggantian keserasian mengekalkan pengeksport `1.0.0-beta.47` dan API OpenTelemetry
  `1.9.1` untuk graf OpenTelemetry 2.x SDK; pengeksport `beta.48` memuatkan graf 3.x yang
  tidak serasi. Regresi SDK yang benar-benar didayakan melindungi sempadan ini.
• **Telemetri Python**: `microsoft-opentelemetry` 1.6.0 menggantikan
  `opencensus-ext-azure`. Pengedaran stabilnya merangkumi versi prapelancaran huluan
  instrumentasi OpenTelemetry/pengeksport; ini ialah set kebergantungan pakej yang disokong
  dan bukannya dakwaan bahawa setiap pakej transitif ialah GA.
• **Tarikan imej**: setiap aplikasi mempunyai identiti terurus yang ditetapkan pengguna tersendiri dengan
  skop pada pendaftaran `AcrPull`; kata laluan pentadbir pendaftaran dilumpuhkan. Pihak yang melaksanakan
  memerlukan kebenaran untuk mencipta tugasan peranan selain sumber.
  `LegacyRegistryPermissions` memilih mod RBAC ACR secara eksplisit untuk `AcrPull`;
  beralih kepada ABAC memerlukan peranan repositori yang berbeza.

Ikuti dahulu arahan ujian sumber bagi setiap sampel. Kemudian, dari akar repositori,
jalankan ujian asap HTTP bersama terhadap **kontena setempat anda sahaja**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Terbitkan port produk 8000 sebagai port hos 8001 untuk semakan produk secara langsung.
URL yang tidak ditetapkan akan melangkau sampel itu. Hentikan hanya kontena produk anda, kemudian uji kegagalan
pengendalian dengan `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
dan arahan unittest yang sama (biarkan `PRODUCT_URL` tidak ditetapkan). Mulakannya semula selepas itu.
Ujian ini meliputi CRUD sebenar, produk baca sahaja, pemajuan gerbang dan kegagalan 503 yang telah disanitasi
Tiada operasi Azure atau kelayakan diperlukan.

Rujukan rasmi: [Kitar hayat Python](https://devguide.python.org/versions/),
[Keluaran Node.js](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Sokongan API dan masa jalan Microsoft OpenTelemetry 1.6.0](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[sejarah keluaran huluan](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
dan [cadangan Microsoft untuk memulakan penggunaan](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Binaan Docker menggunakan PyPI awam secara lalai/npm. Jika persekitaran anda menggunakan cermin yang diluluskan
tanpa nama, hantarkan `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` atau
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`. Jangan sekali-kali meletakkan kelayakan dalam binaan
argumen, fail kunci, `.env` fail, atau kod sumber yang dikomit. Jana semula fail kunci npm
dengan `npm install --package-lock-only --omit-lockfile-registry-resolved` agar
suapan khusus persekitaran/URL akaun tidak direkodkan; cincangan integriti kekal.

Templat Bicep menggunakan API yang stabil:
[Container Apps/persekitaran 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
dan [kumpulan sumber 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
Kompilasi setempat tidak membuktikan kejayaan pelaksanaan; himpunan jenis Bicep yang lebih lama mungkin
memberi amaran bahawa skema Registry yang terkini tidak tersedia.

### Syot kilat pengesahan — 2026-12-10

Imej gateway berjaya dibina pada enjin Docker ARM64 setempat
(Node.js 26.15.0). Kedua-dua imej Python dibina semula dan diuji dengan
`--platform linux/amd64`, yang menjalankan Python 3.15.3. Semua imej dijalankan sebagai UID 1000. Satu cermin tanpa nama yang diluluskan
untuk pakej digunakan kerana jabat tangan TLS CDN pakej awam gagal dalam
persekitaran ujian; tiada pemeriksaan sijil dilumpuhkan dan tiada versi diturunkan.
`azd` menetapkan binaan imej Container Apps kepada AMD64 secara lalai; ujian imej setempat bukan
pengganti untuk mengesahkan penggunaan dan pengingesan telemetri di Azure.

• **Ujian kod sumber**: Flask 5/5, produk 6/6, gerbang 8/8 lulus, termasuk
  masa tamat sebenar selama lima saat pada setiap laluan produk gerbang. Kedua-dua imej Python lulus
  `python -m pip check`; gerbang `npm ls --omit=dev` tidak melaporkan sebarang masalah.
• **Ujian asap HTTP**: ketiga-tiga suite lulus terhadap kontena yang dibina pada
  port gelung balik yang diberikan secara dinamik. Menghentikan kontena produk sahaja
  menghasilkan respons 503 gerbang yang telah disanitasi; memulakannya semula memulihkan respons 200.
  Ujian semasa dihentikan dan/dimulakan semula sengaja melangkau dua suite lain yang tidak berkaitan.
  Semakan tindanan penuh itu pada mulanya menggunakan Python 3.14; selepas dikemas kini kepada 3.15.3,
  kedua-dua imej Python lulus ujian kod sumber, pemeriksaan kebergantungan dan ujian sebenar
  CRUD HTTP Gunicorn/semakan baca sahaja sekali lagi pada AMD64.
• **Permulaan telemetri**: pengeksport konsol distro Microsoft yang dipasang
  mengeluarkan span permintaan Flask sebenar semasa luar talian. Pengeksportan dan penyerapan Azure
  tidak diuji. Regresi telemetri yang didayakan dalam susulan menghasilkan semula ketiadaan span
  SERVER sebelum susunan import rangka kerja dibetulkan. Node juga memerlukan graf kebergantungan OpenTelemetry yang bersih dan
  serasi: versi API bercampur sebelumnya
  menyebabkan pembekal no-op walaupun ujian HTTP sahaja lulus. Fail kunci yang dibaiki
  dijana tanpa amaran penyelesaian rakan setara terdahulu, dan SDK sebenar
  kini mengeksport permintaan yang ditangkap secara setempat serta span/kebergantungannya dengan ID surihan yang sama.
• **Infrastruktur**: arahan setempat sahaja ini menyusun kedua-dua templat utama
  dan modul perkhidmatannya menggunakan Bicep 0.48.1:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

Pengkompil memberikan amaran `BCP081` untuk Registry API 2026-11-01 (jenis yang belum terdapat dalam
himpunan pengkompil tempatan itu) dan mengiklankan Bicep yang lebih baharu; tiada alat global yang
dikemas kini. `git diff --check -- examples/container-app` lulus. Repositori itu
penyemak pautan luar talian mengesahkan ketiga-tiga README yang disunting: 15 pautan setempat, sifar
kegagalan (dijalankan dalam bekas pakai buang kerana hos tidak mempunyai Markdown).
Tiada sumber Azure
operasi, penggunaan awan, penerbitan imej atau pengesahan telemetri langsung
dilakukan untuk sampel ini. Penyediaan/pelaksanaan dan penyebaran Azure RBAC
kekal sebagai pemeriksaan integrasi yang berasingan.

## Pembersihan

Dari direktori contoh:

```bash
azd down
```

Semak arahan penghapusan dan sahkan bahawa kumpulan sumber khusus telah dikeluarkan.
Jangan gunakan contoh ini sebagai asas pengeluaran tanpa reka bentuk dan ujian tambahan.

[Indeks contoh](../README.md) · [Halaman kursus](../../README.md) ·
[Dokumentasi Container Apps](https://learn.microsoft.com/azure/container-apps/) ·
[Laporkan isu](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->