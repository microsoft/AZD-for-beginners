# Mikroservis Dua Layanan — Azure Container Apps

**Level:** Menengah · **Waktu:** 45–60 menit termasuk pengaturan

Contoh pembelajaran ini mengimplementasikan **Node.js API Gateway** dan **Layanan Produk Python hanya-baca**. Sumber, Dockerfiles, Bicep, dan konfigurasi azd disertakan.
Ini bukan sistem yang sudah diproduksi dan diperkuat.

## Apa yang akan Anda pelajari

- Men-deploy dua layanan secara independen.
- Menggunakan backend FQDN internal melalui HTTPS.
- Memverifikasi respon sukses, tidak ditemukan, dan layanan tidak tersedia.
- Memahami telemetry dan batasan penskalaan independen.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

Katalog produk berisi lima produk tetap dalam memori. Tidak ada **penangan POST,
PUT, atau DELETE**, database, Service Bus, layanan order/user/notifikasi,
kode C#, atau Go. Itu adalah ide pengembangan masa depan, bukan fitur yang disertakan.
Gateway tidak mengautentikasi pengguna; ingress internal bukan pengganti
untuk otorisasi aplikasi.

## Prasyarat

Selesaikan [API Flask tunggal](../../../../../examples/container-app/simple-flask-api) terlebih dahulu.
Instal azd stabil terkini (rilis tervalidasi pada 2026-12-10: 1.40.1), Azure CLI,
dan Docker dengan daemon yang berjalan. Anda memerlukan langganan Azure, sumber daya
pembuatan dan penetapan peran, serta kuota regional Container Apps.

```bash
azd version
az version
docker info
azd auth login
az login
```

Gunakan langganan yang sama di kedua alat CLI. Perintah di bawah menggunakan Bash.

## Deploy dan verifikasi

Dari root repositori:

```bash
cd examples/container-app/microservices
azd env new microservices-demo
azd up
GATEWAY_URL=$(azd env get-value API_GATEWAY_URL)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
GATEWAY_NAME=$(azd env get-value API_GATEWAY_NAME)
PRODUCT_NAME=$(azd env get-value PRODUCT_SERVICE_NAME)

curl --fail-with-body "${GATEWAY_URL}/health"
curl --fail-with-body "${GATEWAY_URL}/api/products"
curl --fail-with-body "${GATEWAY_URL}/api/products/1"
curl -i "${GATEWAY_URL}/api/products/999"
```

**Sukses:** health 200; list 200 dengan **lima** produk; produk 1 adalah Laptop
dengan harga 999.99 dan stok 50; produk tidak dikenal mengembalikan 404.
Deskripsi termasuk dalam respons; cap waktu bervariasi.

Provision awal menggunakan gambar hello-world publik di port 80 jadi tidak mencoba
menarik gambar yang tidak ada dari registry kosong. Modul Bicep khusus layanan
dan file parameter menggantikannya dengan gambar hasil build dan port/probe aplikasi selama
`azd deploy`. Parameter utama mempertahankan nama gambar yang dipublikasikan untuk provisioning nanti.

Untuk integrasi, input utama tetap `environmentName`, `location`,
`apiGatewayImage`, dan `productServiceImage`. Nilai gambar terikat ke
`SERVICE_API_GATEWAY_IMAGE_NAME` dan `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
Parameter layanan menggunakan `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, dan `PRODUCT_SERVICE_HOST` keluaran. Titik akhir registri
adalah `AZURE_CONTAINER_REGISTRY_ENDPOINT`; titik akhir verifikasi publik adalah
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` adalah URL HTTPS internal.
Tidak ada kredensial atau parameter penyediaan baru yang diberikan pengguna.

## Layanan dan jaringan

| Layanan | Endpoint terbuka | Sumber daya default |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 replika |
| Product | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, 1–10 replika |

Ingress produk memiliki `external: false` dan `allowInsecure: false`. Bicep menyuntikkan
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` ke gateway. HTTP akan
mengalihkan; HTTPS cocok dengan ingress yang dikonfigurasi. Nama DNS singkat harus cocok dengan
**nama Container App sebenarnya**, bukan kunci layanan logis `product-service`.
Jangan coba panggil URL internal langsung dari laptop Anda.

