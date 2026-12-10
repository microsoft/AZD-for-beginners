# 5. Sesuaikan Templat

[!TIP]
> **PADA AKHIR MODUL INI, ANDA AKAN DAPAT:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Tetapkan garis dasar

Gunakan [Bermula dengan Ejen AI](https://github.com/Azure-Samples/get-started-with-ai-agents) repositori yang telah dimulakan daripada modul sebelumnya. Catat semakan templat, versi AZD, persekitaran yang dipilih, penggunaan model dan soalan sampel yang berfungsi sebelum membuat sebarang perubahan.

Sampel ini melaksanakan aplikasi sembang berasaskan ejen. Ia **tidak** menjadi sistem runcit dua ejen hanya dengan menetapkan pemboleh ubah persekitaran atau menyimpan fail arahan tambahan. Ejen tambahan, pengendali alat, penghalaan, keizinan dan akses data memerlukan kod aplikasi.

Periksa arahan dan alat ejen yang sedang digunakan dalam Foundry. Uji satu soalan fakta, satu soalan mendapatkan maklumat dan satu soalan yang tidak dapat dijawab oleh data sampel. Sahkan petikan dengan dokumen sumber sebenar, bukan dengan menganggap jawapan yang lancar itu betul.

## 5.2 Sesuaikan pengambilan pengetahuan

Templat ini menyokong pengambilan berasaskan fail dan penyepaduan Azure AI Search secara pilihan. Ikuti [panduan AI Search semasa](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) untuk pengindeksan dan konfigurasi alat.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

Mengaktifkan perkhidmatan hanyalah satu bahagian daripada proses mendapatkan maklumat. Sebelum memuat naik data anda sendiri:

1. Pastikan anda mempunyai kebenaran untuk menggunakan dokumen tersebut dan buang maklumat sensitif.
2. Pilih model pembenaman yang disokong di rantau anda dan tetapkan versi, jenis penggunaan serta dimensi vektor yang serasi.
3. Cipta/dan isi indeks menggunakan proses yang didokumenkan untuk sampel ini.
4. Konfigurasikan alat pengambilan ejen untuk menggunakan indeks tersebut.
5. Uji pengambilan, petikan, keizinan dan tingkah laku apabila tiada dokumen yang berkaitan.

Jangan beralih daripada `text-embedding-3-small` kepada model pembenaman lain tanpa menyemak dimensi dan membina semula/atau mengindeks semula vektor mengikut keperluan. Nama seperti `retail-products` bukan katalog yang telah dilaksanakan atau dasar kawalan akses.

## 5.3 Pengesanan dan pemantauan

Ikuti [panduan pemerhatian sampel](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Pastikan sumber Application Insights dan sambungan yang diperlukan sudah tersedia; jika menukar tetapan infrastruktur, gunakan `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Hantar permintaan ujian, kemudian periksa log aplikasi Container App dan paparan pengesanan ejen dalam Foundry. Semak kependaman, panggilan alat, ralat dan perkaitan antara permintaan dengan pengesanan. Jangan menganggap telemetri telah disambungkan hanya kerana penggunaan berjaya.

Biarkan `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` dinyahdayakan melainkan anda telah menyemak persetujuan, penyamaran, pengekalan dan kawalan akses secara jelas. Pengesanan boleh mengandungi argumen alat atau kandungan dokumen yang sensitif walaupun log aplikasi biasa kelihatan tidak berbahaya.

## 5.4 Penilaian ejen

Titik permulaan penilaian sampel kini ialah [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), bukannya `evals/` direktori. Dari akar sampel, gunakan persekitaran Python yang memenuhi keperluan yang didokumenkan:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Sebelum menjalankannya, lengkapkan [prasyarat penilaian](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). Ujian memuatkan konfigurasi daripada persekitaran yang dipilih `.azure/<environment>/.env`; pastikan persekitaran yang dimaksudkan dipilih. Input penting termasuk:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, menggunakan format yang diperlukan oleh sampel semasa (versi yang disemak menggunakan `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, digunakan sebagai penggunaan model pengadil

Periksa ujian untuk memahami pilihan penilai, ambang, peranan yang diperlukan dan kos model. Larian yang selesai tidak semestinya bermakna gerbang kualiti telah lulus; periksa skor, kes yang gagal/atau mengalami ralat, serta hasil Foundry yang dipautkan.

### Sambungan penilaian AZD yang berasingan

Ujian Python di atas ialah aliran kerja yang **khusus untuk sampel ini**. Sambungan pilihan `azure.ai.evaluations` ialah aliran kerja yang berbeza, dengan konfigurasinya sendiri `evals/azure.eval.yaml` . Sambungan ini dipasang secara berasingan dan tidak disertakan dalam himpunan `microsoft.foundry` 1.0 yang tersedia secara umum:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

Untuk persediaan sambungan yang lengkap, lihat [aliran kerja penilaian dan migrasi](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). Mulai ejen versi beta.22, jangan gunakan `azd ai agent eval` arahan yang telah dibuang. Memasang sambungan penilaian tidak menukar ujian Python sampel atau mencipta konfigurasi penilaian secara automatik.

Untuk latihan berasingan tentang **ejen terhos GA**, gunakan folder kosong di luar sampel bengkel ini dan ikuti [panduan Foundry daripada persekitaran setempat ke awan](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Ia menggunakan AZD 1.37.0+, himpunan `microsoft.foundry` , Python 3.13+ dan uv semasa. Anda akan memeriksa `azure.yaml`, menguji secara setempat dengan Agent Inspector, menggunakan kod sumber untuk binaan Foundry jauh dan menjana/serta menyemak set data dan rubrik sebelum mengkonfigurasikan `azd ai eval init --name quality`. Jangan gantikan ujian sampel ini atau menganggap pemasangan himpunan itu mengubah model pengehosannya.

## 5.5 Ujian keselamatan AI dan penilaian berterusan

Sampel semasa menyediakan [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Lengkapkan prasyaratnya dan semak sasaran serta kos yang dijangka sebelum menjalankannya:

```bash
pytest tests/test_red_teaming.py -s
```

Gunakan penggunaan ujian yang dibenarkan dan data sintetik. Semak serangan dan hasil yang dijana; imbasan ini tidak membuktikan bahawa aplikasi selamat atau mematuhi peraturan.

Panduan [pemerhatian](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) juga menerangkan penilaian berterusan yang dikonfigurasikan semasa permulaan kontena. Penilaian ini menilai interaksi pengguna sebenar, bukan trafik ujian yang dijana, dan sokongan penilai berbeza mengikut rantau. Tanpa interaksi, tiada entri penilaian. Sahkan versi sampel yang dipasang dan konfigurasi penilai, bukannya menganggap setiap penggunaan mempunyai tetapan lalai yang sama.

Pengesahan berasingan daripada penilaian. Ikuti identiti yang didokumenkan dalam sampel/dan persediaan akses. Tiada “sandaran pengesahan asas” yang didokumenkan untuk melindungi titik akhir awam.

## 5.6 Latihan reka bentuk: penyesuaian runcit

> [!WARNING]
> **Latihan reka bentuk, bukan penggunaan yang telah siap**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Tulis pelan ringkas yang merangkumi:

| Bidang | Keputusan dan bukti yang perlu dikumpulkan |
|------|----------------------------------|
| Tanggungjawab ejen | Mulakan dengan satu ejen, atau berikan justifikasi untuk ejen Pembeli dan Kesetiaan yang berasingan serta logik penghalaan |
| Data | Tentukan katalog sintetik/dan set data ganjaran serta pemilikan kemas kini |
| Alat | Laksanakan pengendali baca sahaja dahulu; nyatakan keizinan dan pengesahan untuk sebarang penulisan |
| Model | Pilih model dan/versi/yang tersedia, serta sahkan gabungan SKU dan kuota; elakkan penggunaan model yang tidak diperlukan |
| Pengambilan | Tentukan pengindeksan, dimensi pembenaman, petikan dan kawalan akses peringkat dokumen |
| Penilaian | Tambahkan kes jawapan yang dijangka, soalan yang tidak dapat disokong, penggunaan alat dan keselamatan dengan ambang yang jelas |
| Operasi | Tentukan telemetri, kependaman/belanjawan ralat, had kos dan pihak yang bertanggungjawab atas pembersihan |

Menyimpan `custom-agents/shopper-agent-instructions.md` tidak menyebabkan sampel memuatkannya. Cari kod aplikasi yang mencipta/atau mengemas kini ejen, sambungkan arahan yang telah anda semak di situ dan sahkan versi ejen yang terhasil sebelum menguji. Arahan tidak dapat memberikan akses kepada data atau alat yang belum anda laksanakan.

Gunakan satu perubahan pada satu masa, gunakan semula komponen yang terjejas dan jalankan semula soalan garis dasar serta penilaian anda. Simpan semakan yang berfungsi untuk perbandingan. Untuk mendapatkan inspirasi seni bina, lihat [pelan tindakan runcit](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), yang juga bukan aplikasi runcit yang lengkap.

> [!NOTE]
> **PADA AKHIR AMALI INI, ANDA SEPATUTNYA MEMPUNYAI**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Teruskan ke [Hapuskan Infrastruktur](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->