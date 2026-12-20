# Contoh Deployment Aplikasi Kontainer dengan AZD

Direktori ini berisi dua contoh pembelajaran dengan kode sumber, Dockerfile,
infrastruktur Bicep, dan `azure.yaml`. Keduanya tidak dioptimalkan untuk produksi.

## Pilih sebuah contoh

| Contoh | Apa yang diimplementasikan | Prasyarat |
|---|---|---|
| [Simple Flask API](../../../../examples/container-app/simple-flask-api) | API CRUD Python tunggal, item in-memory, pengecekan kesehatan, skala HTTP | Pengetahuan dasar CLI dan HTTP |
| [Two-service microservices](../../../../examples/container-app/microservices) | Gateway Node.js, layanan produk Python baca-saja internal, telemetri dan skala | Selesaikan contoh layanan tunggal terlebih dahulu |

Alokasikan 30–60 menit termasuk pengaturan dan verifikasi. Waktu penyediaan Azure bervariasi.

## Prasyarat

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) untuk perintah verifikasi
- Docker dengan daemon-nya berjalan untuk membangun image kontainer ini
- Langganan Azure dengan izin pembuatan sumber daya dan kuota regional yang cukup
- Bash untuk contoh shell, atau perintah PowerShell setara

```bash
azd version
az version
docker info
azd auth login
az login
```

Kedua alat memiliki sesi login terpisah. Gunakan azd stabil terbaru; saat ini
rilis tervalidasi pada saat peninjauan (2026-12-10) adalah 1.40.1. Klaim versi minimum yang lebih lama bukanlah sebuah
jaminan kompatibilitas.

## Mulai cepat

Dari akar repositori:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Harapan: HTTP 200 dengan `"status": "healthy"`. Ikuti README contoh untuk membuat,
membaca, memperbarui, dan menghapus item, serta memeriksa log.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

Penyediaan awal menggunakan image hello-world publik pada port 80. File parameter
Bicep spesifik layanan membiarkan `azd deploy` menggantikan dengan image aplikasi yang dibangun
dan port/probe aplikasi yang benar (8000 untuk Flask/produk, 8080 untuk gateway).
Simpan file-file ini dengan pengaturan `azure.yaml` `module` mereka.

## Konfigurasi: apa yang mengubah apa

`azure.yaml` memilih direktori sumber, bahasa, host, dan modul deploy.
CPU/memori kontainer, ingress, probe, jumlah replika, dan aturan skala didefinisikan
dalam **Bicep**, bukan properti layanan `resources`, `scale`, atau `regions` yang sembarangan.

`azd env set SOME_VALUE ...` menyimpan sebuah nilai secara lokal. Ini hanya mengubah sumber daya yang
dideploy saat sebuah parameter, pemetaan lingkungan, atau hook secara eksplisit menggunakan
nilai tersebut. Contoh ini tidak menggunakan `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`, atau pengaturan canary khusus dari nilai lingkungan azd.
Edit Bicep terkait dan jalankan `azd up` untuk meng-provision ulang dan menjalankan deploy.

Jangan letakkan sumber aplikasi di bawah `infra/`. `project` harus menunjuk ke direktori
sumber yang berisi Dockerfile dan manifest dependensi.

## Pemantauan dan biaya

- `azd monitor --logs` membuka tampilan portal; ini bukan aliran log terminal.
  Gunakan `az containerapp logs show --follow` dengan nama sumber daya yang sebenarnya.
- API sederhana menulis log stdout yang dikumpulkan melalui Container Apps/Log Analytics.
  Sumber daya Application Insights yang disediakan tidak otomatis diinstrumentasikan.
- Gateway microservices menggunakan SDK Application Insights untuk Node.js;
  layanan Python menggunakan distro Microsoft OpenTelemetry yang didukung untuk permintaan Flask,
  dependensi yang didukung, dan log aplikasi setelah string koneksinya ditetapkan.
