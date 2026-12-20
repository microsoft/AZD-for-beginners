# Bab 7: Penyelesaian Masalah & Penyahpepijatan

**📚 Kursus**: [AZD For Beginners](../../README.md) | **⏱Tempoh**: 1–1.5 jam | **⭐ Tahap Kesukaran**: Pertengahan

---

## Gambaran Keseluruhan

Bab ini membantu anda mendiagnosis dan menyelesaikan isu lazim semasa menggunakan Azure Developer CLI. Isu ini merangkumi kegagalan pelaksanaan hinggalah masalah khusus AI.

> **Skop semakan:** Panduan arahan bab telah disemak berdasarkan `azd 1.37.2`
> pada bulan November. Pengesahan sampel berasingan pada [Disember](../../examples/VALIDATION.md)
> menggunakan `azd 1.40.2` dan merekodkan kegagalan serta batasan perkhidmatan yang sebenar.
> Gantikan nama dan ID sumber contoh; jangan sekali-kali menerbitkan diagnostik peribadi tanpa penapisan.

## Objektif Pembelajaran

Selepas melengkapkan bab ini, anda akan dapat:
- Mendiagnosis kegagalan pelaksanaan AZD yang lazim
- Menyahpepijat isu pengesahan dan kebenaran
- Menyelesaikan masalah sambungan perkhidmatan AI
- Menggunakan Portal Azure dan CLI untuk menyelesaikan masalah

---

## 📚 Pelajaran

| # | Pelajaran | Penerangan | Masa |
|---|--------|-------------|------|
| 1 | [Isu Lazim](common-issues.md) | Masalah yang kerap dihadapi | 30 minit |
| 2 | [Panduan Penyahpepijatan](debugging.md) | Strategi penyahpepijatan langkah demi langkah | 45 minit |
| 3 | [Penyelesaian Masalah AI](ai-troubleshooting.md) | Isu khusus AI | 30 minit |

---

## 🚨 Pembaikan Pantas

### Isu Pengesahan
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Kegagalan Peruntukan
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Konflik Sumber
Periksa sumber sedia ada dan ralat pelaksanaan terlebih dahulu. Jangan padam persekitaran kongsi atau produksi untuk menyelesaikan konflik penamaan. Bagi **persekitaran baharu yang boleh dilupuskan**, gunakan nama yang unik:

```bash
azd env new different-name
azd up
```

### Kuota Melebihi Had
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

Menukar `AZURE_LOCATION` tidak memindahkan sumber sedia ada dan boleh menyebabkan konflik lokasi semasa pelaksanaan semula.

---

## 📋 Rujukan Kod Ralat

| Ralat | Punca | Penyelesaian |
|-------|-------|----------|
| `AuthenticationError` | Belum log masuk | `azd auth login` |
| `ResourceNotFound` | Sumber tiada | Semak nama sumber |
| `QuotaExceeded` | Had langganan | Minta peningkatan kuota |
| `InvalidTemplate` | Ralat sintaks Bicep | `az bicep build` |
| `Conflict` | Sumber sudah wujud | Gunakan nama baharu atau padam sumber |
| `Forbidden` | Kebenaran tidak mencukupi | Semak peranan RBAC |

---

## 🔄 Tetapkan Semula dan Pulihkan

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

Tetapan semula penuh akan memadamkan data dan mungkin mengubah titik akhir. Buat sandaran terlebih dahulu dan semak gesaan pemadaman interaktif. `--force --purge` hanya sesuai untuk persekitaran yang boleh dilupuskan apabila pemadaman yang tidak boleh dibuat asal memang dikehendaki.

---

## 🔗 Navigasi

| Arah | Bab |
|-----------|---------|
| **Sebelumnya** | [Bab 6: Sebelum Pelaksanaan](../chapter-06-pre-deployment/README.md) |
| **Seterusnya** | [Bab 8: Produksi](../chapter-08-production/README.md) |

---

## 📖 Sumber Berkaitan

- [Semakan Sebelum Pelaksanaan](../chapter-06-pre-deployment/preflight-checks.md)
- [Panduan Konfigurasi](../chapter-03-configuration/configuration.md)
- [Isu GitHub AZD](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->