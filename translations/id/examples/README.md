# Contoh — Sumber Bahasa Inggris dan Sampel Azure

Ini adalah sampel pembelajaran, bukan aplikasi bersertifikat untuk produksi. Bacalah setiap
persyaratan, batasan, biaya, dan instruksi pembersihan sebelum menjalankan
perintah. Ketersediaan dan kuota Azure harus diperiksa dalam langganan Anda.

- [Beranda kursus](../README.md)
- [Instalasi](../docs/chapter-01-foundation/installation.md)
- [Pemecahan masalah](../docs/chapter-07-troubleshooting/common-issues.md)

## Apa yang sebenarnya ada secara lokal

Terdapat **empat sampel aplikasi** dan **satu kerangka infrastruktur**:

| Contoh | Implementasi lokal | Fokus pembelajaran | Level |
|---|---|---|---|
| [Simple Flask API](../../../examples/container-app/simple-flask-api) | Flask CRUD API, Dockerfile, Bicep, `azure.yaml` | Penyebaran container, probe, log | Pemula |
| [Microservices dua layanan](../../../examples/container-app/microservices) | Gateway Node.js dan layanan produk Python hanya baca, Dockerfile, Bicep, `azure.yaml` | Komunikasi HTTPS internal, penskalaan independen | Menengah |
| [Aplikasi basis data](../../../examples/database-app) | API baca Flask, Azure SQL, App Service, Bicep, `azure.yaml` | Konektivitas SQL, inisialisasi, log | Menengah |
| [Chat Azure OpenAI](../../../examples/azure-openai-chat) | CLI Python lokal, Azure OpenAI dan Key Vault Bicep, hanya infrastruktur `azure.yaml` | Penyediaan model, riwayat chat, perkiraan token | Menengah |
| [Infrastruktur retail](../../../examples/retail-multiagent-arm-template) | Template ARM, parameter, skrip deployment Bash; **hanya container hello-world** | Infrastruktur untuk aplikasi multi-agen masa depan | Lanjutan |

Skenario [retail](retail-scenario.md) adalah **cetakan arsitektur**, bukan
implementasi multi-agen lengkap. Tidak termasuk kode agen retail, frontend chat,
API router, pipeline data pencarian, CLI evaluasi, failover otomatis, atau
penguatan produksi. Ini harus dirancang, dibangun, dan diuji secara terpisah.

Gambaran umum [microservices](microservices/README.md) mengarah ke
sampel dua layanan yang dapat dijalankan; ini bukan direktori deploy lainnya.

## Jalur pembelajaran yang direkomendasikan

1. Deploy API Flask dan verifikasi `/health` serta operasi CRUD.
2. Deploy aplikasi basis data dan verifikasi lima produk yang sudah dipersiapkan.
3. Deploy contoh dua layanan dan verifikasi permintaan dari gateway ke produk.
4. Sediakan sumber daya chat dan jalankan CLI interaktif **secara lokal**.
5. Pelajari cetakan retail setelah menyelesaikan contoh kerja.

Perkiraan waktu sekitar 30–60 menit per sampel aplikasi termasuk persyaratan
dan verifikasi. Implementasi retail adalah proyek pengembangan terpisah, bukan
workshop 30 menit. Membaca arsitekturnya memakan waktu sekitar 2–3 jam;
implementasi dan kesiapan produksi bisa memakan waktu jauh lebih lama daripada
80–120 jam pengembangan ilustratif dalam panduan.

## Mulai cepat

Dari akar repositori, untuk sampel container pertama:

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Harapan: HTTP 200 dan JSON yang berisi `"status": "healthy"`.
Anda perlu menjalankan Docker untuk membangun container secara lokal.

Untuk chat, ikuti [README chat](azure-openai-chat/README.md): gunakan
`azd provision`, muat API key dari Key Vault ke shell saat ini, install
`src/requirements.txt`, dan jalankan `python src/chat.py`. Tidak ada layanan obrolan yang dihosting.

Untuk retail, gunakan [panduan ARM](retail-multiagent-arm-template/README.md).
Ini tidak memiliki `azure.yaml` dan **tidak** dikerahkan atau dihapus oleh `azd up`/`azd down`.

## Biaya dan batasan

