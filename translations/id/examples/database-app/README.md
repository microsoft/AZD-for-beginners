# Flask dan Azure SQL di App Service

**Tingkat:** Menengah · **Waktu:** 30–60 menit setelah prasyarat

Deploy API Flask hanya-baca dengan Azure Developer CLI (`azd`). Contoh ini menggunakan
token Microsoft Entra, bukan kata sandi SQL. Identitas terkelola adalah identitas Azure
yang ditetapkan ke aplikasi Anda; Azure menyediakan kredensialnya.

File **Docker yang sama berjalan secara lokal dan di Linux App Service**. Berbeda dari deployment/ZIP
dari kode sumber, cara ini menginstal driver sistem ODBC Microsoft SQL yang sebenarnya, selain
paket Python. Kata sandi, kunci API, atau kredensial admin registry tidak
diperlukan.

## Yang akan Anda pelajari

Anda akan menyediakan infrastruktur, menginisialisasi database sebagai administrator
deployment, lalu menjalankan API sebagai identitas hanya-baca yang terpisah.

Anda juga akan membedakan produk yang tidak ditemukan (404) dari gangguan database (503 pada
endpoint kesiapan), serta menjalankan pengujian lokal tanpa langganan Azure.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Sumber daya: grup sumber daya khusus, paket App Service Linux B1, Web App kontainer,
Azure Container Registry Basic, identitas terkelola yang ditetapkan pengguna, server SQL yang hanya menggunakan Entra,
database SQL Basic 2-GB, Application Insights, dan Log Analytics.

## Prasyarat

Untuk deployment, instal alat-alat berikut. Docker harus menjalankan kontainer Linux.
Python di host hanya menjalankan hook deployment pustaka standar; Python tersebut tidak memerlukan
Flask, pyodbc, atau driver ODBC yang diinstal secara lokal.

Gunakan **akun, tenant, dan langganan Azure yang sama** untuk `az` dan `azd`.
Templat default mengharapkan pengguna deployment manusia, bukan service principal CI.

• **Azure Developer CLI:** Stabil `azd` **1.40.1 atau yang lebih baru**, dengan dukungan deployment kontainer App Service.
• **Azure CLI:** Masuk dengan identitas yang dapat dijadikan administrator Entra SQL.
• **Docker:** Membangun dan menjalankan kontainer Linux `amd64` , termasuk pada mesin pengembangan ARM.
• **Python:** Python 3.10+ di host untuk hook; image aplikasi menggunakan **3.15.3**, rilis stabil terbaru yang diverifikasi pada 2026-12-10.
• **PowerShell 7:** Diperlukan untuk hook azd di Windows. Hook POSIX menggunakan `sh` dan `python3`.
• **Izin Azure:** Pembuatan sumber daya ditambah `Microsoft.Authorization/roleAssignments/write`, misalnya Contributor dan Role Based Access Control Administrator pada cakupan deployment. Provisioning menetapkan AcrPull dengan cakupan ACR untuk aplikasi dan AcrPush untuk pihak yang melakukan deployment.
• **Jaringan:** Ketahui alamat IPv4 publik keluar mesin Anda. VPN atau proxy perusahaan dapat mengubah alamat yang dilihat SQL.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Dependensi Python dipatok ke rilis stabil yang diperiksa pada 2026-12-10:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1, dan
microsoft-opentelemetry 1.6.0. Image menggunakan Debian 13 (Trixie), yang didukung oleh
Microsoft ODBC Driver 18, serta menginstal `msodbcsql18` paket terkini dari repositori Debian 13
Microsoft. Proses build menerima EULA driver tersebut.
Build Docker menggunakan indeks PyPI publik secara default; `PYTHON_PACKAGE_INDEX` adalah
argumen build opsional untuk mirror paket HTTPS tepercaya milik organisasi.
Jangan pernah menaruh kredensial mirror dalam argumen build.

## Deploy dan inisialisasi

Perintah berikut menggunakan PowerShell dari root repositori. Berikan alamat IPv4 publik Anda secara pribadi; jangan tempelkan informasi akun atau token ke
Git, issue, atau log.
azd `azd` menyimpan nilai lingkungan di dalam direktori `.azure`
yang diabaikan.

