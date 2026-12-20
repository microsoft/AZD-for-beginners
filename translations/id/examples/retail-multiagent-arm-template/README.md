# Kerangka Infrastruktur Multi-Agen Ritel

**Contoh arsitektur lanjutan — bukan aplikasi multi-agen yang berfungsi.**

[Halaman kursus](../../README.md) ·
[Bab 5](../../docs/chapter-05-multi-agent/README.md) ·
[Cetak biru arsitektur](../retail-scenario.md)

## Apa yang ini deploy

Direktori ini berisi template ARM, parameter, dan skrip deployment Bash.
Tidak ada **`azure.yaml` atau sumber aplikasi ritel**.

| Sumber daya | Keadaan aktual setelah penyediaan |
|---|---|
| Akun Azure OpenAI utama | `chat` deployment menggunakan `gpt-6.1-sol` versi `2026-09-29`, `GlobalStandard` |
| Akun OpenAI sekunder (opsional) | `inventory` deployment, model `gpt-5.4-mini` versi `2026-03-17`, `GlobalStandard` |
| Akun embeddings (opsional) | `embedding` deployment, `text-embedding-3-small` versi `1`, `GlobalStandard`; tanpa pipeline pengindeksan |
| Akun OpenAI penilai | `grader` deployment, model `gpt-6.1-sol` versi `2026-09-29`, `GlobalStandard`; tanpa evaluator |
| AI Search | Layanan kosong; tanpa indeks atau dokumen |
| Penyimpanan | Kosong `documents` dan `uploads` kontainer blob |
| Cosmos DB | Akun serverless, `chathistory` basis data, `conversations` kontainer dipartisi berdasarkan `/userId`, TTL item 30 hari |
| Container Apps | Router dan frontend keduanya berjalan `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` pada port 80 |
| Key Vault (opsional) | Vault kosong dengan RBAC aktif; **tanpa rahasia atau penetapan peran** |
| Application Insights / Log Analytics (opsional) | Sumber daya dan pengumpulan log lingkungan; tanpa instrumentasi aplikasi khusus, pemberitahuan, atau dasbor |
| Document Intelligence | Akun S0; tanpa alur kerja pemrosesan dokumen |

Bing Search v7 Legacy dihentikan pada 11 Agustus 2025 dan **tidak disediakan**.
Tidak ada integrasi pengganti berbasis web-grounding yang diimplementasikan.

**Tidak termasuk:** agen pelanggan/inventaris, API router `/chat`, UI chat frontend,
skema pencarian atau skrip pengambilan data, Azure Container Registry, titik akhir pribadi,
identitas yang dikelola, penugasan RBAC, failover otomatis, Front Door, pemindai
tim merah, CLI evaluasi, autentikasi, atau CI/CD.

Pesan keberhasilan ARM hanya mengonfirmasi penyediaan sumber daya. Ini tidak menjamin
fungsionalitas aplikasi, keamanan, ketersediaan, atau kesiapan produksi.

## Prasyarat dan biaya

- Bash (Git Bash/WSL di Windows) dan
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, tersedia sebagai `python3`, untuk prapemeriksaan siklus hidup model hanya-baca/SKU/kuota
  Ini hanya menggunakan pustaka standar Python.
