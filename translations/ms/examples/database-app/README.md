# Flask dan Azure SQL di App Service

**Tahap:** Pertengahan · **Masa:** 30–60 minit selepas prasyarat

Sebarkan API Flask baca sahaja dengan Azure Developer CLI (`azd`). Sampel ini menggunakan
token Microsoft Entra dan bukannya kata laluan SQL. Identiti terurus ialah identiti Azure
yang diberikan kepada aplikasi anda; Azure membekalkan kelayakannya.

Fail Docker yang **sama berjalan secara setempat dan dalam Linux App Service**. Tidak seperti sumber/ZIP
pelaksanaan, ini memasang pemacu sistem ODBC Microsoft SQL yang sebenar serta
pakej Python. Tiada kata laluan, kunci API atau bukti kelayakan pentadbir pendaftaran
diperlukan.

## Apa yang anda akan pelajari

Anda akan menyediakan infrastruktur dan memulakan pangkalan data sebagai pentadbir pelaksanaan
kemudian menjalankan API sebagai identiti baca sahaja yang berasingan.

Anda juga akan membezakan produk yang tiada (404) daripada gangguan pangkalan data (503 pada
endpoint kesediaan), dan menjalankan ujian setempat tanpa langganan Azure.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Sumber: kumpulan sumber khusus, pelan App Service Linux B1, Aplikasi Web kontena,
Azure Container Registry Asas, identiti terurus yang ditetapkan pengguna, SQL sahaja Entra
server, pangkalan data SQL Asas 2-GB, Application Insights dan Log Analytics.

## Prasyarat

Untuk pelaksanaan, pasang alat di bawah. Docker mesti menjalankan kontena Linux.
Python hos hanya menjalankan hook pelaksanaan pustaka standard; ia tidak memerlukan
Flask, pyodbc atau pemacu ODBC yang dipasang secara setempat.

Gunakan **akaun Azure, penyewa dan langganan yang sama** untuk `az` dan `azd`.
Templat lalai menjangkakan pengguna manusia untuk deployment, bukannya service principal CI.

• **Azure Developer CLI:** Stabil `azd` **1.40.1 atau lebih baharu**, dengan sokongan penggunaan kontena App Service.
• **Azure CLI:** Log masuk dengan identiti yang boleh menjadi pentadbir SQL Entra.
• **Docker:** Bina dan jalankan Linux `amd64` kontena, termasuk pada mesin pembangunan ARM.
• **Python:** Python 3.10+ pada hos untuk cangkuk; imej aplikasi menggunakan **3.15.3**, keluaran stabil terkini yang disahkan pada 2026-12-10.
• **PowerShell 7:** Diperlukan untuk cangkuk azd Windows. Cangkuk POSIX menggunakan `sh` dan `python3`.
• **Kebenaran Azure:** Penciptaan sumber serta `Microsoft.Authorization/roleAssignments/write`, contohnya Contributor dan Role Based Access Control Administrator pada skop penggunaan. Peruntukan memberikan AcrPull yang terhad kepada ACR kepada aplikasi dan AcrPush kepada pihak yang melakukan penggunaan.
• **Rangkaian:** Ketahui alamat IPv4 keluar awam mesin anda. VPN atau proksi korporat mungkin mengubah alamat yang dilihat oleh SQL.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Kebergantungan Python dikunci kepada keluaran stabil yang disemak pada 2026-12-10:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1, dan
microsoft-opentelemetry 1.6.0. Imej ini menggunakan Debian 13 (Trixie), yang disokong oleh
Microsoft ODBC Driver 18, dan memasang versi semasa `msodbcsql18` pakej daripada
repositori Debian 13 Microsoft. Pembinaan menerima EULA pemacu tersebut.
Binaan Docker menggunakan indeks PyPI awam secara lalai; `PYTHON_PACKAGE_INDEX` ialah satu
argumen binaan pilihan untuk cermin pakej HTTPS dipercayai organisasi.
Jangan sekali-kali meletakkan kelayakan cermin dalam argumen binaan.

## Gunakan dan mulakan