Provisioning mengubah sumber daya Azure dan membuat penetapan peran yang didokumentasikan.
Tinjau templat dan implikasi biayanya sebelum menjalankannya.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Pilih wilayah yang didukung saat diminta. `AZURE_PRINCIPAL_ID`Pengguna
yang diberikan oleh azd menjadi administrator Entra SQL. Autentikasi kata sandi SQL dinonaktifkan.
Provisioning menyisakan referensi image kontainer yang tertunda; situs baru mulai menyajikan
aplikasi setelah `azd deploy` membangun, mendorong, dan memilih imagenya.

Hook `postprovision` tersebut:

1. Membangun salinan image aplikasi lokal dengan tag unik.
2. Mendapatkan token akses dengan cakupan SQL dari sesi Azure CLI Anda, menggunakan langganan yang
   telah disediakan.
3. Meneruskan token tersebut ke kontainer berumur singkat melalui **stdin**, bukan argumen perintah,
   file lingkungan, lapisan image, atau output deployment.
4. Membuat `dbo.products` dan mengisi lima baris hanya jika tabel masih kosong.
5. Membuat pengguna database contained untuk identitas terkelola aplikasi dan memberikan izin
   **SELECT pada `dbo.products` hanya**. Pembuatan eksplisit berbasis SID menghindari keharusan memiliki izin
   membaca direktori untuk identitas server SQL. Untuk `TYPE = E`
   identitas terkelola, SID ini mengodekan **ID klien**, identitas tersebut, bukan
   ID/principal objeknya. Hook membaca `WEB_IDENTITY_CLIENT_ID`; aplikasi memilih
   identitas yang sama melalui `AZURE_CLIENT_ID`. ID principal tetap benar untuk
   penetapan peran Azure, tetapi tidak boleh digunakan untuk SID SQL ini.
6. Melakukan commit secara atomik, atau rollback jika gagal, lalu menghapus kontainer dan image bertag uniknya. Kunci aplikasi transaksional menyerialisasi proses bootstrap.
   Kepemilikan transaksi tetap berada pada ODBC
   dan (`autocommit=False` ; tidak ada SQL eksplisit
   `commit()`/`rollback()`)yang ditambahkan di atasnya. `BEGIN TRANSACTION` Keberhasilan dicatat hanya setelah commit dan penutupan koneksi selesai.
   Aplikasi tidak pernah menginisialisasi skema atau mengisi data saat startup dan tidak memiliki izin tulis DDL

tulis/. Gunicorn hanya melayani permintaan. Bootstrap mencoba ulang sebentar hingga SQL siap.
Jika gagal, periksa identitas CLI, administrator Entra SQL, dan alamat firewall Anda,
lalu coba lagi:
Menghapus

```powershell
azd hooks run postprovision
azd deploy
```

atau mengganti identitas aplikasi tidak secara otomatis memetakan ulang pengguna SQL yang sudah ada: bootstrap gagal agar administrator dapat meninjau pengguna tersebut terlebih dahulu./Migrasi dari versi contoh lama yang berbasis kata sandi harus menggunakan
lingkungan azd baru
mengonversi autentikasi dan pengguna server yang sudah ada
**merupakan migrasi administratif terpisah.**; Memverifikasi API yang di-deploy
Setelah deployment, panggil endpoint di bawah. API tidak memiliki UI browser atau rute tulis.

## Tabel kosong tetap valid; pada database yang belum disentuh, Anda akan melihat lima

produk.
memeriksa apakah aplikasi dapat membuat kueri ke tabel
produk yang sebenarnya

`/health` bukan sekadar **membuka koneksi. Karena itu, pemeriksaan ini mendeteksi skema yang hilang dan izin SELECT yang hilang**, serta kegagalan koneksi.
Hasil yang diharapkan: home 200; health 200 dengan
; lima produk; harga Laptop

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

1299.99; ID yang tidak ada 404. Kegagalan database mengembalikan health 503 dan query 500, `status: healthy`dengan pesan kesalahan umum yang tidak membocorkan detail akun koneksi.
Validasi lokal tanpa Azure
Perintah ini membangun runtime sesungguhnya dan menjalankan pengujian unit pustaka standar./Pengujian memalsukan koneksi SQL dan kredensial,

## bukan

