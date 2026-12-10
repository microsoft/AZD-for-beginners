# 2. Memvalidasi Template

> Panduan sumber telah ditinjau berdasarkan AZD 1.37.2 dan sampel terkini pada 4 November 2026. Tangkapan layar hanya sebagai ilustrasi; navigasi portal, default template, dan ketersediaan layanan dapat berubah. Tinjauan ini tidak melakukan deployment Azure secara langsung.

> [!TIP]
> **Pada akhir modul ini, Anda akan mampu:**

    - [ ] Identify the sample's prerequisites and intended resources
    - [ ] Deploy the selected template into an intentional environment
    - [ ] Verify the application and agent behavior separately from deployment success
    - [ ] **Lab 2:** Record evidence of a working baseline, or an actionable deployment blocker

---

## 1. Periksa prasyarat

Alat [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) mengelola deployment aplikasi menggunakan konfigurasi, infrastruktur, dan kode template. Periksa versi yang terinstal:

```bash
azd version
```

Gunakan [petunjuk instalasi/terkini](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd) jika diperlukan. Sampel yang ditinjau mendeklarasikan AZD `>=1.14.0`, tetapi sebaiknya gunakan rilis terkini yang didukung. Ekstensi AI opsional memiliki persyaratan versi tersendiri; alur kerja normal sampel ini `azd up` tidak memerlukan ekstensi agents.

Sebelum melakukan provisioning, baca [penyiapan akun Azure](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/azure_account_setup.md) dan [panduan deployment](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deployment.md). Pastikan subscription, izin, ketersediaan model, kuota regional, dan perkiraan biaya Anda. Akun Azure gratis tidak menjamin akses atau penggunaan gratis untuk setiap layanan yang diperlukan.

## 2. Buka sampel yang dipilih

Gunakan [Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) repositori yang diinisialisasi di Modul 1. Jika belum menginisialisasinya, pilih salah satu alternatif berikut:

