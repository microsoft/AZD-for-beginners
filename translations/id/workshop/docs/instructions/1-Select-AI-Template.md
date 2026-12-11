# 1. Pilih Template

> [!TIP]
> **Di akhir modul ini, Anda akan mampu:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. Analogi Seorang Pembangun

Membangun aplikasi AI modern yang siap untuk perusahaan _dari awal_ bisa terasa menakutkan. Rasanya seperti membangun rumah baru sendirian, bata demi bata. Ya, itu bisa dilakukan! Namun, ini bukan cara paling efektif untuk mendapatkan hasil akhir yang diinginkan! 

Sebaliknya, kita sering memulai dengan _cetak biru desain_, yang sudah ada, lalu bekerja sama dengan arsitek untuk menyesuaikannya dengan kebutuhan pribadi kita. Dan pendekatan itulah yang tepat untuk membangun aplikasi cerdas. Pertama, temukan arsitektur desain yang sesuai dengan masalah Anda. Kemudian, bekerja samalah dengan arsitek solusi untuk menyesuaikan dan mengembangkan solusi bagi skenario spesifik Anda.

Namun, di mana kita dapat menemukan cetak biru desain ini? Dan bagaimana kita menemukan arsitek yang bersedia mengajari kita menyesuaikan dan menerapkan cetak biru ini sendiri? Dalam lokakarya ini, kami menjawab pertanyaan tersebut dengan memperkenalkan tiga teknologi:

1. [Azure Developer CLI](https://aka.ms/azd) - alat sumber terbuka yang mempercepat perjalanan pengembang dari pengembangan lokal (membangun) hingga penerapan di cloud (merilis).
1. [Microsoft Foundry Templates](https://ai.azure.com/templates) - repositori sumber terbuka terstandardisasi yang berisi kode contoh, infrastruktur, dan file konfigurasi untuk menerapkan arsitektur solusi AI.
1. [Mode Agen GitHub Copilot](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) - agen pengodean yang dibekali pengetahuan Azure, yang dapat memandu kita menjelajahi basis kode dan membuat perubahan menggunakan bahasa alami.

Dengan alat-alat ini, kini kita dapat _menemukan_ template yang tepat, _menerapkannya_ untuk memvalidasi bahwa template tersebut berfungsi, lalu _menyesuaikannya_ agar sesuai dengan skenario spesifik kita. Mari kita mulai dan pelajari cara kerja semua ini.


---

## 2. Azure Developer CLI

Azure Developer CLI [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (atau `azd`) adalah alat baris perintah sumber terbuka yang dapat mempercepat perjalanan kode ke cloud Anda dengan serangkaian perintah yang ramah pengembang dan berfungsi secara konsisten di berbagai lingkungan IDE (pengembangan) dan CI/CD (DevOps) .

Dengan `azd`, perjalanan penerapan Anda bisa sesederhana ini:

- `azd init` - Menginisialisasi proyek AI baru dari template AZD yang sudah ada.
- `azd up` - Menyediakan infrastruktur dan menerapkan aplikasi Anda dalam satu langkah.
- `azd monitor` - Mendapatkan pemantauan dan diagnostik secara real-time untuk aplikasi yang telah diterapkan.
- `azd pipeline config` Siapkan pipeline CI/CD untuk mengotomatiskan penerapan ke Azure.

**🎯 | LATIHAN**: <br/> Jelajahi `azd` alat baris perintah di lingkungan lokakarya Anda saat ini. Lingkungan ini bisa berupa GitHub Codespaces, dev container, atau klon lokal dengan prasyarat yang telah terpasang. Mulailah dengan mengetik perintah ini untuk melihat kemampuan alat tersebut:

```bash title="" linenums="0"
azd help
```

![Flow](../../../../../translated_images/id/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. Template AZD

Agar `azd` dapat melakukannya, AZD perlu mengetahui infrastruktur yang harus disediakan, pengaturan konfigurasi yang harus diterapkan, dan aplikasi yang harus diterapkan. Di sinilah [template AZD](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) berperan. 

Template AZD adalah repositori sumber terbuka yang menggabungkan kode contoh dengan file infrastruktur dan konfigurasi yang diperlukan untuk menerapkan arsitektur solusi.
Dengan menggunakan pendekatan _Infrastruktur sebagai Kode_ (IaC) , definisi sumber daya template dan pengaturan konfigurasi dapat dikontrol versinya (sama seperti kode sumber aplikasi) —sehingga menciptakan alur kerja yang dapat digunakan kembali dan konsisten bagi para pengguna proyek tersebut.

Saat membuat atau menggunakan kembali template AZD untuk _skenario_ Anda, pertimbangkan pertanyaan berikut:

1. Apa yang sedang Anda bangun? → Apakah ada template dengan kode awal untuk skenario tersebut?
1. Bagaimana arsitektur solusi Anda? → Apakah ada template yang memiliki sumber daya yang diperlukan?
1. Bagaimana solusi Anda diterapkan? → Pertimbangkan `azd deploy` hook pra-pemrosesan/dan pascapemrosesan!
1. Bagaimana Anda dapat mengoptimalkannya lebih lanjut? → Pertimbangkan pemantauan bawaan dan pipeline otomatisasi!

**🎯 | LATIHAN**: <br/> 
Kunjungi [Awesome AZD](https://azure.github.io/awesome-azd/) Gallery dan gunakan filter untuk menjelajahi lebih dari 250 template yang tersedia saat ini. Coba temukan template yang sesuai dengan _kebutuhan_ skenario Anda.

![Code](../../../../../translated_images/id/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. Template Aplikasi AI

Untuk aplikasi yang didukung AI, Microsoft menyediakan template khusus yang dilengkapi **Microsoft Foundry** dan **Foundry Agents**. Template ini mempercepat perjalanan Anda dalam membangun aplikasi cerdas yang siap produksi.

### Template Microsoft Foundry & Foundry Agents

Pilih template di bawah untuk diterapkan. Setiap template tersedia di [Awesome AZD](https://azure.github.io/awesome-azd/) dan dapat diinisialisasi dengan satu perintah.

| Template | Deskripsi | Perintah Penerapan |
|----------|-------------|----------------|
| **[Obrolan AI dengan RAG](https://github.com/Azure-Samples/azure-search-openai-demo)** | Aplikasi obrolan yang didasarkan pada hasil pencarian | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Memulai dengan Agen AI](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Aplikasi obrolan berbasis agen; digunakan sepanjang lokakarya ini | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Memulai dengan Obrolan AI](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Aplikasi obrolan AI pemula | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

Semua ini merupakan alternatif: inisialisasi **satu** template di direktorinya sendiri yang masih kosong. Argumen di akhir `.` memilih direktori tersebut; jika dihilangkan pada versi AZD saat ini, direktori bernama template akan dibuat. Inisialisasi mengunduh proyek; `azd up` menjalankan penerapan berbayar setelah Anda meninjau prasyarat, sumber daya, dukungan wilayah, dan kuota.

### Mulai Cepat

1. **Jelajahi template**: Kunjungi [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) dan filter berdasarkan `AI`, `Agents`, atau `Microsoft Foundry`
2. **Pilih template Anda**: Pilih template yang sesuai dengan kasus penggunaan Anda
3. **Inisialisasi**: Jalankan perintah `azd init` untuk template yang Anda pilih
4. **Terapkan**: Jalankan `azd up` untuk menyediakan sumber daya dan menerapkan

**🎯 | LATIHAN**: <br/>
Pilih salah satu template di atas berdasarkan skenario Anda:

- **Melanjutkan lokakarya ini?** → Pilih **Memulai dengan Agen AI**
- **Membangun obrolan yang didasarkan pada hasil pencarian?** → Jelajahi **Obrolan AI dengan RAG** secara terpisah
- **Memerlukan arsitektur lain?** → Cari di galeri dan verifikasi repositori sebenarnya, status implementasi, dan prasyaratnya

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Jelajahi Lebih Banyak Template**
> Galeri [Awesome AZD](https://azure.github.io/awesome-azd/) berisi lebih dari 250 template. Gunakan filter untuk menemukan template yang sesuai dengan persyaratan spesifik Anda terkait bahasa, kerangka kerja, dan layanan Azure.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->