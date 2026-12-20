# Sembang Azure OpenAI Tanpa Kata Laluan

Contoh peringkat pertengahan ini mencipta **akaun Microsoft Foundry khusus, projek,
dan deployment model**, kemudian menjalankan CLI sembang Python pada mesin anda. Ia menggunakan
log masuk Microsoft Entra dan OpenAI **v1 Responses API**. Tiada kunci API, kata laluan,
rahsia Key Vault atau aplikasi sembang yang dihoskan diperlukan.

Lalai ialah `gpt-6.1-sol`, versi `2026-09-29`, `GlobalStandard`, kapasiti 10.
Katalog model Azure melaporkan versi ini sebagai `GenerallyAvailable` di East US 2
pada 10 Disember 2026. Ketersediaan dan kuota bergantung pada langganan anda. Semak
katalog semasa dan [panduan kitar hayat model](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
sebelum penggunaan; jangan pilih versi yang tidak digunakan lagi atau telah ditamatkan.

## Perkara yang akan anda pelajari

- Sediakan projek Foundry dan model terpencil menggunakan azd/Bicep.
- Berikan identiti yang telah log masuk `Cognitive Services OpenAI User` akses.
- Gunakan penyegaran token automatik tanpa menyimpan kelayakan dalam aplikasi.
- Kekalkan sejarah perbualan secara setempat dan tafsirkan penggunaan tanpa mereka-reka kos.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Prasyarat

Gunakan versi stabil semasa [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(versi keluaran yang disahkan: **1.40.2**), Azure CLI dan Python **3.11+**. Akaun yang menjalankan
pelaksanaan mesti dibenarkan untuk mencipta sumber Foundry, pelaksanaan model dan
penetapan peranan. Inferens menggunakan identiti yang telah log masuk, bukan kebenaran pengurusan sumber
sahaja.

```bash
azd auth login
az login
azd version
az version
```

Pilih langganan yang dimaksudkan untuk setiap alat. Jangan salin token atau butiran akaun
ke dalam kod sumber, tangkapan skrin, laporan isu atau perihalan PR.

## Sediakan dan jalankan

Dari direktori akar repositori, mulakan persekitaran sampel:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Semak perubahan sumber dan penetapan peranan sebelum menerima. Tiada
perkhidmatan aplikasi dalam `azure.yaml`; `azd provision` mencipta infrastruktur.
Projek itu dinamakan `chat-learning` dalam akaun yang baru dibuat.

**Bash:**

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

**PowerShell:**

```powershell
$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT
$env:AZURE_OPENAI_MODEL = azd env get-value AZURE_OPENAI_MODEL
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r src\requirements.txt
python src\chat.py
```

Dijangka: nama model dan had token dipaparkan, diikuti oleh `You:`. Minta
ucapan ringkas. Respons yang berjaya mengandungi teks dan bilangan token bukan sifar.
SDK menggunakan `DefaultAzureCredential` dan menyegarkan token secara automatik.
Pengesahan kunci setempat dilumpuhkan pada akaun.

Arahan: `stats`, `clear`, dan `quit`/`exit`. `clear` membuang sejarah perbualan
tetapi mengekalkan jumlah penggunaan sesi. Permintaan menetapkan `store=False`; aplikasi
menyimpan sejarahnya hanya dalam ingatan. Ini bukan jaminan ketiadaan log atau penyimpanan di pihak perkhidmatan:
semak dasar pengendalian data perkhidmatan anda.

## Konfigurasi dan kos

| Pemboleh ubah masa jalan | Maksud |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Titik akhir sumber HTTPS yang diperlukan, tanpa laluan API |
| `AZURE_OPENAI_MODEL` | Nama deployment; lalai `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Had output termasuk penaakulan; lalai 4096, julat 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Kadar USD pilihan bagi setiap 1,000 token input |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Kadar USD pilihan bagi setiap 1,000 token output |

Tetapkan **kedua-dua** harga atau tiada satu pun. Tanpanya CLI melaporkan `not configured`,
anggaran bukan sifar dolar yang mengelirukan. Kadar tidak sekali-kali disimpulkan daripada
nama. Anggaran yang dikonfigurasikan tidak mengambil kira diskaun input cache, SKU/rantau
perbezaan, percubaan semula atau cukai; sahkan [harga semasa](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

Untuk memilih model semasa yang lain, ubah `openAIModelName`, `openAIModelVersion`,
dan `openAICapacity` dalam `infra/main.bicep`, semak kitar hayat katalog/SKU/kuota, dan
sediakan semula. Pemboleh ubah model masa jalan hanya memilih deployment sedia ada.
Contoh ini sengaja tidak menyertakan temperature, yang tidak disokong oleh setiap
model penaakulan. Ia menggunakan `max_output_tokens` dan bukannya legasi `max_tokens`.

## Sahkan dan selesaikan masalah

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Ini ialah ujian regresi olokan, bukan bukti inferens awan. Sahkan inferens langsung
dengan menjalankan CLI selepas penyediaan. Uji konteks dengan memintanya mengingati
`cedar`, kemudian tanya perkataan yang anda berikan. Pilihan kata model yang tepat berbeza-beza.

- **403:** semak tenant yang sedang dilog masuk dan `Cognitive Services OpenAI User` peranan;
  penetapan peranan baharu mungkin mengambil masa beberapa minit untuk disebarkan.
- **404:** semak titik akhir, nama penggunaan, status model dan persekitaran yang dipilih.
- **429:** tunggu dan sahkan kuota serantau. Giliran yang gagal tidak dimasukkan ke dalam sejarah setempat.
- **Respons tidak lengkap:** tingkatkan bajet token output atau periksa penapis kandungan.
- **Perbualan panjang:** gunakan `clear`; sampel ini tidak memangkas konteks.

Titik akhir awam didayakan untuk pembelajaran. Tambahkan pengesahan aplikasi, rangkaian
kawalan, penilaian, pemantauan dan penyimpanan berterusan sebelum membina perkhidmatan terhos.
Projek ini tidak menggunakan ejen, failover automatik atau pengukuhan keselamatan untuk produksi.

## Pembersihan

Daripada direktori sampel ini, semak sumber yang tepat sebelum mengesahkan:

```bash
azd down
```

**Migrasi:** semakan terdahulu mencipta akaun OpenAI berasaskan kunci API dan Key
Vault. Semakan ini mencipta akaun tanpa kata laluan yang berbeza/topologi projek.
Gunakan **persekitaran baharu**, kemudian semak dan alih keluar secara berasingan mana-mana persekitaran lama;
penggunaan semula secara berperingkat tidak memadam peti besi lama secara automatik/rahsia.

[API v1 dan pengesahan](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Indeks contoh](../README.md) · [Laman utama kursus](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->