# 1. Chọn một mẫu

> [!TIP]
> **Kết thúc mô-đun này, bạn sẽ có thể:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. Phép so sánh với việc xây dựng

Việc xây dựng một ứng dụng AI hiện đại, sẵn sàng cho doanh nghiệp _từ đầu_ có thể khiến bạn nản lòng. Việc này hơi giống như tự xây ngôi nhà mới của mình, từng viên gạch một. Đúng là có thể làm được! Nhưng đây không phải là cách hiệu quả nhất để đạt được kết quả mong muốn! 

Thay vào đó, chúng ta thường bắt đầu với một _bản thiết kế_, và làm việc với kiến trúc sư để tùy chỉnh theo yêu cầu cá nhân. Đó chính xác là cách tiếp cận cần áp dụng khi xây dựng các ứng dụng thông minh. Trước tiên, hãy tìm một kiến trúc thiết kế phù hợp với phạm vi vấn đề của bạn. Sau đó, làm việc với kiến trúc sư giải pháp để tùy chỉnh và phát triển giải pháp cho tình huống cụ thể của bạn.

Nhưng chúng ta có thể tìm những bản thiết kế này ở đâu? Và làm thế nào để tìm được một kiến trúc sư sẵn lòng hướng dẫn chúng ta cách tự tùy chỉnh và triển khai các bản thiết kế này? Trong hội thảo này, chúng tôi trả lời những câu hỏi đó bằng cách giới thiệu cho bạn ba công nghệ:

