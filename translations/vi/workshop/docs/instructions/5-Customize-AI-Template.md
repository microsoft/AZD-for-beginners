# 5. Tùy chỉnh mẫu

[!TIP]
> **KẾT THÚC MÔ-ĐUN NÀY, BẠN SẼ CÓ THỂ:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Thiết lập đường cơ sở

Sử dụng [Bắt đầu với AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) kho lưu trữ đã được khởi tạo từ các mô-đun trước. Ghi lại phiên bản mẫu, phiên bản AZD, môi trường đã chọn, triển khai mô hình và các câu hỏi mẫu đang hoạt động trước khi thay đổi bất cứ điều gì.

Mẫu này triển khai một ứng dụng trò chuyện có tác tử hỗ trợ. Ứng dụng **không** tự biến thành hệ thống bán lẻ có hai tác tử chỉ bằng cách thiết lập biến môi trường hoặc lưu thêm tệp chỉ dẫn. Việc bổ sung tác tử, trình xử lý công cụ, định tuyến, ủy quyền và quyền truy cập dữ liệu đòi hỏi phải có mã ứng dụng.

Kiểm tra chỉ dẫn và công cụ của tác tử hiện được triển khai trong Foundry. Thử một câu hỏi về sự kiện, một câu hỏi truy xuất thông tin và một câu hỏi mà dữ liệu mẫu không thể trả lời. Đối chiếu trích dẫn với tài liệu nguồn thực tế thay vì cho rằng câu trả lời trôi chảy là chính xác.

## 5.2 Tùy chỉnh truy xuất kiến thức

Mẫu hỗ trợ truy xuất dựa trên tệp và tích hợp Azure AI Search tùy chọn. Hãy làm theo [hướng dẫn AI Search hiện tại](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) để lập chỉ mục và cấu hình công cụ.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

Bật dịch vụ chỉ là một phần của quy trình truy xuất. Trước khi tải dữ liệu của riêng bạn lên:

1. Xác nhận bạn có quyền sử dụng tài liệu và loại bỏ thông tin nhạy cảm.
2. Chọn một mô hình nhúng được hỗ trợ trong khu vực của bạn và đặt phiên bản tương thích, loại triển khai cùng số chiều vector.
3. Tạo/và điền dữ liệu vào chỉ mục theo quy trình được tài liệu mẫu hướng dẫn.
4. Cấu hình công cụ truy xuất của tác tử để sử dụng chỉ mục đó.
5. Kiểm thử khả năng truy xuất, trích dẫn, ủy quyền và cách xử lý khi không có tài liệu liên quan.

Đừng chuyển từ `text-embedding-3-small` sang một mô hình nhúng khác mà không kiểm tra số chiều và xây dựng lại/hoặc lập chỉ mục lại các vector khi cần. Một tên như `retail-products` không phải là danh mục đã được triển khai hay chính sách kiểm soát quyền truy cập.

## 5.3 Theo dõi và giám sát

