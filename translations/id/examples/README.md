# Contoh — Sumber Berbahasa Inggris dan Azure Samples

Ini adalah sampel pembelajaran, bukan aplikasi yang tersertifikasi untuk produksi. Baca
prasyarat, batasan, biaya, dan petunjuk pembersihan setiap contoh sebelum
menjalankan perintah. Ketersediaan dan kuota Azure harus diperiksa dalam langganan Anda.

- [Beranda kursus](../README.md)
- [Instalasi](../docs/chapter-01-foundation/installation.md)
- [Pemecahan masalah](../docs/chapter-07-troubleshooting/common-issues.md)

## Apa yang tersedia secara lokal

Terdapat **empat sampel aplikasi** dan **satu kerangka infrastruktur**:

| Contoh | Implementasi lokal | Fokus pembelajaran | Tingkat |
|---|---|---|---|
| [API Flask sederhana](../../../examples/container-app/simple-flask-api) | API CRUD Flask, Dockerfile, Bicep, `azure.yaml` | Deployment kontainer, probe, log | Pemula |
| [Mikroservis dua layanan](../../../examples/container-app/microservices) | Gateway Node.js dan layanan produk Python hanya baca, Dockerfile, Bicep, `azure.yaml` | Komunikasi HTTPS internal, penskalaan independen | Menengah |
| [Aplikasi basis data](../../../examples/database-app) | API baca Flask, Azure SQL, App Service, Bicep, `azure.yaml` | Konektivitas SQL, inisialisasi, log | Menengah |
| [Chat Azure OpenAI](../../../examples/azure-openai-chat) | CLI Python lokal, akun Foundry tanpa kata sandi/proyek/Bicep model, hanya infrastruktur `azure.yaml` | Autentikasi Entra, Responses v1, riwayat chat | Menengah |
| [Infrastruktur ritel](../../../examples/retail-multiagent-arm-template) | Templat ARM, parameter, skrip deployment Bash; **hanya kontainer hello-world** | Infrastruktur untuk aplikasi multiagen mendatang | Lanjutan |

Adapun [skenario ritel](retail-scenario.md) adalah **cetak biru arsitektur**, bukan
implementasi multiagen yang lengkap. Tidak ada kode agen ritel, frontend chat,
API router, pipeline data pencarian, CLI evaluasi, failover otomatis, atau
penguatan keamanan produksi. Semua itu harus dirancang, dibangun, dan diuji secara terpisah.

Adapun [ikhtisar mikroservis](microservices/README.md) merujuk ke
sampel dua layanan yang dapat dijalankan; bukan direktori deployment lain.

## Apa yang telah divalidasi

Adapun [catatan validasi 10 Desember 2026](VALIDATION.md) mencantumkan pemeriksaan yang tepat
untuk setiap aplikasi lokal menggunakan azd 1.40.2. Ini mencakup pemeriksaan HTTP nyata,
pemanggilan model tanpa kata sandi, pemeriksaan persistensi SQL dan identitas terkelola, serta
telemetri lintas layanan jika diimplementasikan. Aplikasi chat tetap berupa
CLI lokal yang memanggil Azure, bukan aplikasi web yang dihosting.

Ritel memiliki bukti keberhasilan inferensi inventaris dan embedding, tetapi
kerangka multilokasi lengkapnya masih terblokir dan tidak ada aplikasi agen
yang berfungsi. Build image dev-container lengkap juga lolos, dengan batasan
jaringan paket pascapembuatan bawaan yang terdokumentasi. Anggap build sumber, build image,
pemeriksaan layanan aktif, dan deployment Azure lengkap sebagai hasil yang berbeda.

## Jalur pembelajaran yang disarankan

1. Deploy API Flask dan verifikasi `/health` serta operasi CRUD.
2. Deploy aplikasi basis data dan verifikasi lima produk awalnya.
3. Deploy contoh dua layanan dan verifikasi permintaan dari gateway ke layanan produk.
4. Siapkan sumber daya chat dan jalankan CLI interaktif **secara lokal**.
5. Pelajari cetak biru ritel setelah menyelesaikan contoh yang berfungsi.

Sediakan sekitar 30–60 menit untuk setiap sampel aplikasi, termasuk prasyarat dan
verifikasi. Implementasi ritel adalah proyek pengembangan tersendiri, bukan
lokakarya 30 menit. Membaca arsitekturnya memerlukan sekitar 2–3 jam; implementasi
dan kesiapan produksi dapat memakan waktu jauh lebih lama daripada perkiraan
80–120 jam pengembangan yang diberikan sebagai ilustrasi dalam panduan.

## Mulai cepat

Dari direktori root repositori, untuk sampel kontainer pertama:

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Hasil yang diharapkan: HTTP 200 dan JSON yang berisi `"status": "healthy"`.
Docker harus berjalan untuk build kontainer lokal.

Untuk chat, ikuti [README chat](azure-openai-chat/README.md): gunakan
`azd provision`, muat output endpoint nonrahasia/deployment, masuk menggunakan
Azure CLI, instal `src/requirements.txt`, dan jalankan `python src/chat.py`.
Tidak ada layanan chat yang dihosting maupun kunci API yang perlu diambil.