Gateway memiliki batas waktu lima detik untuk panggilan produk. ID produk yang tidak ditemukan
menghasilkan 404; kegagalan transportasi/kegagalan backend lainnya mengembalikan 503. Gateway
`/health` hanya memeriksa gateway, bukan ketersediaan backend.
Respons tidak mengekspos alamat backend atau detail pengecualian. JSON yang tidak valid
mengembalikan 400, isi JSON yang terlalu besar mengembalikan 413, dan rute yang tidak dikenal mengembalikan JSON 404.

## File dan konfigurasi

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/abbreviations.json
infra/core/container-apps-environment.bicep
infra/core/monitor.bicep
infra/app/api-gateway.bicep
infra/app/api-gateway.parameters.json
infra/app/product-service.bicep
infra/app/product-service.parameters.json
src/api-gateway/{app.js,app.test.js,telemetry.test.js,package.json,package-lock.json,Dockerfile}
src/product-service/{main.py,requirements.txt,Dockerfile}
```

Skala, CPU/memori, port, dan probe diatur di `infra/app/*.bicep`. Ubah file tersebut
dan jalankan `azd up` untuk menerapkan infrastruktur dan menyebarkan ulang. Tidak ada
parameter variabel lingkungan `GATEWAY_MAX_REPLICAS` dalam contoh ini.

Untuk perubahan hanya kode:

```bash
azd deploy product-service
azd deploy api-gateway
```

Image Node menggunakan Node 26 LTS; image Python menggunakan Python 3.15, yang memenuhi
yang ditetapkan oleh Microsoft OpenTelemetry 1.6.0 sebagai `Python >=3.10` persyaratan.
`0.0.0.0`. Probe Ingress/menggunakan port 8080 (gateway) dan 8000 (produk), masing-masing.
Pengambilan image privat menggunakan identitas terkelola terpisah dengan cakupan registri `AcrPull`,
bukan kata sandi admin registri. Akun admin registri dinonaktifkan.

Untuk pengujian regresi kode sumber, gunakan Python 3.15 dan Node.js 26.12.1 atau versi 26.x yang lebih baru secara lokal:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Hasil yang diharapkan: enam pengujian produk dan delapan hasil pengujian Node lulus. Pengujian Gateway
menguji backend pengujian lokal, termasuk timeout, terputusnya koneksi, backend 500,
404, ID yang tidak valid, JSON yang tidak valid, dan input yang terlalu besar. Pengujian ini tidak memerlukan kredensial Azure.
Regresi telemetri yang diaktifkan juga menguji SDK yang sebenarnya dalam proses baru, dengan menangkap span secara lokal
alih-alih mengirimkannya ke Azure.
Lihat [panduan pengujian versi dan HTTP](../README.md#versions-and-local-regression-checks)
untuk mengetahui rilis stabil yang tepat, sumber resmi, dan argumen build pencerminan paket opsional.

## Pengembangan lokal dengan Docker

Jalankan dari direktori contoh ini. Gunakan jaringan yang ditentukan pengguna, **bukan `localhost`
dari satu kontainer untuk mengakses kontainer lain**:

```bash
docker network create azd-microservices-demo
docker build -t local-product ./src/product-service
docker build -t local-gateway ./src/api-gateway
docker run -d --name azd-product --network azd-microservices-demo \
  -p 127.0.0.1:8001:8000 local-product
docker run -d --name azd-gateway --network azd-microservices-demo \
  -p 127.0.0.1:8080:8080 -e PRODUCT_SERVICE_URL=http://azd-product:8000 local-gateway
curl --fail-with-body http://localhost:8080/api/products
```

Diharapkan: lima produk. HTTP hanya digunakan untuk jaringan Docker lokal ini.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## Pemantauan

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` membuka tampilan portal; tidak mengalirkan log terminal.
SDK Node harus dimulai **sebelum Express dan Axios dimuat**. Application
Insights 3.17.1 mendukung runtime Node.js 26.15.0 yang telah diuji (mesin Node 26-nya
rentangnya adalah `^26.12.1`). Override npm sengaja mempertahankan eksporternya pada
`1.0.0-beta.47`, sesuai dengan dependensi Azure Monitor 1.21.0, dan API OpenTelemetry
pada `1.9.1`, yang berada dalam rentang peer SDK 2.x. Eksporter `beta.48` memperkenalkan dependensi SDK 3.x
dependensi; mengizinkan kedua generasi API dalam graf ini menyebabkan kesalahan registrasi
dan penyedia pelacak no-op. Pertahankan batasan kompatibilitas ini hingga
pembaruan SDK lolos uji regresi telemetri aktif.
Override instrumentasi HTTP menetapkan versi `@opentelemetry/instrumentation-http` ke
`0.222.0` untuk memperbaiki [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
Rilis ini menyamarkan parameter kueri sensitif yang diketahui, seperti kredensial URL bertanda tangan
dari span permintaan masuk. Uji regresi telemetri memeriksa penyamaran ini
sekaligus mempertahankan parameter kueri yang tidak sensitif.

SDK Node mengumpulkan permintaan gateway/dependensi. Python menggunakan distro yang didukung
`microsoft-opentelemetry` bukan OpenCensus yang sudah dihentikan. Sebelum Flask dibuat,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
mengonfigurasi instrumentasi permintaan Flask otomatis, instrumentasi dependensi yang didukung
instrumentasi, dan log aplikasi. Impor `Flask` **setelah** pemanggilan tersebut:
instrumentor mengganti `flask.Flask`, sehingga yang lebih awal `from flask import Flask`
mempertahankan kelas yang tidak terinstrumentasi meskipun logging dan dependensi HTTP berfungsi.
Distro membaca
`APPLICATIONINSIGHTS_CONNECTION_STRING` dari lingkungan, disuntikkan sebagai sebuah
rahasia Container Apps oleh Bicep. Tidak ada eksportir telemetri yang dijalankan saat nilai tersebut
tidak ada, sehingga pengujian lokal dapat berjalan luring. Instrumentasi Node dan Python seharusnya
meneruskan konteks trace standar; penyerapan Azure dan korelasi lintas layanan
tetap memerlukan verifikasi penerapan.

Span HTTP SERVER masuk seharusnya mengisi `requests`; HTTP CLIENT keluar
span mengisi `dependencies`. Python `logger.info` pesan mengisi `traces`,
tidak `requests`, bahkan ketika teksnya menyatakan “Request”. Gateway `console.log`
pesan tetap berupa log stdout; telemetri konsol tidak diaktifkan. Pengambilan sampel dan
keterlambatan penyerapan berarti tabel-tabel ini belum tentu memiliki jumlah baris yang sama.
Runtime yang tidak disetel `OTEL_SERVICE_NAME` menghasilkan peran fallback seperti
`unknown_service:python3.15`; ini saja tidak berarti pelacakan permintaan rusak.
Variabel runtime tersebut saat ini tidak diinjeksi oleh Bicep atau dipetakan dari azd env.

Di Application Insights Logs, buat permintaan dan periksa:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Untuk pesan aplikasi Python:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

Berikan waktu keterlambatan untuk pengambilan data dan pengambilan sampel; jangan mengharapkan jumlah permintaan yang tepat atau
latensi yang dijamin. Tidak ada peringatan atau dasbor kustom yang dikonfigurasi.

## Latihan Praktis

### Latihan 1: Modifikasi katalog

**Titik mulai:** `src/product-service/main.py`.
**Tujuan:** memverifikasi penyebaran layanan independen.
Ubah stok Laptop dari 50 menjadi 49 dalam daftar `products` yang tetap, jalankan
`azd deploy product-service`, lalu minta `${GATEWAY_URL}/api/products/1`.

**Kriteria keberhasilan / solusi:** HTTP 200 dengan `"stock":49`. Kembalikan ke 50 dan sebarkan ulang.
**Masalah umum:** mengedit gateway alih-alih layanan yang memiliki katalog.
Ini mengubah data sumber, bukan basis data inventaris yang persisten.

### Latihan 2: Verifikasi konfigurasi replika

**Titik mulai:** `infra/app/product-service.bicep`.
**Tujuan:** mengamati perubahan infrastruktur tanpa menebak autoscaling.
Ubah `minReplicas: 1` menjadi `minReplicas: 2`, jalankan `azd up`, kemudian:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Kriteria keberhasilan:** minimum yang dikonfigurasi adalah 2 dan maksimum tetap 10.
Kembalikan minimum ke 1 dan jalankan `azd up`.
**Masalah umum:** `azd deploy` saja tidak menerapkan perubahan pada infrastruktur bersama yang tidak terkait.
Jangan atur `maxReplicas` ke nol sebagai simulasi kegagalan.
Ini memverifikasi konfigurasi, bukan pengujian beban atau jumlah replika instan yang dijamin.

### Latihan 3: Uji penanganan layanan tidak tersedia secara lokal

**Titik mulai:** kedua kontainer Docker lokal di atas sedang berjalan.
**Tujuan:** membedakan kegagalan backend dari produk yang hilang.
Hentikan hanya kontainer produk:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**Kriteria keberhasilan:** saat dihentikan, gateway mengembalikan 503 dengan
`"error":"Product service unavailable"`; setelah restart, daftar kembali mengembalikan 200.
Coba ulang setelah jeda startup singkat jika perlu.
**Masalah umum:** menghentikan gateway menguji kegagalan yang berbeda (tidak ada respons HTTP).

## Biaya dan kesenjangan produksi

Replika minimum default menjaga komputasi tetap berjalan. Registry dan monitoring juga menimbulkan
biaya. Tidak ada total tetap $50/bulan yang tervalidasi: perkiraan CPU/memori regional,
jam replika, permintaan, registry, dan retensi log di
[Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/).
Hapus sumber belajar dengan segera.

Pekerjaan produksi mencakup autentikasi/otorisasi, identitas terkelola dengan cakupan terbatas,
data persisten, input/validasi respons, verifikasi observabilitas,
beban/pengujian kegagalan, CI/CD, peringatan, dan prosedur pemulihan. Menambahkan sebuah pesanan
layanan, antrean, atau basis data merupakan tugas implementasi terpisah, bukan latihan yang sudah selesai
atau fitur yang sudah tersedia di sini.

## Pemecahan masalah dan pembersihan

- **Gambar tidak ditemukan saat penyediaan pertama:** proses bootstrap seharusnya menggunakan image publik;
  verifikasi nilai default parameter image utama dan pemetaan modul deployment.
- **Produk 503:** periksa log produk, revisi image, dan URL HTTPS internal yang disisipkan.
- **Jalur tidak terduga 404:** API produk bersifat hanya-baca; verifikasi rutenya, bukan handler CRUD yang tidak ada.
- **Tidak ada telemetri:** periksa string koneksi runtime tanpa mengeksposnya dan
  tunggu penyerapan data. Pastikan variabel lingkungan string koneksi
  tersedia sebelum startup; proses lokal sengaja membiarkan telemetri dinonaktifkan.
  Pastikan startup SDK dilakukan sebelum impor framework dan instal file lock yang telah dikomit
  menggunakan `npm ci`; generasi API OpenTelemetry yang bercampur dapat secara diam-diam menonaktifkan
  provider Node. Log trace saja tidak membuktikan instrumentasi permintaan Flask.

Dari direktori contoh ini:

```bash
azd down
```

Tinjau permintaan penghapusan dan verifikasi grup sumber daya khusus telah dihapus.

[Sebelumnya: Flask API](../../../../../examples/container-app/simple-flask-api) · [Berikutnya: aplikasi basis data](../../../../../examples/database-app) ·
[Pengembangan AI](../../../docs/chapter-02-ai-development/README.md) ·
[Beranda kursus](../../../README.md) · [Laporkan masalah](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->