Perintah berikut menggunakan PowerShell dari akar repositori. Sediakan sendiri
alamat IPv4 awam anda secara peribadi; jangan tampal maklumat akaun atau token ke dalam
Git, isu atau log. `azd` menyimpan nilai persekitaran di lokasi yang diabaikan `.azure`
direktori.

Penyediaan mengubah sumber Azure dan mewujudkan penetapan peranan yang didokumenkan.
Semak templat dan implikasi kos sebelum menjalankannya.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Pilih rantau yang disokong apabila diminta. `AZURE_PRINCIPAL_ID`, yang dibekalkan oleh azd,
menjadi pentadbir Entra SQL. Pengesahan kata laluan SQL dilumpuhkan.
Proses penyediaan meninggalkan rujukan imej kontena yang belum selesai; laman mula menyediakan
aplikasi hanya selepas `azd deploy` membina, menghantar dan memilih imejnya.

Cangkuk `postprovision` :

1. Membina salinan setempat imej aplikasi yang ditag secara unik.
2. Mendapatkan token akses berskop SQL daripada sesi Azure CLI anda, menggunakan langganan
   yang diperuntukkan.
3. Menghantar token itu kepada kontena berhayat singkat melalui **stdin**, bukan sebagai argumen arahan,
   fail persekitaran, lapisan imej atau output deployment.
4. Mencipta `dbo.products` dan mengisi lima baris hanya apabila jadual itu kosong.
5. Mencipta pengguna pangkalan data terkandung untuk identiti terurus aplikasi dan memberikan
   **SELECT pada `dbo.products` sahaja**. Penciptaan berasaskan SID yang eksplisit mengelakkan keperluan untuk
   kebenaran membaca direktori bagi identiti pelayan SQL. Bagi `TYPE = E`
   identiti terurus, SID ini mengekodkan **ID klien**, bukan
   objek/ID prinsipal identiti itu. Hook membaca `WEB_IDENTITY_CLIENT_ID`; aplikasi memilih
   identiti yang sama melalui `AZURE_CLIENT_ID`. ID prinsipal kekal sesuai untuk
   penetapan peranan Azure, tetapi tidak boleh digunakan untuk SID SQL ini.
6. Melakukan commit secara atomik, atau membuat rollback apabila gagal, kemudian mengalih keluar kontena dan
   imej bertag uniknya. Kunci aplikasi transaksional menyelaraskan pelaksanaan bootstrap.
   Pemilikan transaksi kekal pada ODBC (`autocommit=False` dan
   `commit()`/`rollback()`); tiada SQL eksplisit untuk `BEGIN TRANSACTION` ditambahkan selainnya.
   Kejayaan hanya direkodkan selepas commit dan penutupan sambungan selesai.

Aplikasi tidak pernah memulakan skema atau mengisi data benih semasa permulaan dan tidak mempunyai DDL/tulis
keizinan. Gunicorn hanya menyampaikan permintaan. Bootstrap mencuba semula seketika sehingga SQL
bersedia. Jika gagal, semak identiti CLI anda, pentadbir SQL Entra dan
alamat tembok api, kemudian cuba lagi:

```powershell
azd hooks run postprovision
azd deploy
```

Memadam/menggantikan identiti aplikasi tidak memetakan semula secara senyap pengguna
SQL sedia ada: proses bootstrap gagal supaya pentadbir boleh menyemak pengguna itu terlebih dahulu.
Migrasi daripada versi sampel lama yang berasaskan kata laluan sepatutnya menggunakan
**persekitaran azd baharu**; menukar pengesahan dan pengguna pada pelayan sedia ada
merupakan migrasi pentadbiran yang berasingan.

## Sahkan API yang telah dikerahkan

Selepas pelaksanaan, panggil titik akhir di bawah. API ini tidak mempunyai antara muka pelayar atau laluan
penulisan. Jadual kosong adalah sah; pada pangkalan data yang belum disentuh, anda sepatutnya melihat lima
produk.

`/health` mengesahkan bahawa aplikasi boleh membuat pertanyaan pada **jadual produk sebenar**, bukan sekadar
membuka sambungan. Oleh itu, ia mengesan skema yang tiada dan kebenaran SELECT yang tiada
serta kegagalan sambungan.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Dijangka: home 200; health 200 dengan `status: healthy`; lima produk; Laptop berharga
1299.99; ID yang tidak wujud 404. Kegagalan pangkalan data mengembalikan health 503 dan query 500,
dengan ralat umum yang tidak mendedahkan butiran sambungan/butiran akaun.

