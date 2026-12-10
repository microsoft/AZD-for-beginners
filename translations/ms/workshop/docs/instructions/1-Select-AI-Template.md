# 1. Pilih Templat

> [!TIP]
> **Pada akhir modul ini, anda akan dapat:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. Analogi Pembina

Membina aplikasi AI moden yang sedia untuk perusahaan _dari awal_ boleh menjadi sesuatu yang menggentarkan. Ia sedikit sebanyak seperti membina rumah baharu anda sendiri, bata demi bata. Ya, ia boleh dilakukan! Tetapi ini bukan cara yang paling berkesan untuk mendapatkan hasil akhir yang diingini! 

Sebaliknya, kita sering bermula dengan _pelan reka bentuk_, sedia ada dan bekerjasama dengan arkitek untuk menyesuaikannya mengikut keperluan peribadi kita. Itulah pendekatan yang perlu diambil semasa membina aplikasi pintar. Mula-mula, cari seni bina reka bentuk yang sesuai dengan ruang masalah anda. Kemudian bekerjasama dengan arkitek penyelesaian untuk menyesuaikan dan membangunkan penyelesaian bagi senario khusus anda.

Tetapi di manakah kita boleh mencari pelan reka bentuk ini? Dan bagaimana kita mencari arkitek yang sudi mengajar kita menyesuaikan dan melaksanakan pelan ini sendiri? Dalam bengkel ini, kami menjawab soalan tersebut dengan memperkenalkan tiga teknologi kepada anda:

1. [Azure Developer CLI](https://aka.ms/azd) - alat sumber terbuka yang mempercepat laluan pembangun daripada pembangunan setempat (bina) kepada pelaksanaan awan (hantar).
1. [Microsoft Foundry Templates](https://ai.azure.com/templates) - repositori sumber terbuka piawai yang mengandungi kod sampel, infrastruktur dan fail konfigurasi untuk melaksanakan seni bina penyelesaian AI.
1. [Mod Ejen GitHub Copilot](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) - ejen pengekodan berasaskan pengetahuan Azure yang boleh membimbing kita menelusuri asas kod dan membuat perubahan menggunakan bahasa semula jadi.

Dengan adanya alat ini, kita kini boleh _menemui_ templat yang sesuai, _melaksanakan_ templat itu untuk mengesahkan bahawa ia berfungsi, dan _menyesuaikan_ templat itu agar sesuai dengan senario khusus kita. Mari kita mulakan dan pelajari cara alat ini berfungsi.


---

## 2. Azure Developer CLI

Alat [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (atau `azd`) ialah alat baris perintah sumber terbuka yang dapat mempercepat perjalanan kod-ke-awan anda dengan set perintah mesra pembangun yang berfungsi secara konsisten merentas IDE anda (pembangunan) dan CI/CD (DevOps) persekitaran.

Dengan `azd`, perjalanan pelaksanaan anda boleh semudah yang berikut:

- `azd init` - Memulakan projek AI baharu daripada templat AZD sedia ada.
- `azd up` - Menyediakan infrastruktur dan melaksanakan aplikasi anda dalam satu langkah.
- `azd monitor` - Mendapatkan pemantauan dan diagnostik masa nyata untuk aplikasi yang telah dilaksanakan.
- `azd pipeline config` - Menyediakan saluran paip CI/CD untuk mengautomatikkan pelaksanaan ke Azure.

**🎯 | LATIHAN**: <br/> Terokai `azd` alat baris perintah dalam persekitaran bengkel semasa anda sekarang. Persekitaran ini mungkin GitHub Codespaces, bekas dev atau klon setempat dengan prasyarat yang telah dipasang. Mulakan dengan menaip perintah ini untuk melihat perkara yang boleh dilakukan oleh alat tersebut:

```bash title="" linenums="0"
azd help
```

![Aliran](../../../../../translated_images/ms/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. Templat AZD

Untuk `azd` melakukan perkara ini, ia perlu mengetahui infrastruktur yang hendak disediakan, tetapan konfigurasi yang hendak dikuatkuasakan dan aplikasi yang hendak dilaksanakan. Di sinilah [templat AZD](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) digunakan. 

Templat AZD ialah repositori sumber terbuka yang menggabungkan kod sampel dengan fail infrastruktur dan konfigurasi yang diperlukan untuk melaksanakan seni bina penyelesaian.
Dengan menggunakan pendekatan _Infrastruktur sebagai Kod_ (IaC) pendekatan ini membolehkan takrif sumber dan tetapan konfigurasi templat dikawal versinya (sama seperti kod sumber aplikasi) - sekali gus mewujudkan aliran kerja yang boleh digunakan semula dan konsisten merentas pengguna projek tersebut.

Apabila mencipta atau menggunakan semula templat AZD untuk _senario_ anda, pertimbangkan soalan berikut:

1. Apakah yang anda sedang bina? → Adakah terdapat templat yang menyediakan kod permulaan untuk senario tersebut?
1. Bagaimanakah penyelesaian anda direka bentuk? → Adakah terdapat templat yang mempunyai sumber yang diperlukan?
1. Bagaimanakah penyelesaian anda dilaksanakan? → Fikirkan tentang `azd deploy` cangkuk pra/dan pascapemprosesan!
1. Bagaimanakah anda boleh mengoptimumkannya lagi? → Fikirkan tentang pemantauan terbina dalam dan saluran paip automasi!

**🎯 | LATIHAN**: <br/> 
Lawati galeri [Awesome AZD](https://azure.github.io/awesome-azd/) dan gunakan penapis untuk meneroka lebih 250 templat yang tersedia pada masa ini. Lihat sama ada anda dapat mencari templat yang sesuai dengan _keperluan_ senario anda.

![Kod](../../../../../translated_images/ms/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. Templat Aplikasi AI

Bagi aplikasi berkuasa AI, Microsoft menyediakan templat khusus yang menampilkan **Microsoft Foundry** dan **Foundry Agents**. Templat ini mempercepat perjalanan anda untuk membina aplikasi pintar yang sedia untuk produksi.

### Templat Microsoft Foundry & Foundry Agents

Pilih templat di bawah untuk melaksanakannya. Setiap templat tersedia di [Awesome AZD](https://azure.github.io/awesome-azd/) dan boleh dimulakan dengan satu perintah.

| Templat | Perihalan | Perintah Pelaksanaan |
|----------|-------------|----------------|
| **[Sembang AI dengan RAG](https://github.com/Azure-Samples/azure-search-openai-demo)** | Aplikasi sembang berasaskan carian | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Mulakan dengan Ejen AI](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Aplikasi sembang berasaskan ejen; digunakan sepanjang bengkel ini | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Mulakan dengan Sembang AI](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Aplikasi sembang AI permulaan | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

Ini ialah pilihan alternatif: mulakan **satu** templat dalam direktori kosongnya sendiri. Argumen di hujung `.` memilih direktori tersebut; jika argumen itu tidak disertakan dalam versi AZD semasa, subdirektori yang dinamakan mengikut templat akan dicipta. Pemulaan memuat turun projek; `azd up` melakukan pelaksanaan berbayar selepas anda menyemak prasyarat, sumber, sokongan rantau dan kuota.

### Mula Pantas

1. **Semak imbas templat**: Lawati [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) dan tapis mengikut `AI`, `Agents`, atau `Microsoft Foundry`
2. **Pilih templat anda**: Pilih templat yang sepadan dengan kes penggunaan anda
3. **Mulakan**: Jalankan perintah `azd init` untuk templat pilihan anda
4. **Laksanakan**: Jalankan `azd up` untuk menyediakan dan melaksanakan

**🎯 | LATIHAN**: <br/>
Pilih salah satu templat di atas berdasarkan senario anda:

- **Meneruskan bengkel ini?** → Pilih **Mulakan dengan Ejen AI**
- **Membina sembang berasaskan carian?** → Terokai **Sembang AI dengan RAG** secara berasingan
- **Perlukan seni bina lain?** → Cari dalam galeri dan sahkan repositori sebenar, status pelaksanaan dan prasyarat

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Terokai Lebih Banyak Templat**
> Galeri [Awesome AZD](https://azure.github.io/awesome-azd/) mengandungi lebih 250 templat. Gunakan penapis untuk mencari templat yang memenuhi keperluan khusus anda dari segi bahasa, rangka kerja dan perkhidmatan Azure.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->