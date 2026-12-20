# Contoh — Sumber Bahasa Inggeris dan Azure Samples

Ini ialah sampel pembelajaran, bukan aplikasi yang diperakui untuk pengeluaran. Baca
prasyarat, batasan, kos dan arahan pembersihan setiap contoh sebelum
menjalankan perintah. Ketersediaan dan kuota Azure mesti disemak dalam langganan anda.

- [Halaman utama kursus](../README.md)
- [Pemasangan](../docs/chapter-01-foundation/installation.md)
- [Penyelesaian masalah](../docs/chapter-07-troubleshooting/common-issues.md)

## Apa yang sebenarnya tersedia secara setempat

Terdapat **empat sampel aplikasi** dan **satu rangka infrastruktur**:

| Contoh | Pelaksanaan setempat | Fokus pembelajaran | Tahap |
|---|---|---|---|
| [API Flask ringkas](../../../examples/container-app/simple-flask-api) | API CRUD Flask, Dockerfile, Bicep, `azure.yaml` | Penggunaan kontena, probe, log | Pemula |
| [Mikroperkhidmatan dua perkhidmatan](../../../examples/container-app/microservices) | Gerbang Node.js dan perkhidmatan produk Python baca sahaja, Dockerfile, Bicep, `azure.yaml` | Komunikasi HTTPS dalaman, penskalaan bebas | Pertengahan |
| [Aplikasi pangkalan data](../../../examples/database-app) | API baca Flask, Azure SQL, App Service, Bicep, `azure.yaml` | Kesambungan SQL, pemulaan, log | Pertengahan |
| [Sembang Azure OpenAI](../../../examples/azure-openai-chat) | CLI Python setempat, akaun Foundry tanpa kata laluan/projek/Bicep model, infrastruktur sahaja `azure.yaml` | Pengesahan Entra, Responses v1, sejarah sembang | Pertengahan |
| [Infrastruktur runcit](../../../examples/retail-multiagent-arm-template) | Templat ARM, parameter, skrip penggunaan Bash; **kontena hello-world sahaja** | Infrastruktur untuk aplikasi berbilang ejen pada masa hadapan | Lanjutan |

Dokumen [senario runcit](retail-scenario.md) ialah **cetak biru seni bina**, bukan
pelaksanaan berbilang ejen yang lengkap. Tiada kod ejen runcit, bahagian hadapan sembang,
API penghala, saluran paip data carian, CLI penilaian, failover automatik atau
pengerasan pengeluaran disertakan. Semua ini mesti direka, dibina dan diuji secara berasingan.

Dokumen [gambaran keseluruhan mikroperkhidmatan](microservices/README.md) merujuk kepada
sampel dua perkhidmatan yang boleh dijalankan; ia bukan direktori penggunaan yang lain.

## Apa yang telah disahkan

Dokumen [rekod pengesahan 10 Disember 2026](VALIDATION.md) menyenaraikan semakan tepat
bagi setiap aplikasi setempat menggunakan azd 1.40.2. Ini termasuk semakan HTTP sebenar,
panggilan model tanpa kata laluan, semakan kegigihan SQL dan identiti terurus, serta
telemetri rentas perkhidmatan jika dilaksanakan. Aplikasi sembang kekal sebagai
CLI setempat yang memanggil Azure, bukan aplikasi web yang dihoskan.

Senario runcit mempunyai bukti inferens inventori dan pembenaman yang berjaya, tetapi
rangka berbilang rantau yang lengkap masih tersekat dan tiada aplikasi ejen yang berfungsi
disediakan. Binaan imej dev-container penuh juga lulus, dengan batasan rangkaian pakej
pasca penciptaan lalai yang didokumenkan. Anggap binaan sumber, binaan imej,
semakan perkhidmatan langsung dan penggunaan Azure lengkap sebagai hasil yang berbeza.

## Laluan pembelajaran yang disyorkan

1. Gunakan API Flask dan sahkan `/health` serta operasi CRUD.
2. Gunakan aplikasi pangkalan data dan sahkan lima produk yang telah diisi awal.
3. Gunakan contoh dua perkhidmatan dan sahkan permintaan daripada gerbang kepada perkhidmatan produk.
4. Peruntukkan sumber sembang dan jalankan CLI interaktif **secara setempat**.
5. Kaji cetak biru runcit selepas melengkapkan contoh yang berfungsi.

Peruntukkan kira-kira 30–60 minit bagi setiap sampel aplikasi termasuk prasyarat dan
pengesahan. Pelaksanaan runcit ialah projek pembangunan berasingan, bukan
bengkel 30 minit. Membaca seni binanya mengambil masa kira-kira 2–3 jam; pelaksanaan
dan persediaan untuk pengeluaran boleh mengambil masa yang jauh lebih lama daripada
anggaran ilustratif 80–120 jam pembangunan dalam panduan.

## Mula pantas

Dari akar repositori, untuk sampel kontena pertama:

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Dijangka: HTTP 200 dan JSON yang mengandungi `"status": "healthy"`.
Docker perlu berjalan untuk binaan kontena setempat.

Untuk sembang, ikuti [README sembang](azure-openai-chat/README.md): gunakan
`azd provision`, muatkan output titik akhir bukan rahsia/dan penggunaan, log masuk dengan
Azure CLI, pasang `src/requirements.txt`, dan jalankan `python src/chat.py`.
Tiada perkhidmatan sembang yang dihoskan dan tiada kunci API untuk diambil.

