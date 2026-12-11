# 6. Xóa hạ tầng

> [!TIP]
> **SAU KHI HOÀN THÀNH MÔ-ĐUN NÀY, BẠN SẼ CÓ THỂ:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## Bài tập bổ sung

Trước khi xóa dự án, hãy dành vài phút để tự do khám phá.

> [!NOTE]
> **Hãy thử các gợi ý khám phá sau**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## Thu hồi cấp phát hạ tầng

> [!WARNING]
> **Nếu bạn cũng đã hoàn thành bài tập về tác tử được GA lưu trữ**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. Xóa hạ tầng đơn giản như sau:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. Xác nhận môi trường đã chọn và xem lại các tài nguyên sẽ bị xóa. Thao tác này sẽ xóa tài nguyên Azure và có thể hủy dữ liệu. Hãy giữ lại lời nhắc xác nhận cho quy trình học tập này. Sau khi hoàn tất, bạn sẽ thấy kết quả tương tự như sau:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. Xác minh việc xóa trong cổng thông tin và kiểm tra các tài nguyên nằm ngoài phạm vi triển khai. Báo cáo chi phí và cập nhật hạn ngạch có thể bị trễ. Cục bộ `.azure` cấu hình vẫn còn trừ khi bạn chủ động xóa chúng.

1. `azd down --purge` cũng yêu cầu xóa vĩnh viễn các tài nguyên đã xóa mềm được hỗ trợ. Chỉ sử dụng tùy chọn này khi không cần khôi phục và bạn hiểu các chính sách lưu giữ/và bảo vệ khỏi xóa vĩnh viễn. Thao tác này không đảm bảo hạn ngạch được giải phóng ngay lập tức.

1. Đừng triển khai lại chỉ để xác minh việc dọn dẹp. Một lần triển khai có chủ đích sau này `azd up` có thể tạo lại tài nguyên bằng các đầu vào cục bộ còn lại và phát sinh chi phí lần nữa. Các bản cập nhật mô hình thường sử dụng những thay đổi cấp phát được hỗ trợ, chứ không phải thao tác xóa hạ tầng.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->