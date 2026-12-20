# Rangka Infrastruktur Multi-Ejen Runcit

**Contoh seni bina maju — bukan aplikasi multi-ejen yang berfungsi.**

[Laman utama kursus](../../README.md) ·
[Bab 5](../../docs/chapter-05-multi-agent/README.md) ·
[Pelan seni bina](../retail-scenario.md)

## Apa yang dipasang ini

Direktori ini mengandungi templat ARM, parameter, dan skrip penyebaran Bash.
Tiada **`azure.yaml` atau sumber aplikasi runcit**.

| Sumber | Keadaan sebenar selepas peruntukan |
|---|---|
| Akaun Azure OpenAI utama | `chat` deployment menggunakan `gpt-6.1-sol` versi `2026-09-29`, `GlobalStandard` |
| Akaun OpenAI sekunder (pilihan) | `inventory` deployment, model `gpt-5.4-mini` versi `2026-03-17`, `GlobalStandard` |
| Akaun embeddings (pilihan) | `embedding` deployment, `text-embedding-3-small` versi `1`, `GlobalStandard`; tiada saluran paip pengindeksan |
| Akaun OpenAI penilai | `grader` deployment, model `gpt-6.1-sol` versi `2026-09-29`, `GlobalStandard`; tiada penilai |
| AI Search | Perkhidmatan kosong; tiada indeks atau dokumen |
| Storan | Kosong `documents` dan `uploads` bekas blob |
| Cosmos DB | Akaun tanpa pelayan, `chathistory` pangkalan data, `conversations` bekas yang dibahagikan mengikut `/userId`, TTL item 30 hari |
| Container Apps | Penghala dan bahagian hadapan kedua-duanya berjalan `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` pada port 80 |
| Key Vault (pilihan) | Vault kosong yang didayakan RBAC; **tiada rahsia atau tugasan peranan** |
| Application Insights / Log Analytics (pilihan) | Pengumpulan log sumber dan persekitaran; tiada instrumentasi aplikasi tersuai, amaran atau papan pemuka |
| Document Intelligence | Akaun S0; tiada aliran kerja pemprosesan dokumen |

Legacy Bing Search v7 telah bersara pada 11 Ogos 2025 dan **tidak disediakan**.
Tiada integrasi web-grounding pengganti dilaksanakan.

**Tidak termasuk:** ejen pelanggan/inventori, API router `/chat`, UI sembang frontend,
skema carian atau skrip penyertaan, Azure Container Registry, titik akhir persendirian,
identiti terurus, penugasan RBAC, failover automatik, Front Door, pengimbas
pasukan merah, CLI penilaian, pengesahan, atau CI/CD.

Mesej kejayaan ARM hanya mengesahkan penyediaan sumber. Ia tidak mengesahkan
fungsi aplikasi, keselamatan, ketersediaan, atau kesediaan produksi.

## Prasyarat dan kos

- Bash (Git Bash/WSL pada Windows) dan
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, tersedia sebagai `python3`, untuk prapemeriksaan kitar hayat model baca sahaja/SKU/kuota
  Prapemeriksaan ini hanya menggunakan pustaka standard Python.
