# Dua Perkhidmatan Mikro — Azure Container Apps

**Tahap:** Pertengahan · **Masa:** 45–60 minit termasuk persediaan

Sampel pembelajaran ini melaksanakan **Node.js API Gateway** dan **Perkhidmatan Produk Python hanya-baca**. Kod sumber, Dockerfiles, Bicep, dan konfigurasi azd disertakan.
Ia bukan sistem yang sudah diperkukuh untuk produksi.

## Apa yang akan anda pelajari

- Menggunakan dua perkhidmatan secara berasingan.
- Menggunakan FQDN backend dalaman melalui HTTPS.
- Memastikan respon kejayaan, tidak ditemui, dan perkhidmatan tidak tersedia.
- Memahami telemetri dan sempadan skala bebas.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

Katalog produk mengandungi lima produk tetap dalam ingatan. Tiada **pengendali POST,
PUT, atau DELETE**, pangkalan data, Service Bus, perkhidmatan pesanan/pengguna/pemberitahuan,
C#, atau kod Go. Itu adalah idea pembangunan masa depan, bukan ciri yang disertakan.
Gerbang tidak mengesahkan pengguna; kemasukan dalaman bukan pengganti
untuk kebenaran aplikasi.

## Prasyarat

Lengkapkan [API Flask tunggal](../../../../../examples/container-app/simple-flask-api) dahulu.
Pasang versi stabil terkini azd (keluaran yang disahkan pada 2026-12-10: 1.40.1), Azure CLI,
dan Docker dengan daemon berjalan. Anda memerlukan langganan Azure, sumber
kebenaran penciptaan dan penetapan peranan, serta kuota serantau Container Apps.

```bash
azd version
az version
docker info
azd auth login
az login
```

Gunakan langganan yang sama dalam kedua-dua alat CLI. Arahan di bawah menggunakan Bash.

## Pasang dan sahkan

Dari akar repositori:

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

**Berjaya:** kesihatan 200; daftar 200 dengan **lima** produk; produk 1 ialah Laptop
berharga 999.99 dengan stok 50; produk yang tidak dikenali mengembalikan 404.
Penerangan disertakan dalam respons; cap masa berbeza-beza.

Penyediaan awal menggunakan imej hello-world awam pada port 80 supaya ia tidak cuba
menarik imej yang tidak wujud dari daftar kosong. Modul Bicep khusus perkhidmatan
dan fail parameter menggantikannya dengan imej binaan dan port/probekan aplikasi semasa
`azd deploy`. Parameter utama mengekalkan nama imej yang diterbitkan untuk penyediaan kemudian.

Untuk penyepaduan, input utama kekal `environmentName`, `location`,
`apiGatewayImage`, dan `productServiceImage`. Nilai imej dipautkan kepada
`SERVICE_API_GATEWAY_IMAGE_NAME` dan `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
Parameter perkhidmatan menggunakan `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, dan `PRODUCT_SERVICE_HOST` output. Titik akhir registri
ialah `AZURE_CONTAINER_REGISTRY_ENDPOINT`; titik akhir pengesahan awam ialah
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` ialah URL HTTPS dalaman.
Tiada kelayakan atau parameter peruntukan baharu yang dibekalkan pengguna.

## Perkhidmatan dan rangkaian

| Perkhidmatan | Titik akhir didedahkan | Sumber lalai |
|---|---|---|
| Gerbang | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 replika |
| Produk | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, 1–10 replika |

Kemasukan produk mempunyai `external: false` dan `allowInsecure: false`. Bicep menyuntik
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` ke dalam gerbang. HTTP akan
mengalihkan; HTTPS sepadan dengan kemasukan yang dikonfigurasikan. Nama DNS pendek mesti sepadan dengan
**nama sebenar Container App**, bukan kunci perkhidmatan logik `product-service`.
Jangan cuba memanggil URL dalaman secara terus dari komputer riba anda.

Gateway mempunyai had masa tamat lima saat untuk panggilan produk. ID produk yang tiada
menyebabkan respons 404; kegagalan pengangkutan/kegagalan backend yang lain mengembalikan 503. Gateway
`/health` hanya memeriksa gateway, bukan ketersediaan backend.
Respons tidak mendedahkan alamat backend atau butiran pengecualian. JSON cacat
mengembalikan 400, badan JSON yang terlalu besar mengembalikan 413, dan laluan yang tidak diketahui mengembalikan JSON 404.

## Fail dan konfigurasi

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

Skala, CPU/memori, port, dan probe ditetapkan dalam `infra/app/*.bicep`. Tukar fail
tersebut dan jalankan `azd up` untuk menggunakan infrastruktur dan menyebarkan semula. Tiada
parameter pembolehubah persekitaran `GATEWAY_MAX_REPLICAS` dalam contoh ini.

Untuk perubahan kod sahaja:

```bash
azd deploy product-service
azd deploy api-gateway
```