Untuk ritel, gunakan [panduan ARM](retail-multiagent-arm-template/README.md).
Panduan tersebut tidak memiliki `azure.yaml` dan **tidak** di-deploy atau dihapus oleh `azd up`/`azd down`.

## Biaya dan batasan

- Semua deployment membuat sumber daya Azure yang dikenai biaya. Penskalaan ke nol hanya berlaku untuk
  komputasi aplikasi; hal ini tidak menghilangkan biaya registry, basis data, penyimpanan, pencarian, atau log.
- Harga tepatnya bergantung pada wilayah, mata uang, lalu lintas, model/SKU, dan retensi.
  Gunakan [kalkulator harga Azure](https://azure.microsoft.com/pricing/calculator/)
  sebelum deployment dan konfigurasikan anggaran di Azure Cost Management.
- Data CRUD Flask disimpan dalam memori, dibatasi secara default pada satu worker dan paling banyak satu replika
  Data ini hilang saat dimulai ulang atau diskalakan ke nol. Ini bukan penyimpanan persisten.
- Mikroservis produk hanya menyediakan endpoint GET. Tidak ada layanan pesanan, layanan
  pengguna, basis data, Service Bus, implementasi C#, atau Go yang disertakan.
- Sumber daya Application Insights tidak secara otomatis menginstrumentasi setiap aplikasi.
  Lihat setiap contoh untuk mengetahui telemetri yang benar-benar dihasilkan.
- Sampel tidak menerapkan autentikasi aplikasi. Tambahkan identitas, otorisasi,
  penyimpanan persisten, kontrol jaringan, pengujian, dan prosedur operasional sebelum produksi.

## Azure Samples eksternal — kloning secara terpisah

Tautan ini merujuk ke repositori terpisah, **bukan contoh lokal**.
Pengelolanya bertanggung jawab atas petunjuk penyiapan, implementasi, dependensi, dan biaya.

| Sampel | Fokus |
|---|---|
| [Todo Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) | Aplikasi Node.js dengan basis data |
| [C# + SQL todo](https://github.com/Azure-Samples/todo-csharp-sql) | C# dan Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | Frontend statis dengan C# Functions dan SQL |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Aplikasi serverless Python |
| [API toko Container Apps](https://github.com/Azure-Samples/container-apps-store-api-microservice) | Backend toko dalam kontainer |
| [Mulai cepat chat AI](https://github.com/Azure-Samples/get-started-with-ai-chat) | Aplikasi chat AI |
| [Mulai cepat agen AI](https://github.com/Azure-Samples/get-started-with-ai-agents) | Aplikasi agen |
| [Demo Search + OpenAI](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG dengan pencarian dan sitasi |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | Sampel AI percakapan |
| [Java di Container Apps](https://github.com/Azure-Samples/java-on-aca) | Mikroservis Java |

**Status upstream diperiksa pada 10 Desember 2026:** keempat `todo-*` repositori
dan `contoso-chat` dalam tabel ini **telah diarsipkan**. Gunakan repositori tersebut hanya sebagai
referensi historis, bukan titik awal deployment saat ini. Lima repositori lainnya
tidak diarsipkan. Adapun [tindak lanjut yang disematkan](VALIDATION.md#external-source-pins-and-validation-scope)
mencatat 11 pemeriksaan build/pengujian komponen yang selesai dari 20, termasuk transport paket publik
alternatif. Sembilan unit masih terblokir; tidak satu pun aplikasi eksternal
ini menerima deployment Azure baru dalam audit ini.

Temukan lebih banyak proyek di [galeri templat AZD](https://azure.github.io/awesome-azd/).
Jangan berasumsi bahwa proyek eksternal mendukung `azd` tanpa memeriksa README terkininya.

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

Tidak ada `configurations/`, `scripts/`, atau direktori pengujian bersama yang dijanjikan oleh
indeks ini. File yang sebenarnya dan ide ekstensi opsional dijelaskan dalam setiap panduan.

## Pembersihan

Untuk keempat sampel AZD, jalankan perintah ini **dari direktori sampel yang dipilih**:

```bash
azd down
```

Tinjau permintaan konfirmasi penghapusan. Untuk ritel, hapus hanya grup sumber daya khusus
yang Anda buat, dengan mengikuti petunjuk dalam panduan ARM-nya. Periksa Azure Cost Management
setelah pembersihan; data penagihan dapat muncul belakangan. Pastikan penghapusan telah selesai,
bukan sekadar diajukan. Jangan hapus proyek Foundry yang digunakan kembali atau hapus permanen
item yang telah dihapus sementara tanpa peninjauan kepemilikan terpisah dan persetujuan eksplisit.

## Berkontribusi

Sertakan sumber, infrastruktur, konfigurasi deployment, langkah penyiapan dan
verifikasi yang dapat diikuti, batasan, serta petunjuk pembersihan untuk setiap
sampel aplikasi. Beri label yang jelas pada materi yang hanya berupa arsitektur dan cuplikan yang belum lengkap.
Jangan mengklaim kesiapan produksi tanpa pengujian deployment, fungsional, dan operasional.

[FAQ](../resources/faq.md) · [Panduan belajar](../resources/study-guide.md) ·
[Laporkan masalah](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->