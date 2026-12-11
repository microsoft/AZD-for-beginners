# 2. Mengesahkan Templat

> Panduan sumber disemak berdasarkan AZD 1.37.2 dan sampel semasa pada 4 November 2026. Tangkapan skrin adalah untuk ilustrasi; navigasi portal, lalai templat dan ketersediaan perkhidmatan boleh berubah. Semakan ini tidak melaksanakan penggunaan Azure secara langsung.

> [!TIP]
> **Pada akhir modul ini, anda akan dapat:**

    - [ ] Identify the sample's prerequisites and intended resources
    - [ ] Deploy the selected template into an intentional environment
    - [ ] Verify the application and agent behavior separately from deployment success
    - [ ] **Lab 2:** Record evidence of a working baseline, or an actionable deployment blocker

---

## 1. Semak prasyarat

Alat [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) mengurus penggunaan aplikasi menggunakan konfigurasi, infrastruktur dan kod templat. Semak versi yang dipasang:

```bash
azd version
```

Gunakan [pemasangan semasa/arahan kemas kini](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd) jika perlu. Sampel yang disemak menyatakan AZD `>=1.14.0`, tetapi keluaran yang disokong semasa disyorkan. Sambungan AI pilihan mempunyai keperluan versi yang berasingan; `azd up` aliran kerja biasa sampel ini tidak memerlukan sambungan ejen.

Sebelum menyediakan sumber, baca [persediaan akaun Azure](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/azure_account_setup.md) dan [panduan penggunaan](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deployment.md). Sahkan langganan, kebenaran, ketersediaan model, kuota serantau dan caj yang dijangka. Akaun percuma Azure tidak menjamin akses atau penggunaan percuma bagi setiap perkhidmatan yang diperlukan.

## 2. Buka sampel yang dipilih

Gunakan repositori [Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) yang dimulakan dalam Modul 1. Jika anda belum memulakannya, pilih salah satu alternatif berikut:

- Buka [Codespace untuk sampel](https://github.com/codespaces/new/Azure-Samples/get-started-with-ai-agents).
- Klon sampel dan ikuti persediaan dev-container/setempat.
- Dalam **direktori kosong**, jalankan:

```bash
azd init --template Azure-Samples/get-started-with-ai-agents .
```

Jangan mulakan templat kedua pada projek sedia ada. Jalankan arahan seterusnya dari akar sampel yang mengandungi `azure.yaml`, bukan akar repositori kursus.

Sampel ini mengehoskan aplikasi sembang berasaskan ejen dalam Container Apps dan menyediakan sumber Foundry sokongan. Semak seni bina semasa dan perkhidmatan pilihan dan bukannya menganggap tangkapan skrin lama sebagai inventori sumber yang tepat.

![Seni bina ilustrasi](../../../../../translated_images/ms/architecture.8cec470ec15c65c7.webp)

## 3. Gunakan dengan teliti

```bash
azd auth login
azd up
```

Semak gesaan:

1. Pilih nama persekitaran AZD yang unik.
2. Pilih langganan yang dimaksudkan, bukan sekadar langganan pertama yang ditawarkan.
3. Pilih rantau yang menyokong model,/versi,/SKU dan kuota yang diperlukan.
4. Baca output peruntukan, penggunaan dan cangkuk selepas penggunaan.

Lalai yang disemak termasuk `gpt-5-mini`, versi `2025-08-07`dan `GlobalStandard`. Semak templat yang telah dimulakan dan gabungan [model/dengan rantau yang disokong](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support). Tiada rantau yang dijamin sentiasa berfungsi.

Tempoh penggunaan berbeza-beza. Jika peruntukan gagal, simpan ralat dan betulkan puncanya sebelum mencuba semula. Jangan padam penggunaan atau memadam sumber secara kekal sebagai langkah penyelesaian masalah umum.

## 4. Sahkan aplikasi

```bash
azd show
```

Buka titik akhir untuk `api_and_frontend`, atau cari Container App dalam kumpulan sumber penggunaan di [portal Azure](https://portal.azure.com/). Ikuti arahan/pengesahan sampel jika log masuk diperlukan; jangan nyahdayakan pengesahan semata-mata untuk meluluskan ujian ringkas.

![Skrin aplikasi ilustrasi](../../../../../translated_images/ms/03-test-application.471910da12c3038e.webp)

Cuba beberapa [soalan sampel](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/sample_questions.md):

- Soalan fakta umum.
- Soalan yang jawapannya sepatutnya terdapat dalam dokumen sampel yang dimuat naik.
- Soalan yang tidak dapat dijawab berdasarkan dokumen tersebut.

Sahkan bahawa UI dimuatkan, API memberikan respons, pengambilan menggunakan data yang dijangka, petikan sepadan dengan kandungan sumber dan soalan yang tidak disokong dikendalikan dengan sewajarnya. Mesej `azd up` berjaya sahaja tidak membuktikan hasil ini.

## 5. Periksa ejen yang digunakan

Buka projek anda dalam [portal Foundry](https://ai.azure.com/). Dalam aliran portal yang disemak, pilih **Build**, kemudian **Agents**, dan cari ejen yang dicipta oleh sampel. Label navigasi boleh berubah.

Catatkan:

- Nama dan versi ejen.
- Penggunaan model yang dikonfigurasikan untuknya.
- Arahan sebenar dan alat yang didayakan.
- Fail atau indeks carian yang disambungkan, serta sama ada persediaan berjaya diselesaikan.

Sampel yang disemak menggunakan pengecam ejen dalam `agent_name:agent_version` format untuk ujian penilaiannya. Jangan salin pengecam/thread ejen klasik daripada tangkapan skrin lama ke dalam aliran kerja API yang lebih baharu.

Bandingkan dokumen yang dimuat naik dengan `src/files/` dalam semakan anda yang telah dimulakan. Tangkapan skrin terdahulu menunjukkan 32 fail; bilangan itu bukan lalai semasa yang dijamin. Sahkan sebarang jawapan tentang pelanggan sampel/atau produk berdasarkan data sumber sintetik sebenar, dan jangan muat naik data pelanggan sebenar untuk latihan ini.

## 6. Bandingkan dengan taman permainan

Buka taman permainan ejen yang dipilih dalam Foundry dan ajukan soalan pengambilan yang sama. Bandingkan versi ejen yang dikonfigurasikan, alat, petikan dan kualiti jawapan dengan aplikasi yang digunakan.

Respons bersifat kebarangkalian; persamaan perkataan demi perkataan bukan kriterianya. Jika hasilnya berbeza dengan ketara, semak sama ada aplikasi dan taman permainan menyasarkan projek, ejen/versi dan sumber pengetahuan yang sama.

## 7. Semak prasyarat kebolehcerapan

Panduan [kebolehcerapan sampel](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md) ialah sumber rujukan utama bagi persediaan pengesanan, penilaian dan red-teaming.

Dalam lalai infrastruktur yang disemak, Application Insights didayakan tetapi **pengesanan pada klien dinyahdayakan** (`ENABLE_AZURE_MONITOR_TRACING=false`). Mewujudkan sumber pemantauan tidak membuktikan bahawa aplikasi mengeksport jejak. Modul 5 membincangkan cara mendayakan pengesanan dan menjana permintaan ujian.

Gunakan log aplikasi Container App untuk menyiasat permulaan/dan ralat API. Dalam Foundry, periksa paparan pengesanan dan pemantauan yang tersedia untuk ejen. Entri penilaian memerlukan konfigurasi yang berkaitan, rantau penilai yang disokong/dan permintaan sebenar; entri tersebut tidak dijamin muncul secara automatik bagi setiap larian.

Pastikan pemerolehan kandungan gesaan/dan respons dinyahdayakan melainkan keperluan privasi, pengekalan, akses dan penyuntingan maklumat telah disemak.

## 8. Fahami nilai persekitaran

AZD menyimpan persekitaran yang dipilih di bawah `.azure/<environment-name>/`. Input kekal dan output penggunaan boleh dibaca menggunakan:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

`azd env get-values` menyenaraikan semua nilai, yang mungkin merangkumi konfigurasi sensitif. Jangan tampal output tersebut dalam isu atau log awam.

AZD menggunakan persekitaran yang dipilih semasa menjalankan arahan/cangkuk, manakala pemboleh ubah persekitaran proses juga boleh mempengaruhi arahan dan templat. Ini tidak **bermaksud** nilai dieksport ke cangkerang induk anda atau setiap proses Python yang dimulakan secara berasingan. Ikuti [arahan pembangunan setempat](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/local_development.md).

sampel. Lalai templat boleh digunakan dalam `infra/main.parameters.json` tanpa muncul sebagai nilai setempat yang dinyatakan secara jelas. Menetapkan pemboleh ubah sewenang-wenangnya tidak mengubah infrastruktur melainkan templat menggunakan pemboleh ubah itu.

Contohnya, untuk memilih lalai model yang disemak secara jelas:

```bash
azd env set AZURE_AI_AGENT_MODEL_NAME gpt-5-mini
azd env set AZURE_AI_AGENT_MODEL_VERSION 2025-08-07
azd env set AZURE_AI_AGENT_DEPLOYMENT_SKU GlobalStandard
azd provision --preview
azd up
```

Semak keserasian, kapasiti, ketersediaan dan perubahan yang dirancang terlebih dahulu. Kemas kini infrastruktur memerlukan peruntukan; `azd deploy` sahaja tidak mencukupi. Perubahan model yang disokong biasanya tidak memerlukan keseluruhan aplikasi dirobohkan.

`azd env refresh` mendapatkan output penggunaan bagi persekitaran yang boleh diakses; ia tidak membina semula semua input tersuai, menyegerakkan rahsia atau menggantikan pengurusan konfigurasi.

## 9. Catat garis dasar anda

- [ ] Persekitaran, langganan, rantau dan model yang betul telah disahkan.
- [ ] Peruntukan, penggunaan dan cangkuk persediaan yang diperlukan selesai tanpa ralat yang belum ditangani.
- [ ] Akses aplikasi, sembang, pengambilan dan petikan telah diperiksa.
- [ ] Versi/ejen dan sumber pengetahuan dikenal pasti.
- [ ] Prasyarat kebolehcerapan dan sebarang halangan yang masih ada didokumenkan.

Teruskan ke [Menguraikan Templat](3-Deconstruct-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->