- Langganan dengan kebenaran untuk mencipta semua sumber yang disenaraikan.
- Semak ketersediaan **setiap model/versi/SKU di setiap rantau yang dipilih** serta
  kuota untuk langganan anda. Nilai lalai ialah contoh, bukan jaminan.
  Rujuk [ketersediaan model](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Pilih kumpulan sumber khusus yang boleh anda padamkan selepas ujian.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Lokasi lalai: utama `eastus2`, sekunder `westus3`, embeddings `francecentral`;
penilai menggunakan rantau utama secara lalai melainkan `graderLocation` dibekalkan.
`--no-multi-region` melangkau akaun sekunder dan embeddings; ia tidak melangkau
akaun penilai.

Carian dikenakan caj semasa disediakan walaupun kosong. Minimum replika bekas,
redundansi penyimpanan, permintaan/penyimpanan Cosmos DB, token model, panggilan Document Intelligence
dan pengumpulan/penyimpanan log boleh menambah caj. Tiada **jumlah bulanan tetap atau sahih**.
Anggarkan SKU tepat dalam
[kalkulator harga Azure](https://azure.microsoft.com/pricing/calculator/) dan
tetapkan bajet sebelum membuat penyediaan.

### Mod penyediaan

Tetapan ini adalah saiz sumber, **bukan sijil produksi atau SLA**:

| Mod | Unit kapasiti Sembang / mini / embedding / grader | Replika router | Replika frontend | Tier carian | Penyimpanan |
|---|---|---|---|---|---|
| minimal | 10 / 10 / 20 / 5 | 0–3 | 1–2 | asas, 1 replika | Standard_LRS |
| standard | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standard, 1 replika | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 replika | Standard_GRS |

Unit kapasiti model adalah khusus model/SKU; jangan jumlahkan sebagai jaminan TPM sejagat.
Premium tidak membenarkan Container Apps berorientasikan zon redundan: itu memerlukan
reka bentuk rangkaian tambahan. Carian Asas menyokong carian vektor, tertakluk kepada
had perkhidmatan; ia tidak bertentangan dengan vektor secara inheren.

`GlobalStandard` pemprosesan tidak terhad kepada rantau akaun. Jika anda mempunyai
keperluan penempatan data, pilih SKU zon data serantau yang disokong/dan kemas kini
kedua-dua pelaksanaan dan semakan prapenerbangan yang sepadan sebelum digunakan.

## 🚀 Penyediaan Pantas

Semak dahulu `azuredeploy.json` dan `azuredeploy.parameters.json`. Arahan
di bawah **membina sumber Azure yang boleh ditagih**; ia bukan pemeriksaan luar talian.

Dari akar repositori:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

Skrip menggunakan laluan relatif kepada direktorinya sendiri, menyemak log masuk/alat/argumen,
menolak model yang tidak disenaraikan sebagai tersedia secara umum untuk rantau mereka/SKU, menyemak
kapasiti model agregat berbanding kuota yang tersedia, mencipta kumpulan sumber jika
tiada, mengesahkan penggunaan, memperuntukkan sumber, dan
memaparkan output bukan rahsia. Tiada `jq`, pengisian data, pengambilan rahsia atau
persediaan aplikasi pascapenggunaan diperlukan atau dilakukan.

Gunakan `--subscription "$SUBSCRIPTION_ID"` untuk menyasarkan langganan tanpa mengubah
lalai Azure CLI yang dikongsi. Untuk pemeriksaan model baca sahaja, jalankan
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Jalankan ujian regresi luar taliannya dengan
`python3 -m unittest discover -s . -p "test_*.py"`.

Nilai lalai arahan baris skrip menulis ganti nilai sepadan dalam
fail parameter. Edit fail parameter untuk tetapan seperti rantau sekunder/tertiari;
gunakan penyediaan CLI terus jika anda perlu override parameter sewenang-wenangnya:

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

Penyediaan boleh mengambil masa 15–45 minit atau lebih lama, dan mungkin gagal kerana kuota rantau atau
sekatan kitaran hayat model. Jangan cuba semula tanpa berfikir: baca dahulu operasi yang gagal.

## Pilihan konfigurasi

| Parameter | Lalai dalam templat | Maksud |
|---|---|---|
| `projectName` | Diperlukan (`retail` dalam fail parameter) | 3–10 huruf kecil/digit |
| `location` | Lokasi kumpulan sumber | Rantau utama (`eastus2` dalam fail parameter) |
| `secondaryLocation` | `westus3` | Rantau akaun model mini |
| `tertiaryLocation` | `francecentral` | Rantau akaun embeddings |
| `graderLocation` | Rantau utama | Rantau akaun penilai bebas |
| `environmentName` | `dev` | `dev`, `staging`, atau `prod`; nama sahaja, bukan togol pengukuhan |
| `deploymentMode` | `standard` | SKU/pemilihan kapasiti |
| `enableMultiRegion` | `true` | Tambah akaun sekunder dan embeddings |
| `enableMonitoring` | `true` | Tambah Insights/pengumpulan log ruang kerja dan persekitaran |
| `enableSecurity` | `true` | Cipta vault kosong dengan RBAC sahaja |

Parameter `openAiApiVersion` yang mengelirukan telah dibuang: versi API satah data
tidak mengawal versi sumber ARM atau versi model. Pasangan nama/versi model
ada dalam `variables.modelDeployments`; periksa bersama-sama dengan SKU penyediaan.

## Sahkan penyediaan

Gunakan nama penyediaan dari output skrip atau `az deployment group list`.
Untuk penyediaan terus di atas:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Dijangka: status penyediaan `Succeeded`. Untuk kegagalan, periksa butiran ralat operasi.
Output senarai sumber sahaja bukan pemeriksaan status penyediaan yang boleh dipercayai.

Uji placeholder **root**, bukan titik akhir ejen yang tidak wujud:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Dijangka: halaman hello-world HTTP 200, **bukan respons sembang**. Ralat HTTP
tidak dianggap sebagai pengesahan berjaya.

Untuk menguji keempat-empat penempatan model dengan **input sintetik sahaja** (dikenakan bayaran),
gunakan alat pemeriksaan smoke tanpa kata laluan. Identiti anda yang telah log masuk memerlukan akses inferens melalui
peranan seperti **Cognitive Services OpenAI User**, yang terhad kepada akaun baharu atau
kumpulan khususnya. Kebenaran pada satah pengurusan sahaja tidak memberikan kebenaran untuk model
membuat inferens. Templat ini tidak menetapkan peranan itu untuk anda.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Jalankan ini daripada direktori sampel ini selepas **berbilang rantau** pelaksanaan. Permulaan pantas
satu rantau sengaja melangkau inventori dan pembenaman, jadi ia
tidak dapat melepasi semakan empat deployment ini. Tetapkan `SUBSCRIPTION_ID` dan `RG` secara peribadi;
jangan komitkan nilainya atau output deployment.

Dijangka: sembang selesai/inventori/semakan penilai dengan penggunaan token positif dan
dua vektor embedding berdimensi 1,536 yang terhingga dan bukan sifar. Semakan inventori menggunakan
produk rekaan dan mengesahkan SKU-nya. Pemeriksa menggunakan token Entra yang berjangka hayat pendek
dalam memori, tidak pernah mendapatkan kunci API, menolak ubah hala, dan tidak
mencetak titik akhir, pengecam sumber, teks model atau nilai embedding.

Permintaan Responses menetapkan `store: false`; ini tidak menyahdayakan dasar Azure yang berkenaan
Azure menerima permintaan ujian sintetik
dan `GlobalStandard` pemprosesan boleh berlaku di luar rantau akaun.
Token penaakulan dikira dalam had output; respons yang tidak lengkap ialah
semakan yang gagal, bukannya ujian HTTP sahaja yang berjaya. Ini ialah ujian asap pelaksanaan,
bukan bukti bahawa ejen, integrasi inventori, saluran paip perolehan semula
atau failover merentas rantau telah dilaksanakan.

## 🔧 Selepas Penyediaan: Langkah Seterusnya

Ini adalah **senarai tugasan pembangunan**, bukan latihan yang selesai:

1. Laksanakan ejen pelanggan/inventori yang disahkan dan kontrak router.
2. Laksanakan frontend dan sahkan konfigurasinya.
3. Cipta dan isi indeks carian dengan dimensi/profil yang sesuai dengan model
   embedding anda, dan uruskan kegagalan dan kemas kini dokumen.
4. Cipta registry dan konfigurasikan identiti/kebenaran penarik imej.
5. Bina dan push imej sebenar. Tukar port ingress dan probe Container App untuk
   padan dengan imej tersebut sebelum ujian; port 80 di sini milik placeholder.
6. Konfigurasikan rahsia atau identiti terurus dan peranan satah data yang berskop. Jangan
   rujuk nama rahsia khayalan: templat ini tidak mencipta rahsia aplikasi.
7. Instrumentasikan aplikasi, konfigurasikan amaran, uji kegagalan/pemulihan, dan nilai
   keputusan dengan kebenaran asas yang mewakili dan ulasan manusia.

Lihat [pelan induk seni bina](../retail-scenario.md) untuk garis batas reka bentuk.

## Penyelesaian masalah dan batas keselamatan

- **Model tidak tersedia:** kemas kini model/versi/SKU dan rantau secara bersama. Skrip
  berhenti sebelum penciptaan sumber jika kitar hayat, SKU atau kuota tidak dapat disahkan.
  Terus `az deployment` arahan memintas prapemeriksaan model skrip.
- **Cari kapasiti serantau:** `InsufficientResourcesAvailable` boleh berlaku walaupun
  selepas pengesahan ARM berjaya. Periksa operasi penggunaan yang gagal; model
  semakan kuota tidak memperuntukkan kapasiti Search. Gunakan rantau yang diluluskan dan disokong
  atau cuba semula hanya selepas kapasiti berubah, dan alih keluar sumber ujian separa.
- **Pemantauan dilumpuhkan:** destinasi log persekitaran ialah `none`, bukannya konfigurasi Log Analytics kosong yang
  tidak sah.
- **Pemegang tempat sahaja:** `/chat`, penilaian ejen dan pengingesan fail tidak wujud.
- **Rangkaian/identiti:** titik akhir awam dan pengesahan setempat didayakan.
  Sekadar mendayakan RBAC Key Vault tidak mewujudkan tugasan peranan atau identiti.
- **Pengeluaran:** tambahkan pengesahan, identiti berskop, pengurusan rahsia,
  rangkaian peribadi jika sesuai, reka bentuk ketersediaan dan ujian operasi.
  Akaun model berbilang rantau sahaja tidak menyediakan failover.

## Pembersihan

Tiada projek AZD di sini; `azd down` bukan arahan pembersihan.
Selepas memeriksa kumpulan hanya mengandungi sumber pembelajaran anda:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Dijangka selepas penghapusan selesai: `false`. Sumber yang dipadam lembut Key Vault dan Perkhidmatan Kognitif
mungkin mengekalkan nama; pembersihan lengkap memerlukan kebenaran sesuai.
Semak Pengurusan Kos untuk caj penggunaan tertangguh.

[Laporkan isu](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->