## Pengesahan setempat tanpa Azure

Arahan ini membina masa jalan sebenar dan menjalankan ujian unit pustaka standard.
Ujian ini menggunakan mock untuk sambungan SQL dan kelayakan, **bukan** penghalaan Flask atau respons
pensirian. Tiada log masuk Azure, perkhidmatan SQL, rahsia atau destinasi telemetri yang
diperlukan.

Fixture HTTP di bawah secara eksplisit menggunakan **SQL olok-olok**: ia mengesahkan Gunicorn serta kontrak
HTTP, bukan pengesahan Azure SQL atau sintaks SQL. Fail ujian dikecualikan
daripada imej aplikasi.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

Untuk semakan ringkas HTTP tempatan secara langsung, pilih nama kontena yang unik dan port yang belum digunakan:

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

Tunggu seketika sehingga Gunicorn dimulakan sebelum membuat permintaan. Untuk menyemak kegagalan,
jalankan imej seperti biasa **tanpa tetapan SQL**: `/` kekal 200 dan `/health`
mengembalikan 503. Tiada suis masa jalan yang membolehkan pangkalan data palsu dengan sengaja.

Kompil infrastruktur tanpa peruntukan:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Pembangunan setempat dengan SQL sebenar

Gunakan Python 3.15 yang telah dipasang dan Microsoft ODBC Driver 18 untuk pembangunan natif.
Aplikasi menggunakan identiti Azure CLI anda apabila `AZURE_CLIENT_ID` tidak ditetapkan. Azure menetapkan
pemboleh ubah tersebut kepada identiti terurus yang ditetapkan dalam bekas yang digunakan.