- Buka [Codespace untuk sampel](https://github.com/codespaces/new/Azure-Samples/get-started-with-ai-agents).
- Kloning sampel dan ikuti penyiapan/dev-container lokal.
- Di sebuah **direktori kosong**, jalankan:

```bash
azd init --template Azure-Samples/get-started-with-ai-agents .
```

Jangan inisialisasi template kedua di atas proyek yang sudah ada. Jalankan perintah selanjutnya dari root sampel yang berisi `azure.yaml`, bukan dari root repositori kursus.

Sampel ini menghosting aplikasi obrolan berbasis agen di Container Apps dan menyediakan sumber daya Foundry pendukung. Tinjau arsitektur terkini dan layanan opsional; jangan menganggap tangkapan layar lama sebagai inventaris sumber daya yang persis.

![Arsitektur ilustratif](../../../../../translated_images/id/architecture.8cec470ec15c65c7.webp)

## 3. Lakukan deployment dengan cermat

```bash
azd auth login
azd up
```

Tinjau perintah yang muncul:

1. Pilih nama lingkungan AZD yang unik.
2. Pilih subscription yang dimaksud, bukan sekadar subscription pertama yang ditawarkan.
3. Pilih region yang didukung untuk model/versi/SKU dan kuota yang diperlukan.
4. Baca output hook provisioning, deployment, dan pascadeployment.

Default yang ditinjau mencakup `gpt-5-mini`, versi `2025-08-07`, dan `GlobalStandard`. Periksa template yang telah Anda inisialisasi dan kombinasi [model yang didukung/dan region](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support). Tidak ada region yang dijamin selalu berfungsi.

Durasi deployment bervariasi. Jika provisioning gagal, simpan error dan atasi penyebabnya sebelum mencoba lagi. Jangan hapus deployment atau menghapus sumber daya secara permanen sebagai langkah pemecahan masalah umum.

## 4. Validasi aplikasi

```bash
azd show
```

Buka endpoint untuk `api_and_frontend`, atau temukan Container App di grup sumber daya deployment di [portal Azure](https://portal.azure.com/). Ikuti petunjuk autentikasi akses/sampel jika perlu masuk; jangan nonaktifkan autentikasi hanya agar smoke test berhasil.

![Layar aplikasi ilustratif](../../../../../translated_images/id/03-test-application.471910da12c3038e.webp)

Coba beberapa [pertanyaan contoh](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/sample_questions.md):

- Pertanyaan fakta umum.
- Pertanyaan yang jawabannya seharusnya ada di dokumen yang diunggah oleh sampel.
- Pertanyaan yang tidak dapat dijawab berdasarkan dokumen tersebut.

Pastikan UI dimuat, API merespons, retrieval menggunakan data yang diharapkan, sitasi sesuai dengan konten sumber, dan pertanyaan yang tidak didukung ditangani dengan tepat. Pesan `azd up` berhasil saja tidak membuktikan hasil-hasil ini.

## 5. Periksa agen yang di-deploy

Buka proyek Anda di [portal Foundry](https://ai.azure.com/). Dalam alur portal yang ditinjau, pilih **Build**, lalu **Agents**, dan temukan agen yang dibuat oleh sampel. Label navigasi dapat berubah.

Catat:

- Nama dan versi agen.
- Deployment model yang dikonfigurasi.
- Instruksi sebenarnya dan alat yang diaktifkan.
- File atau indeks pencarian yang terhubung, serta apakah penyiapan berhasil diselesaikan.

Sampel yang ditinjau menggunakan identifier agen dalam `agent_name:agent_version` format untuk pengujian evaluasinya. Jangan salin identifier/thread agen klasik dari tangkapan layar lama ke alur kerja API yang lebih baru.

Bandingkan dokumen yang diunggah dengan `src/files/` dalam revisi yang telah Anda inisialisasi. Tangkapan layar sebelumnya menampilkan 32 file; jumlah tersebut bukan default terkini yang dijamin. Verifikasi jawaban tentang pelanggan sampel/dan produk berdasarkan data sumber sintetis yang sebenarnya, dan jangan unggah data pelanggan nyata untuk latihan ini.

## 6. Bandingkan dengan playground

Buka playground agen yang dipilih di Foundry dan ajukan pertanyaan retrieval yang sama. Bandingkan versi agen yang dikonfigurasi, alat, sitasi, dan kualitas jawabannya dengan aplikasi yang di-deploy.

Respons bersifat probabilistik; kecocokan kata demi kata bukan kriterianya. Jika hasilnya berbeda secara signifikan, periksa apakah aplikasi dan playground mengarah ke proyek dan agen/versi serta sumber pengetahuan yang sama.

## 7. Periksa prasyarat observabilitas

Panduan [observabilitas sampel](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md) adalah sumber acuan untuk penyiapan tracing, evaluasi, dan red-teaming.

Dalam default infrastruktur yang ditinjau, Application Insights diaktifkan, tetapi **tracing klien dinonaktifkan** (`ENABLE_AZURE_MONITOR_TRACING=false`). Membuat sumber daya pemantauan tidak membuktikan bahwa aplikasi mengekspor trace. Modul 5 membahas cara mengaktifkan tracing dan membuat permintaan uji.

Gunakan log aplikasi Container App untuk menyelidiki masalah startup dan/error API. Di Foundry, periksa tampilan tracing dan pemantauan yang tersedia untuk agen. Entri evaluasi memerlukan konfigurasi terkait, evaluator yang didukung,/region, dan permintaan aktual; entri tersebut tidak dijamin muncul otomatis pada setiap proses.

Biarkan pengambilan konten prompt dan/respons dinonaktifkan kecuali persyaratan privasi, retensi, akses, dan redaksi telah ditinjau.

## 8. Pahami nilai lingkungan

AZD menyimpan lingkungan yang dipilih di `.azure/<environment-name>/`. Input persisten dan output deployment dapat dibaca dengan:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

`azd env get-values` menampilkan semua nilai, yang mungkin mencakup konfigurasi sensitif. Jangan tempel output tersebut ke issue atau log publik.

AZD menggunakan lingkungan yang dipilih saat menjalankan perintah dan/hook-nya, sementara variabel lingkungan proses juga dapat memengaruhi perintah dan template. Hal ini **tidak** mengekspor nilai ke shell induk Anda atau ke setiap proses Python yang dimulai secara terpisah. Ikuti [petunjuk pengembangan lokal](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/local_development.md).

Default template dapat diterapkan di `infra/main.parameters.json` tanpa muncul sebagai nilai lokal yang dinyatakan secara eksplisit. Menetapkan variabel sembarang tidak mengubah infrastruktur kecuali template menggunakannya.

Sebagai contoh, untuk memilih default model yang ditinjau secara eksplisit:

```bash
azd env set AZURE_AI_AGENT_MODEL_NAME gpt-5-mini
azd env set AZURE_AI_AGENT_MODEL_VERSION 2025-08-07
azd env set AZURE_AI_AGENT_DEPLOYMENT_SKU GlobalStandard
azd provision --preview
azd up
```

Tinjau kompatibilitas, kapasitas, ketersediaan, dan perubahan yang direncanakan terlebih dahulu. Pembaruan infrastruktur memerlukan provisioning; `azd deploy` saja tidak cukup. Perubahan model yang didukung biasanya tidak memerlukan pembongkaran seluruh aplikasi.

`azd env refresh` mengambil output deployment untuk lingkungan yang dapat diakses; perintah ini tidak merekonstruksi semua input kustom, menyinkronkan rahasia, atau menggantikan manajemen konfigurasi.

## 9. Catat kondisi awal

- [ ] Lingkungan, subscription, region, dan model yang benar telah diverifikasi.
- [ ] Provisioning, deployment, dan hook penyiapan yang diperlukan selesai tanpa error yang belum terselesaikan.
- [ ] Akses aplikasi, chat, retrieval, dan sitasi telah diperiksa.
- [ ] Versi/agen dan sumber pengetahuan telah diidentifikasi.
- [ ] Prasyarat observabilitas dan hambatan yang masih ada telah didokumentasikan.

Lanjutkan ke [Uraikan Template](3-Deconstruct-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->