- Langganan dengan izin untuk membuat semua sumber daya yang tercantum.
- Periksa ketersediaan **setiap model/versi/SKU di setiap wilayah yang dipilih** dan
  kuota untuk langganan Anda. Nilai default hanyalah contoh, bukan jaminan.
  Lihat [ketersediaan model](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Pilih grup sumber daya khusus yang dapat Anda hapus setelah pengujian.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Lokasi default: utama `eastus2`, sekunder `westus3`, embeddings `francecentral`;
grader secara default menggunakan region utama kecuali `graderLocation` diberikan.
`--no-multi-region` melewati akun sekunder dan embeddings; tidak melewati
akun grader.

Pencarian dikenakan biaya saat disediakan walaupun kosong. Replika minimum kontainer,
redundansi penyimpanan, permintaan/penyimpanan Cosmos DB, token model, panggilan Document Intelligence,
dan pengambilan/penyimpanan log bisa menambah biaya. Tidak ada **total bulanan tetap atau tervalidasi**.
Perkirakan SKU tepat di
[kalkulator harga Azure](https://azure.microsoft.com/pricing/calculator/) dan
konfigurasikan anggaran sebelum menyebarkan.

### Mode Penyebaran

Pengaturan ini adalah ukuran sumber daya, **bukan sertifikasi produksi atau SLA**:

| Mode | Unit kapasitas chat / mini / embedding / grader | Replika router | Replika frontend | Tingkat pencarian | Penyimpanan |
|---|---|---|---|---|---|
| minimal | 10 / 10 / 20 / 5 | 0–3 | 1–2 | dasar, 1 replika | Standard_LRS |
| standar | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standar, 1 replika | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 replika | Standard_GRS |

Unit kapasitas model spesifik untuk model/SKU; jangan jumlahkan sebagai jaminan TPM universal.
Premium tidak mengaktifkan Container Apps dengan redundansi zona: itu memerlukan
desain jaringan tambahan. Pencarian dasar mendukung pencarian vektor, sesuai
batas layanan; ini tidak secara inheren tidak kompatibel dengan vektor.

`GlobalStandard` pemrosesan tidak terbatas pada wilayah akun. Jika Anda memiliki
persyaratan residensi data, pilih regional yang didukung/SKU zona data dan perbarui
deployment dan pemeriksaan pra-penerapan yang sesuai sebelum digunakan.

## 🚀 Penyebaran Cepat

Tinjau `azuredeploy.json` dan `azuredeploy.parameters.json` terlebih dahulu. Perintah
di bawah ini **membuat sumber daya Azure yang dapat ditagih**; bukan pemeriksaan offline.

Dari akar repositori:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

Skrip menggunakan jalur relatif terhadap direktorinya sendiri, memeriksa login,/alat,/argumen,
menolak model yang tidak tercantum sebagai tersedia secara umum untuk SKU wilayahnya, memeriksa/SKU, memeriksa
kapasitas model agregat terhadap kuota yang tersedia, membuat grup sumber daya jika
tidak ada, memvalidasi deployment, menyediakan, dan
menampilkan keluaran yang bukan rahasia. Tidak ada `jq`, pengisian data, pengambilan rahasia, atau
penyiapan aplikasi pascadeployment yang diperlukan atau dilakukan.

Gunakan `--subscription "$SUBSCRIPTION_ID"` untuk menargetkan langganan tanpa mengubah
default Azure CLI bersama. Untuk pemeriksaan model hanya-baca, jalankan
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Jalankan uji regresi luringnya dengan
`python3 -m unittest discover -s . -p "test_*.py"`.

Nilai baris perintah default skrip menimpa nilai yang sesuai dalam
file parameter. Edit file parameter untuk pengaturan seperti wilayah sekunder/tersier;
gunakan penyebaran CLI langsung jika perlu penggantian parameter arbitrer:

```bash
az group create --name retail-learning-rg --location eastus2
az deployment group create \
  --resource-group retail-learning-rg \
  --name retail-learning \
  --template-file azuredeploy.json \
  --parameters azuredeploy.parameters.json \
  --parameters projectName=retail environmentName=dev \
    deploymentMode=minimal enableMultiRegion=false
```

Penyediaan dapat memakan waktu 15–45 menit atau lebih, dan mungkin gagal karena kuota regional atau
pembatasan siklus hidup model. Jangan coba ulang secara membabi buta: baca operasi gagal terlebih dahulu.

## Opsi konfigurasi

| Parameter | Default dalam templat | Arti |
|---|---|---|
| `projectName` | Wajib (`retail` dalam file parameter) | 3–10 huruf kecil/angka |
| `location` | Lokasi grup sumber daya | Region utama (`eastus2` dalam file parameter) |
| `secondaryLocation` | `westus3` | Region akun model Mini |
| `tertiaryLocation` | `francecentral` | Region akun embeddings |
| `graderLocation` | Region utama | Region akun penilai independen |
| `environmentName` | `dev` | `dev`, `staging`, atau `prod`; hanya nama, bukan sakelar penguatan |
| `deploymentMode` | `standard` | SKU/pemilihan kapasitas |
| `enableMultiRegion` | `true` | Tambahkan akun sekunder dan embeddings |
| `enableMonitoring` | `true` | Tambahkan Insights/pengumpulan log workspace dan lingkungan |
| `enableSecurity` | `true` | Buat hanya vault kosong yang mendukung RBAC |

Parameter `openAiApiVersion` yang menyesatkan telah dihapus: versi API data-plane
tidak mengontrol versi sumber daya ARM atau versi model. Pasangan nama/versi model
ada di `variables.modelDeployments`; periksa bersama dengan SKU penyebaran.

## Verifikasi penyediaan

Gunakan nama penyebaran dari keluaran skrip atau `az deployment group list`.
Untuk penyebaran langsung di atas:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Diharapkan: status penyebaran `Succeeded`. Untuk kegagalan, periksa detail kesalahan operasi.
Keluaran daftar sumber daya saja bukan pemeriksaan status penyediaan yang dapat diandalkan.

Uji placeholder **root**, bukan titik akhir agen yang tidak ada:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Diharapkan: halaman hello-world HTTP 200, **bukan respons chat**. Kesalahan HTTP
tidak dianggap sebagai verifikasi berhasil.

Untuk menguji keempat deployment model dengan **hanya input sintetis** (berbayar),
gunakan pemeriksa uji cepat tanpa kata sandi. Identitas Anda yang sudah masuk memerlukan
peran seperti **Cognitive Services OpenAI User**, yang dicakupkan ke akun baru atau
grup khusus mereka. Izin pada bidang manajemen saja tidak memberikan
inferensi model. Templat tidak menetapkan peran tersebut untuk Anda.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Jalankan ini dari direktori sampel ini setelah deployment **multiwilayah** . Panduan
mulai cepat satu wilayah sengaja melewati inventaris dan embedding, sehingga
tidak dapat lolos pemeriksaan empat deployment ini. Tetapkan `SUBSCRIPTION_ID` dan `RG` secara privat;
jangan commit nilainya atau output deployment.

Diharapkan: chat selesai/inventaris/pemeriksaan grader dengan penggunaan token positif dan
dua vektor embedding berdimensi 1.536 yang bernilai hingga dan bukan nol. Pemeriksaan inventaris menggunakan
produk fiktif dan memverifikasi SKU-nya. Pemeriksa menggunakan token Entra berumur singkat di memori, tidak pernah mengambil kunci API, menolak pengalihan, dan tidak
mencetak endpoint, pengenal sumber daya, teks model, atau nilai embedding.
.

Permintaan Responses menyetel `store: false`; ini tidak menonaktifkan kebijakan Azure yang berlaku untuk
pencatatan layanan atau pemantauan penyalahgunaan. Azure menerima permintaan pengujian sintetis
dan `GlobalStandard` pemrosesan dapat berlangsung di luar wilayah akun.
Token penalaran dihitung dalam batas output; respons yang tidak lengkap berarti pemeriksaan
gagal, bukan pengujian yang hanya memeriksa HTTP dan dinyatakan berhasil. Ini adalah pengujian singkat untuk deployment,
bukan bukti bahwa agen, integrasi inventaris, pipeline pengambilan informasi,
atau failover lintas wilayah telah diterapkan.

## 🔧 Pasca-Penyebaran: Langkah Selanjutnya

Ini adalah **daftar tugas pengembangan**, bukan latihan selesai:

1. Implementasikan agen pelanggan/inventaris yang diautentikasi dan kontrak router.
2. Implementasikan frontend dan validasi konfigurasinya.
3. Buat dan isi indeks pencarian dengan dimensi/profil yang cocok dengan
   model embedding Anda, serta tangani kegagalan dan pembaruan dokumen.
4. Buat registri dan konfigurasikan identitas/izin penarikan gambar.
5. Bangun dan dorong gambar nyata. Ubah port ingress dan probe Container App untuk
   cocok dengan gambar tersebut sebelum pengujian; port 80 di sini milik placeholder.
6. Konfigurasikan rahasia atau identitas yang dikelola dan peran data-plane terbatas. Jangan
   referensi nama rahasia imajiner: templat ini tidak membuat rahasia aplikasi.
7. Instrumentasi aplikasi, konfigurasikan peringatan, uji kegagalan/pemulihan, dan evaluasi
   hasil dengan kebenaran tanah yang representatif dan tinjauan manusia.

Lihat [arsitektur biru cetak](../retail-scenario.md) untuk batasan desain.

## Pemecahan Masalah dan Batasan Keamanan

- **Model tidak tersedia:** perbarui model/versi/SKU dan wilayah secara bersamaan. Skrip
  berhenti sebelum pembuatan sumber daya jika siklus hidup, SKU, atau kuota tidak dapat dikonfirmasi.
  Langsung `az deployment` perintah melewati pemeriksaan awal model oleh skrip.
- **Kapasitas regional Search:** `InsufficientResourcesAvailable` dapat terjadi bahkan
  setelah validasi ARM berhasil. Periksa operasi deployment yang gagal; pemeriksaan model
  kuota tidak mencadangkan kapasitas Search. Gunakan wilayah yang didukung dan disetujui
  atau coba lagi hanya setelah kapasitas berubah, dan hapus sumber daya pengujian parsial.
- **Pemantauan dinonaktifkan:** tujuan log lingkungan adalah `none`, bukan konfigurasi
  Log Analytics kosong yang tidak valid.
- **Hanya placeholder:** `/chat`, evaluasi agen, dan penyerapan file tidak tersedia.
- **Jaringan/identitas:** endpoint publik dan autentikasi lokal diaktifkan.
  Mengaktifkan RBAC Key Vault saja tidak membuat penetapan peran atau identitas.
- **Produksi:** tambahkan autentikasi, identitas dengan cakupan terbatas, pengelolaan rahasia,
  jaringan privat jika sesuai, desain ketersediaan, dan pengujian operasional.
  Akun model multiregion saja tidak menyediakan failover.

## Pembersihan

Tidak ada proyek AZD di sini; `azd down` bukan perintah pembersihan.
Setelah memastikan grup hanya berisi sumber belajar Anda:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Diharapkan setelah penghapusan selesai: `false`. Sumber daya Key Vault dan Cognitive Services
yang soft-deleted dapat mempertahankan nama; penghapusan permanen membutuhkan izin yang sesuai.
Periksa Manajemen Biaya untuk biaya penggunaan yang tertunda.

[Laporkan masalah](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->