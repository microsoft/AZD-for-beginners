# 5. Menyesuaikan Template

[!TIP]
> **DI AKHIR MODUL INI, ANDA AKAN DAPAT:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Menetapkan baseline

Gunakan [Memulai dengan Agen AI](https://github.com/Azure-Samples/get-started-with-ai-agents) repositori yang telah diinisialisasi dari modul sebelumnya. Catat revisi template, versi AZD, lingkungan yang dipilih, deployment model, dan contoh pertanyaan yang berfungsi sebelum mengubah apa pun.

Contoh ini menerapkan aplikasi obrolan berbasis agen. Aplikasi ini **tidak** menjadi sistem ritel dengan dua agen hanya dengan menetapkan variabel lingkungan atau menyimpan file instruksi tambahan. Agen tambahan, handler alat, perutean, otorisasi, dan akses data memerlukan kode aplikasi.

Periksa instruksi dan alat agen yang saat ini di-deploy di Foundry. Uji satu pertanyaan faktual, satu pertanyaan pengambilan informasi, dan satu pertanyaan yang tidak dapat dijawab oleh data contoh. Verifikasi kutipan dengan dokumen sumber yang sebenarnya, alih-alih menganggap jawaban yang lancar pasti benar.

## 5.2 Menyesuaikan pengambilan informasi pengetahuan

Template ini mendukung pengambilan informasi berbasis file dan integrasi Azure AI Search opsional. Ikuti [panduan AI Search terkini](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) untuk pengindeksan dan konfigurasi alat.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

Mengaktifkan layanan hanyalah salah satu bagian dari proses pengambilan informasi. Sebelum mengunggah data Anda sendiri:

1. Pastikan Anda memiliki izin untuk menggunakan dokumen tersebut dan hapus informasi sensitif.
2. Pilih model embedding yang didukung di wilayah Anda, lalu tetapkan versi yang kompatibel, jenis deployment, dan dimensi vektornya.
3. Buat/dan isi indeks menggunakan proses yang didokumentasikan untuk contoh ini.
4. Konfigurasikan alat pengambilan informasi agen agar menggunakan indeks tersebut.
5. Uji pengambilan informasi, kutipan, otorisasi, dan perilaku ketika tidak ada dokumen yang relevan.

Jangan beralih dari `text-embedding-3-small` ke model embedding lain tanpa memeriksa dimensinya dan membangun ulang/atau mengindeks ulang vektor sesuai kebutuhan. Nama seperti `retail-products` bukanlah katalog yang telah diterapkan atau kebijakan kontrol akses.

## 5.3 Pelacakan dan pemantauan

Ikuti [panduan observabilitas contoh ini](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Pastikan sumber daya Application Insights dan koneksi yang diperlukan sudah tersedia; jika mengubah pengaturan infrastruktur, gunakan `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Kirim permintaan pengujian, lalu periksa log aplikasi Container App dan tampilan pelacakan agen di Foundry. Periksa latensi, panggilan alat, kesalahan, dan korelasi antara permintaan dan pelacakan. Jangan berasumsi bahwa telemetri telah terhubung hanya karena deployment berhasil.

Biarkan `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` dinonaktifkan kecuali Anda telah meninjau persetujuan, penyamaran data, retensi, dan kontrol akses secara eksplisit. Pelacakan dapat berisi argumen alat atau konten dokumen yang sensitif, meskipun log aplikasi biasa tampak tidak berbahaya.

## 5.4 Evaluasi agen

Titik masuk evaluasi contoh ini sekarang adalah [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), bukan direktori `evals/` . Dari direktori akar contoh, gunakan lingkungan Python yang memenuhi persyaratan yang didokumentasikan:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Sebelum menjalankannya, penuhi [prasyarat evaluasi](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). Pengujian memuat konfigurasi dari `.azure/<environment>/.env`yang dipilih; pastikan lingkungan yang dimaksud telah dipilih. Input penting meliputi:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, dengan format yang diwajibkan oleh contoh saat ini (versi yang telah ditinjau menggunakan `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, yang digunakan sebagai deployment model penilai

Periksa pengujian untuk memahami pilihan evaluator, ambang batas, peran yang diwajibkan, dan biaya model. Proses yang selesai tidak otomatis berarti lolos gerbang kualitas; periksa skor, kasus yang gagal/atau mengalami kesalahan, serta hasil Foundry yang ditautkan.

### Ekstensi evaluasi AZD terpisah

Pengujian Python di atas merupakan **alur kerja khusus untuk contoh ini**. Ekstensi opsional `azure.ai.evaluations` memiliki alur kerja yang berbeda, dengan konfigurasi tersendiri. Ekstensi ini dipasang secara terpisah, dan tidak disertakan dalam bundel `evals/azure.eval.yaml` 1.0 yang tersedia secara umum: `microsoft.foundry` Untuk penyiapan ekstensi lengkap, lihat

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

alur kerja evaluasi dan migrasi [. Sejak agents extension beta.22, jangan gunakan perintah](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md)yang telah dihapus. Memasang ekstensi evaluasi tidak mengubah pengujian Python contoh ini atau membuat konfigurasi evaluasi secara otomatis. `azd ai agent eval` Untuk latihan

agen yang dihosting GA secara terpisah **, gunakan folder kosong di luar contoh lokakarya ini dan ikuti**, panduan Foundry lokal-ke-cloud [. Panduan ini menggunakan AZD 1.37.0+, bundel](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga), Python 3.13+, dan uv terkini. Anda akan memeriksa `microsoft.foundry` , melakukan pengujian lokal dengan Agent Inspector, men-deploy kode sumber untuk build Foundry jarak jauh, serta membuat `azure.yaml`dan meninjau dataset serta rubrik sebelum mengonfigurasi/. Jangan mengganti pengujian contoh ini atau menganggap bahwa pemasangan bundel akan mengubah model hosting-nya. `azd ai eval init --name quality`5.5 Red teaming AI dan evaluasi berkelanjutan

## Contoh saat ini menyediakan

. Penuhi prasyaratnya dan tinjau target serta biayanya sebelum menjalankan: [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py)Gunakan deployment pengujian yang diotorisasi dan data sintetis. Tinjau serangan dan hasil yang dihasilkan; pemindaian ini tidak membuktikan bahwa aplikasi aman atau patuh.

```bash
pytest tests/test_red_teaming.py -s
```

Panduan

observabilitas [juga menjelaskan evaluasi berkelanjutan yang dikonfigurasi saat container dimulai. Evaluasi ini menilai interaksi pengguna yang sebenarnya, bukan lalu lintas pengujian yang dihasilkan, dan dukungan evaluator berbeda-beda menurut wilayah. Tanpa interaksi, tidak ada entri evaluasi. Verifikasi versi contoh yang terpasang dan konfigurasi evaluator alih-alih berasumsi bahwa setiap deployment memiliki pengaturan default yang sama.](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) Autentikasi terpisah dari evaluasi. Ikuti pengaturan identitas dan

akses yang didokumentasikan untuk contoh ini. Tidak ada “fallback autentikasi dasar” yang terdokumentasi untuk melindungi endpoint publik./5.6 Latihan desain: penyesuaian untuk ritel

## Latihan desain, bukan deployment yang telah selesai

> [!WARNING]
> **Tuliskan rencana singkat yang membahas:**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Area

| Keputusan dan bukti yang perlu dikumpulkan | Tanggung jawab agen |
|------|----------------------------------|
| Mulai dengan satu agen, atau berikan alasan untuk memisahkan agen Shopper dan Loyalty serta logika peruteannya | Data |
| Tentukan katalog sintetis | dan dataset rewards serta pihak yang bertanggung jawab atas pembaruannya/Alat |
| Terapkan handler hanya-baca terlebih dahulu; tentukan otorisasi dan validasi untuk setiap operasi tulis | Model |
| Pilih versi model | yang tersedia/SKU dan verifikasi kuota; hindari menyediakan model yang tidak digunakan/Pengambilan informasi |
| Tentukan pengindeksan, dimensi embedding, kutipan, dan kontrol akses tingkat dokumen | Evaluasi |
| Tambahkan kasus jawaban yang diharapkan, pertanyaan yang tidak didukung, penggunaan alat, dan keselamatan dengan ambang batas yang eksplisit | Operasi |
| Tentukan telemetri, anggaran latensi | dan kesalahan, batas biaya, serta pihak yang bertanggung jawab atas pembersihan/Menyimpan |

tidak membuat contoh ini memuatnya. Temukan kode aplikasi yang membuat `custom-agents/shopper-agent-instructions.md` atau memperbarui agen, hubungkan instruksi yang telah ditinjau di sana, dan verifikasi versi agen yang dihasilkan sebelum pengujian. Instruksi tidak dapat memberikan akses ke data atau alat yang belum Anda terapkan./Terapkan satu perubahan setiap kali, deploy ulang komponen yang terdampak, lalu jalankan kembali pertanyaan baseline dan evaluasi Anda. Simpan revisi yang berfungsi sebagai pembanding. Untuk inspirasi arsitektur, lihat

cetak biru ritel [, yang juga bukan aplikasi ritel lengkap.](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md)DI AKHIR LAB INI, SEHARUSNYA ANDA SUDAH MEMILIKI

> [!NOTE]
> **Lanjutkan ke**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Menghapus Infrastruktur [Menghapus Infrastruktur](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->