1. [Azure Developer CLI](https://aka.ms/azd) - một công cụ mã nguồn mở giúp đẩy nhanh lộ trình phát triển của nhà phát triển, từ khâu phát triển cục bộ (xây dựng) đến triển khai trên đám mây (phát hành).
1. [Microsoft Foundry Templates](https://ai.azure.com/templates) - các kho lưu trữ mã nguồn mở được chuẩn hóa, chứa mã mẫu, cơ sở hạ tầng và các tệp cấu hình để triển khai kiến trúc giải pháp AI.
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) - một tác nhân lập trình được trang bị kiến thức về Azure, có thể hướng dẫn chúng ta điều hướng cơ sở mã và thực hiện thay đổi bằng ngôn ngữ tự nhiên.

Với những công cụ này, giờ đây chúng ta có thể _khám phá_ mẫu phù hợp, _triển khai_ mẫu đó để xác thực rằng mẫu hoạt động, rồi _tùy chỉnh_ mẫu đó cho phù hợp với các tình huống cụ thể của chúng ta. Hãy bắt đầu tìm hiểu cách các công cụ này hoạt động.


---

## 2. Azure Developer CLI

Azure Developer CLI [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (hay `azd`) là một công cụ dòng lệnh mã nguồn mở có thể đẩy nhanh hành trình từ mã nguồn lên đám mây của bạn bằng một bộ lệnh thân thiện với nhà phát triển, hoạt động nhất quán trên các môi trường IDE (phát triển) và CI/CD (DevOps) của bạn.

Với `azd`, hành trình triển khai của bạn có thể đơn giản như sau:

- `azd init` - Khởi tạo dự án AI mới từ một mẫu AZD hiện có.
- `azd up` - Cấp phát cơ sở hạ tầng và triển khai ứng dụng của bạn chỉ trong một bước.
- `azd monitor` - Nhận thông tin giám sát và chẩn đoán theo thời gian thực cho ứng dụng đã triển khai.
- `azd pipeline config` - Thiết lập quy trình CI/CD để tự động hóa việc triển khai lên Azure.

**🎯 | BÀI TẬP**: <br/> Khám phá `azd` công cụ dòng lệnh trong môi trường hội thảo hiện tại của bạn ngay bây giờ. Đây có thể là GitHub Codespaces, dev container hoặc bản sao cục bộ đã cài đặt các điều kiện tiên quyết. Bắt đầu bằng cách nhập lệnh này để xem công cụ có thể làm gì:

```bash title="" linenums="0"
azd help
```

![Flow](../../../../../translated_images/vi/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. Mẫu AZD

Để `azd` thực hiện điều này, công cụ cần biết cơ sở hạ tầng cần cấp phát, các thiết đặt cấu hình cần áp dụng và ứng dụng cần triển khai. Đây là lúc [các mẫu AZD](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) phát huy tác dụng. 

Mẫu AZD là các kho lưu trữ mã nguồn mở kết hợp mã mẫu với các tệp cơ sở hạ tầng và cấu hình cần thiết để triển khai kiến trúc giải pháp.
Bằng cách sử dụng phương pháp _Cơ sở hạ tầng dưới dạng mã_ (IaC) các mẫu này cho phép quản lý phiên bản định nghĩa tài nguyên và thiết đặt cấu hình của mẫu (giống như mã nguồn ứng dụng) — tạo ra quy trình làm việc có thể tái sử dụng và nhất quán cho những người dùng dự án đó.

Khi tạo hoặc tái sử dụng một mẫu AZD cho _tình huống_ của bạn, hãy cân nhắc những câu hỏi sau:

1. Bạn đang xây dựng gì? → Có mẫu nào có mã khởi đầu cho tình huống đó không?
1. Giải pháp của bạn được thiết kế theo kiến trúc nào? → Có mẫu nào chứa các tài nguyên cần thiết không?
1. Giải pháp của bạn được triển khai như thế nào? → Hãy nghĩ đến `azd deploy` các hook tiền xử lý/và hậu xử lý!
1. Làm thế nào để tối ưu hóa hơn nữa? → Hãy nghĩ đến tính năng giám sát tích hợp và quy trình tự động hóa!

**🎯 | BÀI TẬP**: <br/> 
Truy cập [Awesome AZD](https://azure.github.io/awesome-azd/) Gallery và dùng các bộ lọc để khám phá hơn 250 mẫu hiện có. Hãy thử tìm một mẫu phù hợp với _các_ yêu cầu cho tình huống của bạn.

![Code](../../../../../translated_images/vi/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. Mẫu ứng dụng AI

Đối với các ứng dụng ứng dụng AI, Microsoft cung cấp những mẫu chuyên biệt có tích hợp **Microsoft Foundry** và **Foundry Agents**. Các mẫu này giúp đẩy nhanh quá trình xây dựng các ứng dụng thông minh, sẵn sàng đưa vào môi trường sản xuất.

### Mẫu Microsoft Foundry và Foundry Agents

Chọn một mẫu bên dưới để triển khai. Mỗi mẫu đều có trên [Awesome AZD](https://azure.github.io/awesome-azd/) và có thể được khởi tạo bằng một lệnh duy nhất.

| Mẫu | Mô tả | Lệnh triển khai |
|----------|-------------|----------------|
| **[Trò chuyện AI với RAG](https://github.com/Azure-Samples/azure-search-openai-demo)** | Ứng dụng trò chuyện dựa trên kết quả tìm kiếm | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Bắt đầu với tác nhân AI](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Ứng dụng trò chuyện sử dụng tác nhân; được dùng xuyên suốt hội thảo này | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Bắt đầu với trò chuyện AI](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Ứng dụng trò chuyện AI khởi đầu | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

Đây là các lựa chọn thay thế: khởi tạo **một** mẫu trong thư mục trống riêng. Phần cuối `.` chỉ định thư mục đó; nếu bỏ qua phần này trong các phiên bản AZD hiện tại, một thư mục con mang tên mẫu sẽ được tạo. Việc khởi tạo sẽ tải dự án xuống; `azd up` thực hiện quá trình triển khai tính phí sau khi bạn xem xét các điều kiện tiên quyết, tài nguyên, hỗ trợ khu vực và hạn mức.

### Bắt đầu nhanh

1. **Duyệt xem các mẫu**: Truy cập [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) và lọc theo `AI`, `Agents`, hoặc `Microsoft Foundry`
2. **Chọn mẫu**: Chọn một mẫu phù hợp với trường hợp sử dụng của bạn
3. **Khởi tạo**: Chạy lệnh `azd init` cho mẫu bạn đã chọn
4. **Triển khai**: Chạy `azd up` để cấp phát và triển khai

**🎯 | BÀI TẬP**: <br/>
Chọn một trong các mẫu ở trên dựa trên tình huống của bạn:

- **Tiếp tục hội thảo này?** → Chọn **Bắt đầu với tác nhân AI**
- **Xây dựng ứng dụng trò chuyện dựa trên kết quả tìm kiếm?** → Khám phá **Trò chuyện AI với RAG** riêng
- **Cần một kiến trúc khác?** → Tìm kiếm trong thư viện và xác minh kho lưu trữ thực tế, trạng thái triển khai và các điều kiện tiên quyết

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Khám phá thêm mẫu**
> Thư viện [Awesome AZD](https://azure.github.io/awesome-azd/) có hơn 250 mẫu. Hãy dùng các bộ lọc để tìm những mẫu phù hợp với yêu cầu cụ thể của bạn về ngôn ngữ, khung công tác và dịch vụ Azure.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->