- Semua penyebaran membuat sumber daya Azure yang dapat ditagih. Scale-to-zero hanya berlaku untuk
  komputasi aplikasi; ini tidak menghilangkan biaya registry, database, penyimpanan, pencarian, atau log.
- Harga tepat tergantung pada wilayah, mata uang, lalu lintas, model/SKU, dan retensi.
  Gunakan [kalkulator harga Azure](https://azure.microsoft.com/pricing/calculator/)
  sebelum penyebaran dan konfigurasikan anggaran di Azure Cost Management.
- Data CRUD Flask ada di memori, terbatas pada satu worker dan paling banyak satu replika secara
  default. Data ini hilang saat restart atau scale-to-zero. Ini bukan penyimpanan yang tahan lama.
- Mikroservis produk hanya mengekspos endpoint GET. Tidak termasuk layanan pesanan, layanan pengguna,
  database, Service Bus, implementasi C#, atau Go.
- Sumber daya Application Insights tidak otomatis menginstumen setiap aplikasi.
  Lihat masing-masing contoh untuk telemetri yang benar-benar dikirim.
- Contoh tidak mengimplementasikan autentikasi aplikasi. Tambahkan identitas, otorisasi,
  penyimpanan persisten, kontrol jaringan, pengujian, dan prosedur operasional sebelum produksi.

## Contoh Azure Eksternal — kloning secara terpisah

Tautan-tautan ini adalah referensi ke repositori terpisah, **bukan contoh lokal**.
Pemeliharanya memiliki instruksi pemasangan, implementasi, dependensi, dan biaya masing-masing.

| Contoh | Fokus |
|---|---|
| [Node.js + MongoDB todo](https://github.com/Azure-Samples/todo-nodejs-mongo) | Aplikasi Node.js dengan database |
| [C# + SQL todo](https://github.com/Azure-Samples/todo-csharp-sql) | C# dan Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | Frontend statis dengan C# Functions dan SQL |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Aplikasi serverless Python |
| [Container Apps store API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | Backend toko yang dikontainerisasi |
| [AI chat quickstart](https://github.com/Azure-Samples/get-started-with-ai-chat) | Aplikasi obrolan AI |
| [AI agents quickstart](https://github.com/Azure-Samples/get-started-with-ai-agents) | Aplikasi agen |
| [Search + OpenAI demo](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG dengan pencarian dan kutipan |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | Contoh AI percakapan |
| [Java on Container Apps](https://github.com/Azure-Samples/java-on-aca) | Mikroservis Java |

Temukan lebih banyak proyek di [galeri template AZD](https://azure.github.io/awesome-azd/).
Jangan mengasumsikan proyek eksternal mendukung `azd` tanpa memeriksa README saat ini.

## Struktur repositori

```text
examples/
├── azure-openai-chat/               # Local CLI + model infrastructure
├── container-app/
│   ├── simple-flask-api/            # Single Flask API
│   └── microservices/               # Gateway + read-only product service
├── database-app/                    # Flask + Azure SQL on App Service
├── microservices/README.md          # Navigation to the canonical example
├── retail-multiagent-arm-template/  # Infrastructure scaffold only
└── retail-scenario.md               # Architecture blueprint
```

Tidak ada `configurations/`, `scripts/`, atau direktori tes bersama yang dijanjikan oleh
indeks ini. File sebenarnya dan ide ekstensi opsional diidentifikasi di setiap panduan.

## Pembersihan

Untuk empat sampel AZD, jalankan ini **dari direktori sampel yang dipilih**:

```bash
azd down
```

Tinjau prompt penghapusan. Untuk retail, hapus hanya grup sumber daya khusus
yang Anda buat, menggunakan instruksi di panduan ARM-nya. Periksa Azure Cost Management
setelah pembersihan; data penagihan dapat tiba kemudian.

## Berkontribusi

Sertakan sumber, infrastruktur, konfigurasi penerapan, langkah pengaturan dan
verifikasi yang dapat ditindaklanjuti, batasan, dan instruksi pembersihan dengan setiap contoh aplikasi.
Beri label materi hanya arsitektur dan potongan kode yang tidak lengkap secara eksplisit.
Jangan mengklaim kesiapan produksi tanpa pengujian penerapan, fungsional, dan operasional.

[FAQ](../resources/faq.md) · [Panduan belajar](../resources/study-guide.md) ·
[Laporkan masalah](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->