perutean Flask atau serialisasi respons. Login Azure, layanan SQL, rahasia, atau tujuan telemetri
tidak diperlukan. **Fixture HTTP di bawah secara eksplisit menggunakan** SQL tiruan
dan memverifikasi Gunicorn serta kontrak HTTP, bukan autentikasi Azure SQL atau sintaks SQL. File pengujian tidak disertakan
dalam image aplikasi.

Untuk pemeriksaan cepat HTTP lokal langsung, pilih nama kontainer unik dan port yang belum digunakan: **Tunggu sebentar hingga Gunicorn mulai berjalan sebelum mengirim permintaan. Untuk memeriksa kegagalan,**: jalankan image seperti biasa
tanpa pengaturan SQL
tetap 200 dan

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

mengembalikan 503. Sengaja tidak ada tombol runtime yang mengaktifkan database palsu.

```powershell
$Name = "database-app-mock-$([guid]::NewGuid().ToString('N').Substring(0,12))"
docker run -d --platform linux/amd64 --name $Name -p 127.0.0.1:18080:8000 `
  --mount "type=bind,source=$Sample\tests,target=/tests,readonly" `
  database-app:local gunicorn --bind 0.0.0.0:8000 --pythonpath /app `
  --chdir /tests mock_wsgi:application
try {
    curl.exe --fail-with-body http://127.0.0.1:18080/health
    curl.exe --fail-with-body http://127.0.0.1:18080/products
} finally {
    docker rm -f $Name
}
```

Kompilasi infrastruktur tanpa provisioning:
Pengembangan lokal dengan SQL sungguhan **Gunakan Python 3.15 yang terinstal dan Microsoft ODBC Driver 18 untuk pengembangan native.**: `/` Aplikasi menggunakan identitas Azure CLI Anda jika `/health`
tidak disetel. Azure menetapkan

variabel itu ke identitas terkelola yang ditetapkan di kontainer yang di-deploy.

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Masuk sebagai administrator Entra SQL yang disediakan, atau minta administrator

membuat pengguna pengembang terpisah dengan izin database yang sesuai. Pastikan
aturan firewall pengembang cocok dengan alamat keluar Anda saat ini. `AZURE_CLIENT_ID` adalah referensi,
tidak dimuat secara otomatis

Aplikasi membangun string koneksi terenkripsi dari pengaturan nama host
dan database yang terpisah, lalu memberikan
token akses Entra baru untuk setiap koneksi. Pooling ODBC dinonaktifkan agar

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` koneksi tertutup yang diautentikasi dengan token tidak digunakan kembali secara tak terduga. **Pemantauan dan pemecahan masalah**. Aplikasi menggunakan
Microsoft OpenTelemetry Distro/yang kini direkomendasikan oleh
Microsoft Learn untuk instrumentasi Python baru dan migrasi OpenCensus.
Inisialisasi dilakukan sebelum Flask dan hanya memilih

## logger yang disebutkan namanya.

Pengaturan Application Insights disediakan melalui infrastruktur; string koneksi tidak di-commit **atau dicetak sebagai output deployment.**, Telemetri permintaan Flask otomatis dan log aplikasi bernama diaktifkan jika
tersedia. Ini
tidak `database_app` mengonfigurasi
audit SQL, span dependensi SQL, pemberitahuan, atau jaringan privat. Pengujian lokal
membiarkan telemetri dinonaktifkan. Jangan menginisialisasi distro Microsoft dan Azure Monitor

secara bersamaan dalam proses yang sama, atau mengaktifkan instrumentasi otomatis App Service duplikat.
`APPLICATIONINSIGHTS_CONNECTION_STRING` Setelah mengirim permintaan, periksa Logs di Application Insights dan perhitungkan jeda ingest: **Deployment image gagal** Periksa versi azd, Docker, output endpoint ACR, dan propagasi penetapan peran registry. Coba lagi
setelah propagasi; jangan aktifkan kata sandi admin registry.
Kesalahan ODBC
Image menginstal Driver 18 dan

