# Bab 4: Infrastruktur sebagai Kod & Penggunaan

**📚 Kursus**: [AZD Untuk Pemula](../../README.md) | **⏱Tempoh**: 2–3 jam membaca; peruntukkan masa tambahan untuk latihan penggunaan | **⭐ Kerumitan**: Pertengahan

---

## Gambaran Keseluruhan

Bab ini merangkumi corak Infrastruktur sebagai Kod (IaC) dengan templat Bicep, penyediaan sumber dan strategi penggunaan menggunakan Azure Developer CLI.

> **Skop semakan:** Perintah bab ini telah disemak berdasarkan `azd 1.37.2` pada bulan November.
> Pengesahan sampel [berasingan pada bulan Disember](../../examples/VALIDATION.md) menggunakan
> `azd 1.40.2` dan merangkumi semakan Azure langsung yang terpilih, bukan setiap fragmen pelajaran.

## Objektif Pembelajaran

Dengan melengkapkan bab ini, anda akan dapat:
- Memahami struktur dan sintaks templat Bicep
- Menyediakan sumber Azure dengan `azd provision`
- Menggunakan aplikasi dengan `azd deploy`
- Melaksanakan strategi penggunaan biru-hijau dan berperingkat

---

## 📚 Pelajaran

| # | Pelajaran | Perihalan | Masa |
|---|--------|-------------|------|
| 1 | [Menyediakan Sumber](provisioning.md) | Pengurusan sumber Azure dengan AZD | 45 minit |
| 2 | [Panduan Penggunaan](deployment-guide.md) | Strategi penggunaan aplikasi | 45 minit |
| 3 | [Mengarang Templat Anda Sendiri](custom-templates.md) | Membina dan menerbitkan templat azd yang boleh digunakan semula | 30 minit |

---

## 🚀 Mula Pantas

Dari akar repositori, gunakan sampel Flask yang diselenggarakan dengan Docker sedang berjalan.
Pratonton dahulu, kemudian sediakan dan gunakan hanya dalam persekitaran pembelajaran pilihan anda.

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new infrastructure-practice

# Preview what will be created
azd provision --preview

# Provision infrastructure only
azd provision

# Deploy code only
azd deploy

# Verify the application, not just provisioning
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Sebagai alternatif, `azd up` menggabungkan penyediaan dan penggunaan; jangan jalankannya sebagai
langkah tambahan yang diwajibkan. Selepas pengesahan, semak `azd down` dan sahkan
penghapusan sumber persekitaran yang dipilih.

---

## 📁 Struktur Projek AZD

```
my-project/
├── azure.yaml            # ← Project definition
├── infra/                # ← Infrastructure as Code
│   ├── main.bicep        # Entry point
│   ├── main.parameters.json
│   └── modules/          # Reusable components
│       ├── web.bicep
│       └── database.bicep
└── src/                  # Application code
    └── api/
```

---

## 🔧 Perintah Penting

| Perintah | Perihalan |
|---------|-------------|
| `azd init` | Memulakan projek |
| `azd provision` | Mencipta sumber Azure |
| `azd deploy` | Menggunakan kod aplikasi |
| `azd up` | sediakan + gunakan |
| `azd down` | Semak dan padam sumber terurus bagi persekitaran yang dipilih |

---

## 🔗 Navigasi

| Arah | Bab |
|-----------|---------|
| **Sebelumnya** | [Bab 3: Konfigurasi](../chapter-03-configuration/README.md) |
| **Seterusnya** | [Bab 5: Penyelesaian Berbilang Ejen](../chapter-05-multi-agent/README.md) |

---

## 📖 Sumber Berkaitan

- [Semakan Pra-Penggunaan](../chapter-06-pre-deployment/README.md)
- [Contoh Container App](../../examples/container-app/README.md)
- [Contoh Aplikasi Pangkalan Data](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->