- Penskalaan hingga nol dapat mengurangi biaya komputasi, tetapi biaya registri dan penyerapan log/penyimpanan
  tetap dapat menimbulkan biaya. Pengaturan default microservices membuat replika tetap berjalan.
  Perkirakan biaya untuk wilayah dan penggunaan Anda di
  [kalkulator harga Azure](https://azure.microsoft.com/pricing/calculator/).

## Pola lanjutan — implementasi yang tidak termasuk

Ini adalah arahan desain, bukan proyek lokal tambahan atau potongan kode copy-and-run:

- **Data persisten dan otentikasi:** gantikan penyimpanan in-memory dan tambahkan
  otentikasi/otorisasi Microsoft Entra ID sebelum produksi.
- **Blue-green/canary:** gunakan mode multi-revisi Container Apps, label revisi,
  bobot lalu lintas, verifikasi kesehatan, dan prosedur rollback.
  Tidak ada konfigurasi azd `deploymentStrategy: canary` dalam contoh ini.
  Lihat [manajemen revisi](https://learn.microsoft.com/azure/container-apps/revisions).
- **Multi-wilayah:** buat lingkungan dan aplikasi terpisah di Bicep dan desain
  pengaturan routing global dan konsistensi data. Daftar layanan `regions`
  bukan mekanisme deploy azd.
- **Queue workers:** tambahkan sumber worker, dependensi, sumber antrian, identitas terkelola
  dengan peran data-plane, dan aturan skala autentikasi. Jangan salin
  jalur `src/worker` kosong dan harapkan proyek yang bisa dijalankan.
- **Dapr:** sediakan komponen, konfigurasikan sidecar, pasang SDK yang sesuai,
  dan terapkan penanganan kesalahan state/pub-sub.
- **Secrets:** gunakan identitas terkelola dan penugasan peran bila memungkinkan. Hanya
  membuat Key Vault tidak otomatis memberikan aplikasi akses atau memuat rahasia.

## Versi dan pemeriksaan regresi lokal

Image-image tersebut menggunakan Node.js 26 LTS dan Python 3.15. Microsoft OpenTelemetry 1.6.0
mendeklarasikan `Python >=3.10` tanpa batas atas; classifier PyPI-nya saat ini
mencantumkan versi hingga 3.14, yang bukan merupakan pengecualian eksplisit untuk 3.15.
Dependensi dikunci ke rilis stabil yang diverifikasi pada 2026-12-10.

• **API Python**: Flask 3.1.3, Werkzeug 3.1.9, dan Gunicorn 27.0.1.
• **Gateway**: Express 5.3.0, Axios 1.22.0, dan Application Insights 3.17.1.
  `npm ci` menggunakan file lock yang telah dikomit dan diperiksa integritasnya.
  Override kompatibilitas mempertahankan exporter `1.0.0-beta.47` dan API OpenTelemetry
  `1.9.1` untuk graph OpenTelemetry 2.x milik SDK; exporter `beta.48` menarik masuk sebuah
  graph 3.x yang tidak kompatibel. Regresi pada SDK yang benar-benar diaktifkan menjaga batas kompatibilitas ini.
• **Telemetri Python**: `microsoft-opentelemetry` 1.6.0 menggantikan yang sudah dihentikan
  `opencensus-ext-azure`. Distribusi stabilnya mencakup instrumentasi
  OpenTelemetry/dan exporter prerelease upstream; ini adalah
  set dependensi paket yang didukung, bukan klaim bahwa setiap paket transitif berstatus GA.
• **Pengambilan image**: setiap aplikasi memiliki identitas terkelola yang ditetapkan pengguna sendiri dengan
  cakupan registri `AcrPull`; kata sandi admin registri dinonaktifkan. Principal yang melakukan deployment
  memerlukan izin untuk membuat penetapan peran selain membuat sumber daya.
  `LegacyRegistryPermissions` secara eksplisit memilih mode RBAC ACR untuk `AcrPull`;
  beralih ke ABAC memerlukan peran repositori yang berbeda.

Ikuti terlebih dahulu perintah pengujian sumber untuk setiap sampel. Kemudian, dari direktori root repositori,
jalankan uji smoke HTTP bersama terhadap **hanya container lokal Anda**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Publikasikan port produk 8000 sebagai port host 8001 untuk pemeriksaan produk langsung.
URL yang tidak disetel akan melewati sampel tersebut. Hentikan hanya container produk Anda, lalu uji penanganan kegagalan
dengan `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
dan perintah unittest yang sama (biarkan `PRODUCT_URL` tidak disetel). Mulai ulang setelahnya.
Pengujian mencakup operasi CRUD nyata, produk hanya-baca, penerusan gateway, dan kegagalan 503 yang telah disanitasi
Tidak diperlukan operasi atau kredensial Azure.

Referensi resmi: [Siklus hidup Python](https://devguide.python.org/versions/),
[Rilis Node.js](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Dukungan API dan runtime Microsoft OpenTelemetry 1.6.0](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[riwayat rilis upstream](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
dan [rekomendasi onboarding Microsoft](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Build Docker secara default menggunakan PyPI publik/npm. Jika lingkungan Anda menggunakan
mirror anonim yang disetujui, teruskan `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` atau
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`. Jangan pernah menaruh kredensial dalam build
argumen, file lock, `.env` file, atau kode sumber yang dikomit. Buat ulang lock npm
dengan `npm install --package-lock-only --omit-lockfile-registry-resolved` agar
feed khusus lingkungan/URL akun tidak tercatat; hash integritas tetap ada.

Templat Bicep menggunakan API stabil:
[Container Apps/lingkungan 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
dan [grup sumber daya 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
Kompilasi lokal tidak membuktikan keberhasilan deployment; bundel tipe Bicep yang lebih lama mungkin
memperingatkan bahwa skema Registry terbaru tidak tersedia.

### Snapshot validasi — 2026-12-10

Image gateway berhasil dibuat di mesin Docker ARM64 lokal
(Node.js 26.15.0). Kedua image Python dibuat ulang dan diuji dengan
`--platform linux/amd64`, yang menjalankan Python 3.15.3. Semua image berjalan sebagai UID 1000. Mirror paket anonim yang disetujui
digunakan karena handshake TLS CDN paket publik gagal di lingkungan
pengujian; pemeriksaan sertifikat tidak dinonaktifkan dan tidak ada versi yang diturunkan.
`azd` menetapkan AMD64 sebagai arsitektur default untuk build image Container Apps; pengujian image lokal bukan
pengganti validasi deployment dan ingest telemetri di Azure.

• **Pengujian sumber**: Flask 5/5, produk 6/6, gateway 8/8 lulus, termasuk
  batas waktu lima detik pada setiap rute produk gateway. Kedua image Python lulus
  `python -m pip check`; gateway `npm ls --omit=dev` tidak melaporkan masalah.
• **Pengujian smoke HTTP**: ketiga suite lulus terhadap kontainer yang dibangun pada
  port loopback yang ditetapkan secara dinamis. Menghentikan hanya kontainer produk
  menghasilkan respons gateway 503 yang disanitasi; memulainya kembali memulihkan respons 200.
  Pengujian saat kontainer dihentikan/dan dimulai kembali sengaja melewatkan dua suite yang tidak terkait.
  Pemeriksaan tumpukan penuh tersebut awalnya menggunakan Python 3.14; setelah memperbarui ke 3.15.3,
  kedua image Python kembali lulus pengujian sumber, pemeriksaan dependensi, dan
  CRUD HTTP Gunicorn/pemeriksaan hanya-baca pada AMD64.
• **Startup telemetri**: exporter konsol dari distro Microsoft yang terpasang
  menghasilkan span permintaan Flask sungguhan secara offline. Ekspor dan penyerapan Azure
  tidak diuji. Pengujian regresi telemetri aktif lanjutan mereproduksi span
  SERVER yang hilang sebelum memperbaiki urutan impor framework. Node juga memerlukan graf dependensi OpenTelemetry yang bersih dan
  kompatibel: versi API campuran sebelumnya menghasilkan provider no-op meski pengujian yang hanya mencakup HTTP lulus. Lock yang telah diperbaiki
  dibangun tanpa peringatan resolusi peer sebelumnya, dan SDK sungguhan
  kini mengekspor permintaan yang ditangkap secara lokal
  serta span dependensi/dengan ID trace yang sama.
• **Infrastruktur**: perintah yang hanya dijalankan secara lokal ini mengompilasi kedua templat utama
  dan modul layanannya menggunakan Bicep 0.48.1:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

Kompiler memberikan peringatan `BCP081` untuk Registry API 2026-11-01 (tipe yang belum tersedia di
bundel kompiler lokal tersebut) dan menawarkan Bicep yang lebih baru; tidak ada alat global yang
diperbarui. `git diff --check -- examples/container-app` lulus. Repositori tersebut
pemeriksa tautan offline memvalidasi ketiga README yang diedit: 15 tautan lokal, nol
kegagalan (dijalankan dalam kontainer sekali pakai karena host tidak memiliki dukungan Markdown).
Tidak ada sumber daya Azure
operasi, deployment cloud, publikasi image, atau verifikasi telemetri langsung
dilakukan untuk sampel ini. Penyediaan/deployment dan propagasi Azure RBAC
tetap menjadi pemeriksaan integrasi yang terpisah.

## Bersihkan

Dari direktori contoh:

```bash
azd down
```

Tinjau prompt penghapusan dan konfirmasi bahwa grup sumber daya khusus telah dihapus.
Jangan gunakan contoh ini sebagai dasar produksi tanpa desain dan pengujian tambahan.

[Indeks contoh](../README.md) · [Halaman kursus](../../README.md) ·
[Dokumentasi Container Apps](https://learn.microsoft.com/azure/container-apps/) ·
[Laporkan masalah](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->