. Pengembangan native memerlukan driver terdukung yang sama; menginstal pyodbc saja tidak cukup.

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Bootstrap gagal:** Pastikan identitas CLI dan langganan cocok dengan azd, periksa `azd deploy` , lalu jalankan ulang hook. Hook ini sengaja menyembunyikan pengecualian mentah kredensial
• **dari driver.:** Kegagalan hanya melaporkan SQLSTATE dan kode kesalahan SQL numerik, tidak pernah `libgssapi-krb5-2`pesan dari driver. SQLSTATE
• **dengan kode SQL:** menandakan penolakan firewall SQL. `SQL_CLIENT_IP`Layanan echo-IP HTTPS yang diakses melalui proxy dapat melaporkan IP publik yang berbeda/dari alamat keluar yang digunakan oleh koneksi SQL
  TDS. Verifikasi alamat egress klien
  SQL yang sebenarnya secara pribadi dan izinkan hanya alamat IPv4 yang tepat itu; `42000` jangan pernah memperluas firewall ke semua alamat klien untuk pemecahan masalah. `40615` Health 503
  Periksa skema, SID pengguna contained, pemberian izin SELECT, dan firewall SQL. Jangan pernah menonaktifkan verifikasi TLS untuk mengakali kesalahan koneksi.
  Log runtime hanya berisi SQLSTATE dan kode SQL numerik. Untuk kegagalan login,/pastikan SID SQL mengodekan
  ID klien
  identitas terkelola yang dipilih.
• **Bootstrap sengaja menolak pengguna yang sudah ada dengan SID berbeda; administrator:** harus meninjau dan membuat ulang pengguna contoh tersebut, bukan memetakan ulangnya
  secara diam-diam.
  Perubahan skema **Perbarui migrasi bootstrap administratif**.
  dan jalankan ulang hook.
  saja memang tidak dapat mengubah skema.
  Latihan, biaya, dan pembersihan
• **Coba ID produk yang tidak ada, lalu ubah harga produk menjadi nol melalui SQL Query:** Editor sebagai administrator./seharusnya mengembalikan `azd deploy` , bukan

## Pulihkan harga semula setelahnya. Jangan berlatih menggunakan data produksi.

App Service B1, SQL Basic, dan ACR Basic menimbulkan biaya berkelanjutan; ingest dan penyimpanan Log Analytics
dapat menambah biaya. Menghentikan aplikasi web tidak menghentikan biaya paket App Service. `/products/1` Lihat `0.0`kalkulator harga `null`.
Jalan pintas untuk pembelajaran

Jaringan publik SQL diaktifkan.
mengizinkan lalu lintas yang berasal dari Azure dari langganan pelanggan lain, selain dari
aplikasi ini, dan tetap tunduk pada otorisasi Entra. [mengizinkan](https://azure.microsoft.com/pricing/calculator/).

**satu IP yang Anda berikan dan menyimpannya agar pengembangan lokal tetap berfungsi saat bootstrap dijalankan ulang.:** Hapus aturan tersebut saat tidak lagi diperlukan, atau hapus seluruh contoh dengan azd. `AllowAzureServices`
Produksi juga memerlukan autentikasi API, jaringan privat dengan cakupan
terbatas, migrasi formal `DeveloperBootstrap` pemeriksaan observabilitas, pencadangan
pengujian pemulihan, dan pembaruan dependensi./Tinjau perintah penghapusan dan hapus hanya sumber daya khusus milik contoh ini.
Hapus image pengujian lokal Anda sendiri dengan
Referensi resmi/Implementasi ini ditinjau berdasarkan sumber-sumber berikut pada
2026-12-10./Deployment cloud, autentikasi Entra,

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

izin, dan ingest telemetri tetap
memerlukan langganan sungguhan untuk diverifikasi; mock lokal tidak membuktikan hal-hal tersebut. `docker image rm database-app:local`.

## Rilis stabil Python

Microsoft OpenTelemetry: penyiapan Python **2026-12-10**.
Sumber Microsoft OpenTelemetry Distro/Kontainer App Service dengan azd
Hook azd

• [ODBC Driver 18 di Linux](https://www.python.org/downloads/)
• [Token akses Entra ODBC](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [CREATE USER dengan SID dan TYPE](https://github.com/microsoft/opentelemetry-distro-python)
• [Konfigurasi Entra Azure SQL](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [Referensi](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [Referensi](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [Referensi](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [Referensi](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Referensi](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Contoh kontainer](../../../../examples/container-app) · [Beranda kursus](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->