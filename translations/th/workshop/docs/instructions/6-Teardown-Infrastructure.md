# 6. รื้อถอนโครงสร้างพื้นฐาน

> [!TIP]
> **เมื่อจบบทนี้ คุณจะสามารถ:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## แบบฝึกหัดเพิ่มเติม

ก่อนที่เราจะรื้อถอนโปรเจกต์ ลองใช้เวลาสักครู่สำรวจและทดลองทำสิ่งต่าง ๆ ได้อย่างอิสระ

> [!NOTE]
> **ลองใช้โจทย์สำหรับการสำรวจเหล่านี้**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## ยกเลิกการจัดสรรโครงสร้างพื้นฐาน

> [!WARNING]
> **หากคุณทำแบบฝึกหัด GA hosted-agent เสร็จด้วย**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. การรื้อถอนโครงสร้างพื้นฐานทำได้ง่าย ๆ ดังนี้:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. ยืนยันสภาพแวดล้อมที่เลือกและตรวจสอบทรัพยากรที่จะถูกลบ การดำเนินการนี้จะลบทรัพยากร Azure และอาจทำให้ข้อมูลสูญหาย ให้คงข้อความแจ้งขอการยืนยันไว้สำหรับเวิร์กโฟลว์การเรียนรู้นี้ เมื่อดำเนินการเสร็จแล้ว คุณจะเห็นผลลัพธ์ที่คล้ายกับ:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. ตรวจสอบการลบในพอร์ทัลและตรวจดูว่ามีทรัพยากรใดอยู่นอกขอบเขตการปรับใช้หรือไม่ การรายงานค่าใช้จ่ายและการอัปเดตโควตาอาจล่าช้า การกำหนดค่า `.azure` ในเครื่องจะยังคงอยู่ เว้นแต่คุณจะลบออกโดยชัดเจน

1. `azd down --purge` ยังส่งคำขอให้ลบทรัพยากรที่รองรับซึ่งถูกลบแบบ soft-delete อย่างถาวรด้วย ใช้ตัวเลือกนี้เฉพาะเมื่อไม่จำเป็นต้องกู้คืน และคุณเข้าใจนโยบายการเก็บรักษา/การป้องกันการล้างข้อมูลแล้วเท่านั้น ทั้งนี้ไม่ได้รับประกันว่าจะคืนโควตาได้ทันที

1. อย่าปรับใช้ใหม่เพียงเพื่อยืนยันว่าล้างข้อมูลแล้ว การเรียกใช้ `azd up` ในภายหลังโดยตั้งใจอาจสร้างทรัพยากรขึ้นใหม่โดยใช้ข้อมูลนำเข้าที่เหลืออยู่ในเครื่อง และทำให้เกิดค่าใช้จ่ายอีกครั้ง โดยปกติการอัปเดตโมเดลจะใช้การเปลี่ยนแปลงการจัดเตรียมที่รองรับ ไม่ใช่การรื้อถอน

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->