Imej Node menggunakan Node 26 LTS; imej Python menggunakan Python 3.15, yang memenuhi
keperluan Microsoft OpenTelemetry 1.6.0 `Python >=3.10` yang ditetapkan. Kedua-duanya dijalankan sebagai pengguna bukan root dan mengikat kepada
`0.0.0.0`./Probe Ingress menggunakan port 8080 (gerbang) dan 8000 (produk), masing-masing.
Pengambilan imej peribadi menggunakan identiti terurus berasingan dengan skop pendaftaran `AcrPull`,
bukan kata laluan pentadbir pendaftaran. Akaun pentadbir pendaftaran dinyahdayakan.

Untuk ujian regresi kod sumber, gunakan Python 3.15 dan Node.js 26.12.1 atau versi 26.x yang lebih baharu secara setempat:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Dijangka: enam ujian produk dan lapan keputusan ujian Node lulus. Ujian gerbang
menguji bahagian belakang ujian setempat, termasuk tamat masa, terputus sambungan, ralat 500 bahagian belakang,
404, ID tidak sah, JSON cacat dan input yang terlalu besar. Ujian ini tidak memerlukan
kelayakan Azure. Regresi telemetri yang didayakan turut menguji SDK sebenar dalam proses baharu,
dengan merakam rentang secara setempat dan bukannya menghantarnya ke Azure.
Lihat panduan [ujian versi dan HTTP](../README.md#versions-and-local-regression-checks)
untuk keluaran stabil yang tepat, sumber rasmi dan argumen binaan cermin pakej pilihan.

## Pembangunan tempatan dengan Docker

Jalankan dari direktori contoh ini. Gunakan rangkaian yang ditakrifkan pengguna, **bukan `localhost`
dari satu kontena untuk mencapai yang lain**:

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

Dijangka: lima produk. HTTP hanya digunakan untuk rangkaian Docker tempatan ini.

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

`azd monitor --logs` membuka paparan portal; ia tidak menstrim log terminal.
Node SDK mesti dimulakan **sebelum Express dan Axios dimuatkan**. Application
Insights 3.17.1 menyokong runtime Node.js 26.15.0 yang diuji (enjin Node 26-nya
mempunyai julat `^26.12.1`). Konfigurasi overrides npm sengaja mengekalkan pengeksportnya pada
`1.0.0-beta.47`, selaras dengan kebergantungan Azure Monitor 1.21.0, serta OpenTelemetry API
pada `1.9.1`, dalam julat peer SDK 2.x. Pengeksport `beta.48` memperkenalkan SDK 3.x sebagai
kebergantungan; membenarkan kedua-dua generasi API dalam graf ini menyebabkan ralat pendaftaran
dan pembekal tracer no-op. Kekalkan kekangan keserasian ini sehingga
kemas kini SDK lulus ujian regresi telemetri yang didayakan.
Penggantian instrumentasi HTTP menetapkan `@opentelemetry/instrumentation-http` kepada
`0.222.0` bagi membetulkan [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
Keluaran ini menyamarkan parameter pertanyaan sensitif yang diketahui, seperti kelayakan URL bertandatangan
daripada span permintaan masuk. Ujian regresi telemetri menyemak penyamaran ini
sambil mengekalkan parameter pertanyaan yang tidak sensitif.

SDK Node mengumpulkan permintaan gateway/kebergantungan. Python menggunakan
`microsoft-opentelemetry` distro yang disokong, bukan OpenCensus yang telah ditamatkan. Sebelum Flask dicipta,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
mengkonfigurasi instrumentasi automatik untuk permintaan Flask, instrumentasi kebergantungan yang disokong
dan log aplikasi. Import `Flask` **selepas** panggilan itu:
instrumentor menggantikan `flask.Flask`, jadi yang terdahulu `from flask import Flask`
mengekalkan kelas yang tidak diinstrumentasi walaupun kebergantungan log dan HTTP berfungsi.
Distro membaca
`APPLICATIONINSIGHTS_CONNECTION_STRING` daripada persekitaran, yang disuntik sebagai
rahsia Container Apps oleh Bicep. Tiada pengeksport telemetri dimulakan apabila nilai itu
tiada, jadi ujian setempat berfungsi tanpa talian. Instrumentasi Node dan Python sepatutnya
menyebarkan konteks surih standard; pemasukan data Azure dan korelasi merentas perkhidmatan
masih memerlukan pengesahan semasa pelaksanaan.

Span HTTP SERVER masuk sepatutnya mengisi `requests`; HTTP CLIENT keluar
span mengisi `dependencies`. Python `logger.info` mesej mengisi `traces`,
bukan `requests`, walaupun teksnya menyatakan “Request”. Gateway `console.log`
mesej kekal sebagai log stdout; telemetri konsol tidak didayakan. Persampelan dan
kelewatan pengingesan bermakna jadual ini tidak semestinya mempunyai bilangan baris yang sama.
Runtime yang tidak ditetapkan `OTEL_SERVICE_NAME` menghasilkan peranan sandaran seperti
`unknown_service:python3.15`; perkara ini sahaja tidak bermakna penjejakan permintaan rosak.
Pemboleh ubah runtime itu pada masa ini tidak disuntik oleh Bicep atau dipetakan daripada azd env.

Dalam Application Insights Logs, jana permintaan dan periksa:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Untuk mesej aplikasi Python:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

Benarkan kelewatan pengambilan dan persampelan; jangan jangka kiraan permintaan tepat atau
latensi terjamin. Tiada amaran atau papan pemuka tersuai yang dikonfigurasikan.

## Latihan Praktikal

### Latihan 1: Ubah katalog

**Titik permulaan:** `src/product-service/main.py`.
**Matlamat:** sahkan penyebaran perkhidmatan bebas.
Tukar stok Laptop dari 50 ke 49 dalam senarai tetap `products`, jalankan
`azd deploy product-service`, kemudian minta `${GATEWAY_URL}/api/products/1`.

**Kriteria kejayaan / penyelesaian:** HTTP 200 dengan `"stock":49`. Pulihkan ke 50 dan sebarkan semula.
**Isu biasa:** mengedit gerbang bukannya perkhidmatan yang memiliki katalog.
Ini mengubah data sumber, bukan pangkalan data inventori berterusan.

### Latihan 2: Sahkan konfigurasi replika

**Titik permulaan:** `infra/app/product-service.bicep`.
**Matlamat:** perhatikan perubahan infrastruktur tanpa meneka autoscaling.
Tukar `minReplicas: 1` ke `minReplicas: 2`, jalankan `azd up`, kemudian:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Kriteria kejayaan:** minimum yang dikonfigurasikan ialah 2 dan maksimum kekal 10.
Pulihkan minimum 1 dan jalankan `azd up`.
**Isu biasa:** `azd deploy` sahaja tidak menerapkan perubahan kepada infrastruktur berkongsi yang tidak berkaitan.
Jangan setkan `maxReplicas` ke sifar sebagai simulasi kegagalan.
Ini mengesahkan konfigurasi, bukan ujian beban atau jumlah replika serta-merta yang dijamin.

### Latihan 3: Uji pengendalian perkhidmatan tidak tersedia secara tempatan

**Titik permulaan:** kedua-dua bekas Docker tempatan di atas sedang berjalan.
**Matlamat:** bezakan kegagalan backend daripada produk yang hilang.
Berhentikan hanya bekas produk:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**Kriteria kejayaan:** semasa berhenti, gerbang mengembalikan 503 dengan
`"error":"Product service unavailable"`; selepas mula semula, senarai mengembalikan 200.
Cuba semula selepas kelewatan permulaan yang singkat jika perlu.
**Isu biasa:** menghentikan gerbang menguji kegagalan yang berbeza (tiada tindak balas HTTP).

## Kos dan jurang pengeluaran

Replika minimum lalai memastikan pengiraan berjalan. Pendaftaran dan pemantauan juga menanggung
caj. Tiada jumlah $50/bulan tetap yang disahkan: anggarkan CPU/memori serantau,
jam replika, permintaan, pendaftaran, dan penyimpanan log dalam
[kalkulator harga Azure](https://azure.microsoft.com/pricing/calculator/).
Padamkan sumber pembelajaran dengan segera.

Kerja produksi merangkumi pengesahan/kebenaran, identiti terurus dengan skop terhad,
data kekal, input/pengesahan respons, pengesahan kebolehcerapan,
beban/ujian kegagalan, CI/CD, amaran dan prosedur pemulihan. Menambah pesanan
perkhidmatan, baris gilir atau pangkalan data ialah tugas pelaksanaan yang berasingan, bukannya sesuatu yang telah siap
latihan atau ciri yang sudah tersedia di sini.

## Penyelesaian masalah dan pembersihan

- **Imej tidak ditemui semasa peruntukan pertama:** bootstrap harus menggunakan imej awam;
  sahkan nilai lalai parameter imej utama dan pemetaan modul deployment.
- **Produk 503:** semak log produk, semakan imej dan URL HTTPS dalaman yang disuntik.
- **Laluan tidak dijangka 404:** API produk adalah baca sahaja; sahkan laluan, bukan pengendali CRUD yang tidak wujud.
- **Tiada telemetri:** periksa rentetan sambungan masa jalan tanpa mendedahkannya dan
  benarkan kelewatan pengingesan. Sahkan bahawa pemboleh ubah persekitaran rentetan sambungan
  wujud sebelum permulaan; pelaksanaan setempat sengaja membiarkan telemetri dinyahdayakan.
  Pastikan permulaan SDK dilakukan sebelum import rangka kerja dan pasang fail kunci yang dikomitkan
  dengan `npm ci`; generasi API OpenTelemetry bercampur boleh menyahdayakan secara senyap
  penyedia Node. Log jejak sahaja tidak membuktikan instrumentasi permintaan Flask.

Dari direktori contoh ini:

```bash
azd down
```

Semak arahan pemadaman dan sahkan kumpulan sumber khusus dipadamkan.

[Sebelum: Flask API](../../../../../examples/container-app/simple-flask-api) · [Seterusnya: aplikasi pangkalan data](../../../../../examples/database-app) ·
[Pembangunan AI](../../../docs/chapter-02-ai-development/README.md) ·
[Laman kursus](../../../README.md) · [Laporkan isu](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->