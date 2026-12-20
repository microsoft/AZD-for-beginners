# Obrolan Azure OpenAI Tanpa Kata Sandi

Contoh tingkat menengah ini membuat sebuah **akun Microsoft Foundry khusus, proyek,
dan deployment model**, lalu menjalankan CLI chat Python di komputer Anda. Contoh ini menggunakan
autentikasi Microsoft Entra dan OpenAI **v1 Responses API**. Tidak diperlukan kunci API, kata sandi,
rahasia Key Vault, atau aplikasi chat yang dihosting.

Default-nya adalah `gpt-6.1-sol`, versi `2026-09-29`, `GlobalStandard`, kapasitas 10.
Katalog model Azure melaporkan versi ini sebagai `GenerallyAvailable` di East US 2
pada 10 Desember 2026. Ketersediaan dan kuota bergantung pada langganan Anda. Periksa
katalog saat ini dan [panduan siklus hidup model](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
sebelum penerapan; jangan pilih versi yang sudah tidak digunakan atau dihentikan.

## Yang akan Anda pelajari

- Sediakan proyek dan model Foundry terisolasi dengan azd/Bicep.
- Berikan kepada identitas yang telah masuk `Cognitive Services OpenAI User` akses.
- Gunakan penyegaran token otomatis tanpa menyimpan kredensial di aplikasi.
- Simpan riwayat percakapan secara lokal dan pahami penggunaan tanpa mengada-adakan biaya.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Prasyarat

Gunakan versi stabil terbaru [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(rilis diperiksa: **1.40.2**), Azure CLI, dan Python **3.11+**. Akun yang melakukan
deployment harus diizinkan untuk membuat resource Foundry, deployment model, dan
penetapan peran. Inferensi menggunakan identitas yang sudah masuk, bukan hanya
izin pengelolaan resource.

```bash
azd auth login
az login
azd version
az version
```

Pilih langganan yang dimaksud untuk setiap alat. Jangan salin token atau akun beserta
rinciannya ke kode sumber, tangkapan layar, laporan masalah, atau deskripsi PR.

## Sediakan dan jalankan

Dari direktori root repositori, inisialisasi lingkungan sampel:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Tinjau perubahan resource dan penetapan peran sebelum menerima. Tidak ada
layanan aplikasi di `azure.yaml`; `azd provision` membuat infrastruktur.
Proyek ini bernama `chat-learning` di dalam akun yang baru dibuat.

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

Diharapkan: nama model dan batas token muncul, diikuti oleh `You:`. Mintalah
sapaan singkat. Respons yang berhasil mencakup teks dan jumlah token bukan nol.
SDK menggunakan `DefaultAzureCredential` dan menyegarkan token secara otomatis.
Autentikasi kunci lokal dinonaktifkan pada akun.

Perintah: `stats`, `clear`, dan `quit`/`exit`. `clear` menghapus riwayat percakapan
tetapi mempertahankan total penggunaan sesi. Permintaan menetapkan `store=False`; aplikasi
menyimpan riwayatnya hanya di memori. Ini bukan jaminan bahwa tidak ada pencatatan di sisi layanan atau
retensi: tinjau kebijakan penanganan data layanan Anda.

## Konfigurasi dan biaya

| Variabel runtime | Makna |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Endpoint resource HTTPS wajib, tanpa jalur API |
| `AZURE_OPENAI_MODEL` | Nama deployment; bawaan `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Anggaran output termasuk penalaran; bawaan 4096, rentang 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Tarif opsional USD per 1.000 token input |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Tarif opsional USD per 1.000 token output |

Tetapkan **kedua** harga atau jangan tetapkan keduanya. Tanpa harga tersebut, CLI melaporkan `not configured`,
bukan perkiraan nol dolar yang menyesatkan. Tarif tidak pernah disimpulkan dari deployment
nama. Perkiraan yang dikonfigurasi tidak memperhitungkan diskon input yang di-cache, SKU/wilayah
yang berbeda, percobaan ulang, atau pajak; verifikasi [harga saat ini](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

Untuk memilih model lain yang tersedia saat ini, ubah `openAIModelName`, `openAIModelVersion`,
dan `openAICapacity` di `infra/main.bicep`periksa siklus hidup katalog/SKU/kuota, dan
lakukan penyediaan ulang. Variabel model saat runtime hanya memilih deployment yang sudah ada.
Contoh ini sengaja tidak menyertakan temperature, yang tidak didukung oleh setiap
model penalaran. Contoh ini menggunakan `max_output_tokens` alih-alih parameter lama `max_tokens`.

## Verifikasi dan atasi masalah

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Ini adalah pengujian regresi tiruan, bukan bukti inferensi cloud. Verifikasi inferensi langsung
dengan menjalankan CLI setelah penyediaan. Uji konteks dengan memintanya mengingat
`cedar`, lalu tanyakan kata apa yang Anda berikan. Redaksi model yang tepat bervariasi.

- **403:** periksa tenant yang sedang masuk dan `Cognitive Services OpenAI User` peran;
  penetapan peran baru dapat memerlukan beberapa menit untuk diterapkan.
- **404:** periksa endpoint, nama deployment, status model, dan lingkungan yang dipilih.
- **429:** tunggu dan verifikasi kuota regional. Giliran yang gagal tidak masuk ke riwayat lokal.
- **Respons tidak lengkap:** tingkatkan anggaran token keluaran atau periksa filter konten.
- **Percakapan panjang:** gunakan `clear`; sampel ini tidak memangkas konteks.

Endpoint publik diaktifkan untuk pembelajaran. Tambahkan autentikasi aplikasi, kontrol jaringan
evaluasi, pemantauan, dan persistensi sebelum membangun layanan yang dihosting.
Proyek ini tidak menerapkan agen, failover otomatis, atau penguatan untuk produksi.

## Pembersihan

Dari direktori sampel ini, tinjau sumber daya yang spesifik sebelum mengonfirmasi:

```bash
azd down
```

**Migrasi:** revisi sebelumnya membuat akun OpenAI berbasis kunci API dan Key
Vault. Revisi ini membuat akun berbeda tanpa kata sandi/topologi proyek.
Gunakan **lingkungan baru**, lalu tinjau dan hapus lingkungan lama secara terpisah;
penerapan ulang inkremental tidak otomatis menghapus/rahasia dari brankas lama.

[API v1 dan autentikasi](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Indeks contoh](../README.md) · [Beranda kursus](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->