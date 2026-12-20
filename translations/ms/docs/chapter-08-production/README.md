# Bab 8: Corak Pengeluaran & Perusahaan

**📚 Kursus**: [AZD For Beginners](../../README.md) | **⏱️ Tempoh**: 2-3 jam | **⭐ Kerumitan**: Lanjutan

---

## Gambaran Keseluruhan

Bab ini merangkumi corak penggunaan sedia perusahaan, pengukuhan keselamatan, pemantauan dan pengoptimuman kos untuk beban kerja AI pengeluaran.

Ini ialah rujukan seni bina, bukannya templat pengeluaran lengkap yang boleh digunakan terus. Contoh tidak menyertakan butiran integrasi yang perlu disediakan dan diuji dalam aplikasi anda sendiri; membaca senarai semak ini tidak mengesahkan kesediaan untuk pengeluaran.

> **Kemas kini Foundry GA (2026-11-09):** Gunakan `azd >= 1.37.0` serta `microsoft.foundry` himpunan 1.0 yang tersedia secara umum untuk aliran kerja Foundry; penilaian dipasang secara berasingan. Lihat [skop keluaran dan penghijrahan](production-ai-practices.md#recent-release-changes-and-fixes) serta [contoh saluran paip yang disahkan](production-ai-practices.md#cicd-pipeline-configuration). Ini ialah semakan dokumentasi, bukannya pengesahan penggunaan langsung atau status GA menyeluruh bagi ciri pratonton pilihan.

> **Bukti sampel (2026-12-10):** Lihat [rekod pengesahan azd 1.40.2](../../examples/VALIDATION.md)
> untuk semakan aplikasi langsung yang khusus dan jurang yang masih ada. Semakan tersebut tidak
> membuktikan kesediaan untuk pengeluaran, daya tahan atau penggunaan corak yang dibincangkan di sini.

## Objektif Pembelajaran

Dengan melengkapkan bab ini, anda akan dapat:
- Menggunakan aplikasi tahan lasak berbilang rantau
- Melaksanakan corak keselamatan perusahaan
- Mengkonfigurasi pemantauan menyeluruh
- Mengoptimumkan kos pada skala besar
- Menyediakan saluran paip CI/CD dengan AZD

---

## 📚 Pelajaran

| # | Pelajaran | Penerangan | Masa |
|---|--------|-------------|------|
| 1 | [Amalan AI Pengeluaran](production-ai-practices.md) | Corak penggunaan perusahaan | 90 minit |

---

## 🚀 Senarai Semak Pengeluaran

- [ ] Penggunaan berbilang rantau untuk daya tahan
- [ ] Identiti terurus untuk pengesahan (tanpa kunci)
- [ ] Application Insights untuk pemantauan
- [ ] Belanjawan kos dan amaran dikonfigurasikan
- [ ] Pengimbasan keselamatan diaktifkan
- [ ] CI/Integrasi saluran paip CD
- [ ] Pelan pemulihan bencana

---

## 🏗️ Corak Seni Bina

### Corak 1: AI Perkhidmatan Mikro

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### Corak 2: AI Dipacu Peristiwa

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Amalan Terbaik Keselamatan

```bicep
// Illustrative properties from different resources, NOT a standalone Bicep file.
// Attach identity to the application host:
identity: {
  type: 'SystemAssigned'
}

// AI account properties (also require private endpoints, DNS and app connectivity):
properties: {
  publicNetworkAccess: 'Disabled'
  networkAcls: {
    defaultAction: 'Deny'
  }
}
```

---

## 💰 Pengoptimuman Kos

| Strategi | Kekangan Utama |
|----------|---------|
| Skala kepada sifar (Container Apps) | Memerlukan pencetus yang sesuai; perkhidmatan lain masih dikenakan kos |
| Gunakan peringkat penggunaan untuk pembangunan | Bandingkan harga perkhidmatan terpilih dan beban kerja |
| Penskalaan berjadual | Skala melalui infrastruktur yang disokong/automasi |
| Tempahan/kapasiti yang diperuntukkan | Hanya apabila disokong; komitmen boleh meningkatkan kos masa melahu |

Gunakan [corak sumber belanjawan lengkap](production-ai-practices.md#2-cost-monitoring-and-budgets) dengan tarikh mula, skop pengebilan, penerima dan kebenaran yang sah. Belanjawan menghantar amaran; ia tidak mengehadkan perbelanjaan. Penjimatan bergantung pada penggunaan yang diukur dan peratusan penjimatan tidak dijamin.

---

## 📊 Persediaan Pemantauan

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Navigasi

| Arah | Bab |
|-----------|---------|
| **Sebelumnya** | [Bab 7: Penyelesaian Masalah](../chapter-07-troubleshooting/README.md) |
| **Kursus Selesai** | [Laman Utama Kursus](../../README.md) |

---

## 📖 Sumber Berkaitan

- [Panduan Ejen AI](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Penyelesaian Berbilang Ejen](../chapter-05-multi-agent/README.md)
- [Contoh Perkhidmatan Mikro](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->