Hãy làm theo [hướng dẫn về khả năng quan sát của mẫu](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Đảm bảo tài nguyên Application Insights và kết nối cần thiết đã tồn tại; nếu thay đổi cài đặt hạ tầng, hãy sử dụng `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Gửi một yêu cầu thử nghiệm, sau đó kiểm tra nhật ký ứng dụng của Container App và chế độ xem dấu vết của tác tử trong Foundry. Kiểm tra độ trễ, các lệnh gọi công cụ, lỗi và mối tương quan giữa yêu cầu với dấu vết. Đừng cho rằng dữ liệu đo từ xa đã được kết nối chỉ vì triển khai thành công.

Để `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` ở trạng thái tắt, trừ khi bạn đã xem xét rõ ràng sự đồng thuận, việc che thông tin, thời gian lưu giữ và các biện pháp kiểm soát quyền truy cập. Dấu vết có thể chứa đối số công cụ hoặc nội dung tài liệu nhạy cảm, ngay cả khi nhật ký ứng dụng thông thường trông vô hại.

## 5.4 Đánh giá tác tử

Điểm bắt đầu để đánh giá mẫu hiện là [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), chứ không phải một `evals/` thư mục. Từ thư mục gốc của mẫu, hãy dùng môi trường Python đáp ứng các yêu cầu được tài liệu hướng dẫn:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Trước khi chạy, hãy hoàn tất [các điều kiện tiên quyết để đánh giá](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). Các bài kiểm thử tải cấu hình từ `.azure/<environment>/.env`đã chọn; hãy xác nhận đúng môi trường đang được chọn. Các đầu vào quan trọng gồm:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, theo định dạng mà mẫu hiện tại yêu cầu (phiên bản đã được xem xét sử dụng `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, được dùng làm triển khai mô hình đánh giá

Kiểm tra các bài kiểm thử để hiểu lựa chọn bộ đánh giá, ngưỡng, vai trò bắt buộc và chi phí mô hình. Một lần chạy hoàn tất không đồng nghĩa với việc đã vượt qua cổng chất lượng; hãy xem xét điểm số, các trường hợp thất bại/các trường hợp lỗi và kết quả Foundry được liên kết.

### Phần mở rộng đánh giá AZD riêng biệt

Bài kiểm thử Python ở trên là một **quy trình dành riêng cho mẫu**. Phần mở rộng `azure.ai.evaluations` tùy chọn là một quy trình khác, với cấu hình riêng. Phần này được cài đặt riêng, không nằm trong gói `evals/azure.eval.yaml` 1.0 được phát hành rộng rãi: `microsoft.foundry` 1.0 được phát hành rộng rãi:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

Để thiết lập đầy đủ phần mở rộng, hãy xem [quy trình đánh giá và hướng dẫn di chuyển](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). Kể từ agents extension beta.22, đừng sử dụng các lệnh `azd ai agent eval` đã bị loại bỏ. Cài đặt phần mở rộng đánh giá không chuyển đổi các bài kiểm thử Python của mẫu và cũng không tự động tạo cấu hình đánh giá.

Đối với một bài thực hành **tác tử được lưu trữ, GA**, riêng biệt, hãy dùng một thư mục trống bên ngoài mẫu của hội thảo này và làm theo [hướng dẫn thực hiện quy trình từ Foundry cục bộ lên đám mây](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Quy trình này sử dụng AZD 1.37.0+, gói `microsoft.foundry` gói `azure.yaml`Python 3.13+ và uv hiện tại. Bạn sẽ kiểm tra/, kiểm thử cục bộ bằng Agent Inspector, triển khai mã nguồn để Foundry xây dựng từ xa, rồi tạo `azd ai eval init --name quality`và rà soát tập dữ liệu cùng rubric trước khi cấu hình. Đừng thay thế các bài kiểm thử của mẫu này hoặc cho rằng việc cài đặt gói sẽ thay đổi mô hình lưu trữ của mẫu.

## 5.5 Kiểm thử đối kháng AI và đánh giá liên tục

Mẫu hiện tại cung cấp [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Hãy hoàn tất các điều kiện tiên quyết và xem xét mục tiêu dự kiến cùng chi phí trước khi chạy:

```bash
pytest tests/test_red_teaming.py -s
```

Sử dụng bản triển khai thử nghiệm được cấp phép và dữ liệu tổng hợp. Xem xét các cuộc tấn công được tạo ra và kết quả; quá trình quét này không chứng minh ứng dụng an toàn hoặc tuân thủ quy định.

Hướng dẫn [về khả năng quan sát](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) cũng mô tả tính năng đánh giá liên tục được cấu hình khi container khởi động. Tính năng này đánh giá tương tác thực của người dùng, chứ không phải lưu lượng kiểm thử được tạo ra; hỗ trợ bộ đánh giá thay đổi tùy theo khu vực. Không có tương tác thì sẽ không có bản ghi đánh giá. Hãy xác minh phiên bản mẫu đã cài đặt và cấu hình bộ đánh giá thay vì cho rằng mọi bản triển khai đều có cùng giá trị mặc định.

Xác thực tách biệt với đánh giá. Hãy làm theo hướng dẫn của mẫu về danh tính/và thiết lập quyền truy cập. Không có phương án “dự phòng bằng xác thực cơ bản” nào được tài liệu hướng dẫn để dựa vào nhằm bảo vệ một điểm cuối công khai.

## 5.6 Bài tập thiết kế: tùy chỉnh cho bán lẻ

> [!WARNING]
> **Bài tập thiết kế, không phải bản triển khai hoàn chỉnh**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Viết một kế hoạch ngắn giải quyết các vấn đề sau:

| Hạng mục | Quyết định và bằng chứng cần thu thập |
|------|----------------------------------|
| Trách nhiệm của tác tử | Bắt đầu với một tác tử, hoặc giải thích lý do cần các tác tử Shopper và Loyalty riêng biệt cùng logic định tuyến |
| Dữ liệu | Xác định một danh mục tổng hợp/và bộ dữ liệu phần thưởng, cũng như trách nhiệm cập nhật chúng |
| Công cụ | Trước tiên triển khai các trình xử lý chỉ đọc; nêu rõ việc ủy quyền và xác thực cho mọi thao tác ghi |
| Mô hình | Chọn mô hình/và phiên bản hiện có/kết hợp SKU, đồng thời xác minh hạn mức; tránh cấp phát các mô hình không sử dụng |
| Truy xuất | Xác định việc lập chỉ mục, số chiều nhúng, trích dẫn và các biện pháp kiểm soát quyền truy cập ở cấp tài liệu |
| Đánh giá | Bổ sung các trường hợp về câu trả lời dự kiến, câu hỏi không được hỗ trợ, việc sử dụng công cụ và an toàn, kèm theo ngưỡng cụ thể |
| Vận hành | Xác định dữ liệu đo từ xa, độ trễ/ngân sách lỗi, giới hạn chi phí và trách nhiệm dọn dẹp |

Việc lưu `custom-agents/shopper-agent-instructions.md` không khiến mẫu tải nội dung đó. Hãy tìm mã ứng dụng tạo/và cập nhật tác tử, kết nối các chỉ dẫn đã được xem xét tại đó, rồi xác minh phiên bản tác tử được tạo ra trước khi kiểm thử. Chỉ dẫn không thể cấp quyền truy cập vào dữ liệu hoặc công cụ mà bạn chưa triển khai.

Mỗi lần chỉ áp dụng một thay đổi, triển khai lại các thành phần bị ảnh hưởng và chạy lại các câu hỏi đường cơ sở cùng các bài đánh giá. Giữ lại một phiên bản hoạt động để so sánh. Để tham khảo ý tưởng kiến trúc, hãy xem [bản thiết kế bán lẻ](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), đây cũng không phải là một ứng dụng bán lẻ hoàn chỉnh.

> [!NOTE]
> **KẾT THÚC BÀI THỰC HÀNH NÀY, BẠN NÊN CÓ**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Tiếp tục đến [Gỡ bỏ hạ tầng](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->