# 6. Menghapus Infrastruktur

> [!TIP]
> **PADA AKHIR MODUL INI ANDA AKAN DAPAT:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## Latihan Bonus

Sebelum menghapus proyek, luangkan beberapa menit untuk melakukan eksplorasi terbuka.

> [!NOTE]
> **Coba Prompt Eksplorasi Ini**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## Deprovisi Infrastruktur

> [!WARNING]
> **Jika Anda juga menyelesaikan latihan agen yang di-host GA**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. Menghapus infrastruktur semudah:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. Konfirmasikan lingkungan yang dipilih dan tinjau sumber daya yang akan dihapus. Tindakan ini menghapus sumber daya Azure dan dapat memusnahkan data. Pertahankan prompt konfirmasi untuk alur kerja pembelajaran ini. Setelah selesai, Anda akan melihat output yang serupa dengan:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. Verifikasi penghapusan di portal dan periksa sumber daya di luar cakupan deployment. Pelaporan biaya dan pembaruan kuota dapat tertunda. Lokal `.azure` konfigurasi akan tetap ada kecuali Anda menghapusnya secara eksplisit.

1. `azd down --purge` juga meminta penghapusan permanen atas sumber daya yang didukung dan telah dihapus sementara. Gunakan hanya jika pemulihan tidak diperlukan dan Anda memahami retensi/kebijakan purge-protection. Tindakan ini tidak menjamin kuota segera tersedia kembali.

1. Jangan lakukan deployment ulang hanya untuk memverifikasi pembersihan. Deployment berikutnya yang disengaja `azd up` dapat membuat ulang sumber daya menggunakan input lokal yang tersisa, dan kembali menimbulkan biaya. Pembaruan model biasanya menggunakan perubahan provisioning yang didukung, bukan teardown.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->