Untuk runcit, gunakan [panduan ARM](retail-multiagent-arm-template/README.md).
Ia tidak mempunyai `azure.yaml` dan **tidak** digunakan atau dibuang oleh `azd up`/`azd down`.

## Kos dan batasan

- Semua penggunaan menghasilkan sumber Azure yang dikenakan bayaran. Penskalaan kepada sifar hanya terpakai pada
  komputeran aplikasi; ia tidak menghapuskan kos pendaftaran, pangkalan data, storan, carian atau log.
- Harga tepat bergantung pada rantau, mata wang, trafik,/SKU model dan pengekalan.
  Gunakan [kalkulator harga Azure](https://azure.microsoft.com/pricing/calculator/)
  sebelum penggunaan dan konfigurasikan belanjawan dalam Azure Cost Management.
- Data CRUD Flask berada dalam memori, terhad kepada satu pekerja dan paling banyak satu replika secara
  lalai. Data hilang apabila dimulakan semula atau diskalakan kepada sifar. Ini bukan storan tahan lama.
- Mikroperkhidmatan produk hanya mendedahkan titik akhir GET. Tiada perkhidmatan pesanan,
  perkhidmatan pengguna, pangkalan data, Service Bus atau pelaksanaan C#atau Go disertakan.
- Sumber Application Insights tidak menginstrumentasikan setiap aplikasi secara automatik.
  Rujuk setiap contoh untuk mengetahui telemetri yang benar-benar dihantar.
- Sampel tidak melaksanakan pengesahan aplikasi. Tambahkan identiti, kebenaran,
  storan berterusan, kawalan rangkaian, ujian dan prosedur operasi sebelum pengeluaran.

## Azure Samples luaran — klon secara berasingan

Pautan ini ialah rujukan kepada repositori berasingan, **bukan contoh setempat**.
Penyelenggaranya bertanggungjawab terhadap arahan persediaan, pelaksanaan, kebergantungan dan kos.

| Sampel | Fokus |
|---|---|
| [Senarai tugasan Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) | Aplikasi Node.js dengan pangkalan data |
| [C# + senarai tugasan SQL](https://github.com/Azure-Samples/todo-csharp-sql) | C# dan Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | Bahagian hadapan statik dengan C# Functions dan SQL |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Aplikasi Python tanpa pelayan |
| [API kedai Container Apps](https://github.com/Azure-Samples/container-apps-store-api-microservice) | Bahagian belakang kedai dalam kontena |
| [Mula pantas sembang AI](https://github.com/Azure-Samples/get-started-with-ai-chat) | Aplikasi sembang AI |
| [Mula pantas ejen AI](https://github.com/Azure-Samples/get-started-with-ai-agents) | Aplikasi ejen |
| [Demo Search + OpenAI](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG dengan carian dan petikan |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | Sampel AI perbualan |
| [Java pada Container Apps](https://github.com/Azure-Samples/java-on-aca) | Mikroperkhidmatan Java |

**Status huluan disemak pada 10 Disember 2026:** empat repositori `todo-*` dalam jadual ini
dan `contoso-chat` telah **diarkibkan**. Simpan sebagai
rujukan sejarah sahaja, bukan titik permulaan penggunaan semasa. Lima repositori lain
tidak diarkibkan. Dokumen [tindakan susulan yang disematkan](VALIDATION.md#external-source-pins-and-validation-scope)
merekodkan 11 semakan binaan/dan ujian komponen yang selesai daripada 20, termasuk pengangkutan pakej awam
alternatif. Sembilan unit masih tersekat; tiada aplikasi luaran ini
menerima penggunaan Azure baharu dalam audit ini.

Temui lebih banyak projek dalam [galeri templat AZD](https://azure.github.io/awesome-azd/).
Jangan anggap projek luaran menyokong `azd` tanpa menyemak README semasanya.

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

Tiada `configurations/`, `scripts/`atau direktori ujian bersama yang dijanjikan oleh
indeks ini. Fail sebenar dan idea peluasan pilihan dikenal pasti dalam setiap panduan.

## Pembersihan

Untuk empat sampel AZD, jalankan ini **dari direktori sampel yang dipilih**:

```bash
azd down
```

Semak gesaan pemadaman. Untuk runcit, padamkan hanya kumpulan sumber khusus
yang anda cipta, menggunakan arahan dalam panduan ARMnya. Semak Azure Cost Management
selepas pembersihan; data pengebilan mungkin tiba kemudian. Sahkan bahawa pemadaman telah selesai,
bukan sekadar dihantar. Jangan buang projek Foundry yang digunakan semula atau hapuskan
item yang dipadam secara lembut tanpa semakan pemilikan berasingan dan kelulusan jelas.

## Menyumbang

Sertakan sumber, infrastruktur, konfigurasi penggunaan, langkah persediaan dan
pengesahan yang boleh dilaksanakan, batasan serta arahan pembersihan bersama setiap
sampel aplikasi. Labelkan bahan seni bina sahaja dan cebisan kod yang tidak lengkap dengan jelas.
Jangan dakwa kesediaan untuk pengeluaran tanpa ujian penggunaan, fungsi dan operasi.

[Soalan lazim](../resources/faq.md) · [Panduan belajar](../resources/study-guide.md) ·
[Laporkan isu](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->