Log masuk sebagai pentadbir SQL Entra yang telah diperuntukkan, atau minta pentadbir
mencipta pengguna pembangun yang berasingan dengan kebenaran pangkalan data yang sesuai. Pastikan
peraturan tembok api pembangun sepadan dengan alamat keluar semasa anda.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` ialah rujukan, **tidak dimuatkan secara automatik**. Aplikasi membina satu
rentetan sambungan yang disulitkan daripada nama hos berasingan/tetapan pangkalan data dan membekalkan
token akses Entra baharu bagi setiap sambungan. Pengumpulan ODBC dilumpuhkan supaya
sambungan yang ditutup dan disahkan menggunakan token tidak digunakan semula secara tidak dijangka.

## Pemantauan dan penyelesaian masalah

Aplikasi ini menggunakan **Microsoft OpenTelemetry Distro**, yang kini disyorkan oleh
Microsoft Learn untuk instrumentasi Python baharu dan migrasi OpenCensus.
Ia dimulakan sebelum Flask dan hanya memilih logger bernama `database_app` logger.
Tetapan Application Insights dibekalkan melalui infrastruktur, bukannya mengomitkan
rentetan sambungan atau mencetak output deployment.

Telemetri permintaan Flask automatik dan log aplikasi bernama didayakan apabila
`APPLICATIONINSIGHTS_CONNECTION_STRING` wujud. Ini **tidak** mengkonfigurasi
pengauditan SQL, rentang kebergantungan SQL, amaran atau rangkaian peribadi. Ujian setempat
membiarkan telemetri dinyahdayakan. Jangan mulakan kedua-dua distro Microsoft dan Azure Monitor
dalam proses yang sama, atau dayakan instrumentasi automatik App Service pendua.

Selepas membuat permintaan, periksa Log Application Insights dan benarkan masa untuk data diserap:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Penggunaan imej gagal:** Periksa versi azd, Docker, output titik akhir ACR dan propagasi penetapan peranan registri. Cuba semula `azd deploy` selepas propagasi; jangan dayakan kata laluan pentadbir registri.
• **Ralat ODBC:** Imej memasang Driver 18 dan `libgssapi-krb5-2`. Pembangunan natif memerlukan pemacu disokong yang sama; memasang pyodbc sahaja tidak mencukupi.
• **Bootstrap gagal:** Pastikan identiti CLI dan langganan sepadan dengan azd, periksa `SQL_CLIENT_IP`, kemudian jalankan semula hook. Hook sengaja tidak memaparkan butiran bukti kelayakan/pengecualian pemacu.
  Kegagalan hanya melaporkan SQLSTATE dan kod ralat SQL berangka, bukan mesej
  pemacu. SQLSTATE `42000` dengan kod SQL `40615` menunjukkan penolakan tembok api SQL.
  Perkhidmatan echo-IP HTTPS yang dicapai melalui proksi mungkin melaporkan alamat awam yang berbeza
  daripada alamat IP keluar yang digunakan oleh sambungan SQL/TDS. Sahkan alamat
  keluar klien SQL secara persendirian dan benarkan hanya alamat IPv4 tepat itu;
  jangan sekali-kali meluaskan tembok api kepada semua alamat klien untuk tujuan penyelesaian masalah.
• **Kesihatan 503:** Periksa skema, SID pengguna terkandung, geran SELECT dan tembok api SQL. Jangan sekali-kali nyahdayakan pengesahan TLS untuk memintas ralat sambungan.
  Log masa jalan hanya mengandungi SQLSTATE dan kod SQL berangka. Bagi kegagalan log masuk,
  sahkan bahawa SID SQL bagi identiti terurus yang dipilih mengekodkan **ID klien**.
  Bootstrap sengaja menolak pengguna sedia ada dengan SID yang berbeza; seorang
  pentadbir mesti menyemak dan mencipta semula pengguna contoh itu dan bukannya secara senyap
  memetakannya semula.
• **Perubahan skema:** Kemas kini bootstrap pentadbiran/migrasi dan jalankan semula hook. `azd deploy` sahaja sengaja tidak boleh mengubah skema.

## Latihan, kos dan pembersihan

Cuba ID produk yang tiada, kemudian tetapkan harga produk kepada sifar melalui SQL Query
Editor sebagai pentadbir. `/products/1` sepatutnya memulangkan `0.0`, bukan `null`.
Pulihkan harga asal selepas itu. Jangan berlatih menggunakan data produksi.

B1 App Service, Basic SQL dan Basic ACR dikenakan caj berterusan; Log Analytics
pengingesan dan penyimpanan boleh menambah kos. Menghentikan aplikasi web tidak menghentikan
caj pelan App Service. Rujuk [kalkulator harga](https://azure.microsoft.com/pricing/calculator/).

**Pintasan pengajaran:** Rangkaian awam SQL didayakan. `AllowAzureServices`
membenarkan trafik yang berasal dari Azure daripada langganan pelanggan lain serta
aplikasi ini, yang masih tertakluk pada kebenaran Entra. `DeveloperBootstrap` membenarkan
satu IP yang dibekalkan dan kekal supaya menjalankan semula bootstrap/pembangunan setempat berfungsi.
Alih keluar peraturan itu apabila tidak lagi diperlukan, atau alih keluar keseluruhan sampel dengan azd.
Pengeluaran juga memerlukan pengesahan API, rangkaian persendirian/dengan skop terhad, migrasi formal
semakan pemerhatian, sandaran/ujian pemulihan dan kemas kini kebergantungan.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Semak gesaan pemadaman dan alih keluar hanya sumber khusus sampel.
Alih keluar imej ujian setempat anda sendiri menggunakan `docker image rm database-app:local`.

## Rujukan rasmi

Pelaksanaan telah disemak berdasarkan sumber-sumber ini pada **2026-12-10**.
Penggunaan awan, pengesahan Entra/kebenaran dan pengingesan telemetri masih
memerlukan langganan sebenar untuk disahkan; mock setempat tidak membuktikannya.

• [Keluaran stabil Python](https://www.python.org/downloads/)
• [Persediaan Python untuk Microsoft OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Sumber Distro Microsoft OpenTelemetry](https://github.com/microsoft/opentelemetry-distro-python)
• [Bekas App Service dengan azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [Cangkuk azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [Pemacu ODBC 18 pada Linux](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [Token akses ODBC Entra](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER dengan SID dan TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Konfigurasi Entra Azure SQL](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Contoh kontena](../../../../examples/container-app) · [Laman utama kursus](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->