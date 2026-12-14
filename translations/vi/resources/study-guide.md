# Hướng dẫn học tập - Mục tiêu học tập toàn diện

**Điều hướng lộ trình học tập**
- **📚 Trang chủ khóa học**: [AZD dành cho người mới bắt đầu](../README.md)
- **📖 Bắt đầu học**: [Chương 1: Nền tảng & Khởi động nhanh](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Theo dõi tiến độ**: [Hoàn thành khóa học](../README.md#-course-completion--certification)

## Giới thiệu

Hướng dẫn học tập toàn diện này cung cấp mục tiêu học tập có cấu trúc, các khái niệm chính, bài tập thực hành và tài liệu đánh giá để giúp bạn thành thạo Azure Developer CLI (azd). Hãy dùng hướng dẫn này để theo dõi tiến độ và đảm bảo bạn đã học hết các chủ đề thiết yếu.

## Mục tiêu học tập

Sau khi hoàn thành hướng dẫn học tập này, bạn sẽ có thể:
- Nắm vững mọi khái niệm cơ bản và nâng cao của Azure Developer CLI
- Phát triển kỹ năng thực hành triển khai và quản lý ứng dụng Azure
- Tự tin khắc phục sự cố và tối ưu hóa quá trình triển khai
- Hiểu các phương pháp triển khai sẵn sàng cho môi trường sản xuất và những cân nhắc về bảo mật

## Kết quả học tập

Sau khi hoàn thành tất cả các phần của hướng dẫn học tập này, bạn sẽ có thể:
- Thiết kế, triển khai và quản lý kiến trúc ứng dụng hoàn chỉnh bằng azd
- Triển khai các chiến lược toàn diện về giám sát, bảo mật và tối ưu chi phí
- Tự xử lý sự cố triển khai phức tạp
- Tạo mẫu tùy chỉnh và đóng góp cho cộng đồng azd

## Cấu trúc học tập gồm 8 chương

Hãy dùng [bản ghi xác thực mẫu có ngày tháng](../examples/VALIDATION.md) cùng với
hướng dẫn này. Mốc cơ sở tháng 12 của tài liệu là **azd 1.40.2**; trong khi
**phiên bản tối thiểu 1.37.0** của gói Foundry không phải là tuyên bố về phiên bản mới nhất. Kiểm thử smoke là một kiểm tra nhỏ
đối với một dịch vụ đang chạy thực tế, chẳng hạn như phản hồi tình trạng hoạt động. Bản dựng thành công
không đủ để chứng minh dịch vụ đã được triển khai hoặc hoạt động.

Bắt đầu với [lộ trình học ứng dụng cục bộ](../examples/README.md#recommended-learning-path).
Dùng dữ liệu đầu vào được tạo và xác thực danh tính Microsoft Entra, không dùng API
key đã lưu hoặc dữ liệu khách hàng thực. Bản khung retail và các dự án bên ngoài có
những giới hạn riêng về triển khai, mạng gói và triển khai ứng dụng; hãy dùng
bằng chứng đã ghi nhận để chọn bài tập, thay vì cho rằng mọi ví dụ đều
có thể chạy nguyên trạng.

### Chương 1: Nền tảng & Khởi động nhanh (Tuần 1)
**Thời lượng**: 75-120 phút, bao gồm lần triển khai đầu tiên | **Độ phức tạp**: ⭐

#### Mục tiêu học tập
- Hiểu các khái niệm cốt lõi và thuật ngữ của Azure Developer CLI
- Cài đặt và cấu hình AZD thành công trên nền tảng phát triển của bạn
- Triển khai ứng dụng đầu tiên bằng mẫu có sẵn
- Sử dụng giao diện dòng lệnh AZD thành thạo

#### Các khái niệm chính cần nắm vững
- Cấu trúc và thành phần dự án AZD (azure.yaml, infra/, src/)
- Quy trình triển khai dựa trên mẫu
- Kiến thức cơ bản về cấu hình môi trường
- Quản lý nhóm tài nguyên và đăng ký

#### Bài tập thực hành
1. **Xác minh cài đặt**: Cài đặt AZD và xác minh bằng lệnh `azd version`
2. **Triển khai đầu tiên**: Triển khai [API Flask cục bộ](../../../examples/container-app/simple-flask-api) và xác minh tình trạng hoạt động cùng các phản hồi CRUD; không bắt đầu từ những mẫu todo đã lưu trữ
3. **Thiết lập môi trường**: Cấu hình các biến môi trường đầu tiên
4. **Khám phá tài nguyên**: Điều hướng các tài nguyên đã triển khai trong Azure Portal
5. **Môi trường phát triển**: Kiểm tra `azd version` trong [dev container](../docs/chapter-01-foundation/dev-containers.md); phân biệt thành công khi dựng image với việc thiết lập sau khi tạo và khởi động tương tác
6. **Xác minh dọn dẹp**: Xem lại `azd down` cho môi trường bạn đã chọn và xác nhận các tài nguyên của môi trường đó đã biến mất; không tự động purge hoặc xóa các dự án được dùng lại

#### Câu hỏi đánh giá
- Các thành phần cốt lõi của dự án AZD là gì?
- Làm cách nào để khởi tạo dự án mới từ một mẫu?
- Sự khác nhau giữa `azd up` và `azd deploy`?
- Làm cách nào để quản lý nhiều môi trường bằng AZD?

---

### Chương 2: Phát triển ưu tiên AI (Tuần 2)
**Thời lượng**: 4-5 giờ, bao gồm hội thảo thực hành | **Độ phức tạp**: ⭐⭐

#### Mục tiêu học tập
- Tích hợp các dịch vụ Microsoft Foundry vào quy trình AZD
- Dùng gói GA `microsoft.foundry` với AZD 1.37.0+ để phát triển tác tử được lưu trữ
- Triển khai và cấu hình ứng dụng hỗ trợ AI
- Hiểu RAG (Tạo sinh tăng cường truy xuất) cùng các mẫu triển khai
- Quản lý việc triển khai và mở rộng quy mô mô hình AI

#### Các khái niệm chính cần nắm vững
- Tích hợp dịch vụ Microsoft Foundry Models và quản lý API
- Cấu hình AI Search và lập chỉ mục vector
- Chiến lược triển khai mô hình và hoạch định dung lượng
- Giám sát ứng dụng AI và tối ưu hiệu suất
- Agent Inspector cục bộ so với trace trên đám mây, triển khai mã nguồn và tài sản đánh giá được quản lý phiên bản

#### Bài tập thực hành
1. **Trò chuyện không mật khẩu**: Làm theo [CLI trò chuyện cục bộ](../../../examples/azure-openai-chat) để cấp phát các tài nguyên dành riêng và xác minh phản hồi tổng hợp cùng lịch sử hội thoại
2. **Dự án RAG tùy chọn**: Xem lại [kế hoạch triển khai Search + OpenAI](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) trước khi lập chỉ mục tài liệu được tạo; việc dựng image backend không xác nhận toàn bộ ứng dụng
3. **Cấu hình mô hình**: Thiết lập nhiều mô hình AI cho các mục đích khác nhau
4. **Giám sát AI**: Triển khai Application Insights cho khối lượng công việc AI
5. **Tác tử GA được lưu trữ**: Làm theo [hướng dẫn từng bước về tác tử được lưu trữ](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); so sánh phản hồi cục bộ và trên đám mây, xem lại kết quả đánh giá và xác minh quyền sở hữu việc dọn dẹp

#### Câu hỏi đánh giá
- Làm cách nào để cấu hình dịch vụ Microsoft Foundry Models trong mẫu AZD?
- Các thành phần chính của kiến trúc RAG là gì?
- Làm cách nào để quản lý dung lượng và khả năng mở rộng của mô hình AI?
- Những chỉ số giám sát nào quan trọng đối với ứng dụng AI?
- Những phần mở rộng nào được bao gồm trong `microsoft.foundry`, và tại sao các công cụ đánh giá được cài đặt riêng?
- Tại sao kiểm thử tác tử cục bộ vẫn phát sinh phí sử dụng mô hình Azure?
- Lệnh `azd down` để lại những gì khi bạn dùng lại một dự án Foundry hiện có?
- Tại sao CLI trò chuyện cục bộ hoạt động tốt không chứng minh rằng ứng dụng tác tử được lưu trữ hoặc RAG đã được triển khai?

---

### Chương 3: Cấu hình & Xác thực (Tuần 3)
**Thời lượng**: 90-150 phút, bao gồm thực hành tích hợp | **Độ phức tạp**: ⭐⭐

#### Mục tiêu học tập
- Nắm vững các chiến lược cấu hình và quản lý môi trường
- Triển khai các mô hình xác thực an toàn và danh tính được quản lý
- Sắp xếp tài nguyên theo quy ước đặt tên phù hợp
- Cấu hình triển khai nhiều môi trường (dev, staging, prod)

#### Các khái niệm chính cần nắm vững
- Phân cấp môi trường và thứ tự ưu tiên cấu hình
- Xác thực bằng danh tính được quản lý và service principal
- Tích hợp Key Vault để quản lý bí mật
- Quản lý tham số theo từng môi trường

#### Bài tập thực hành
1. **Thiết lập nhiều môi trường**: Cấu hình môi trường dev, staging và prod
2. **Cấu hình bảo mật**: Triển khai xác thực bằng danh tính được quản lý
3. **Quản lý bí mật**: Tích hợp Azure Key Vault để xử lý dữ liệu nhạy cảm
4. **Quản lý tham số**: Tạo cấu hình riêng cho từng môi trường

#### Câu hỏi đánh giá
- Làm cách nào để cấu hình các môi trường khác nhau bằng AZD?
- Dùng danh tính được quản lý có những lợi ích gì so với service principal?
- Làm cách nào để quản lý bí mật của ứng dụng một cách an toàn?
- Thứ bậc cấu hình trong AZD là gì?

---

### Chương 4: Cơ sở hạ tầng dưới dạng mã & Triển khai (Tuần 4-5)
**Thời lượng**: 2-3 giờ đọc; dành thêm thời gian cho việc triển khai | **Độ phức tạp**: ⭐⭐⭐

#### Mục tiêu học tập
- Tạo và tùy chỉnh mẫu cơ sở hạ tầng Bicep
- Triển khai các mẫu và quy trình triển khai nâng cao
- Hiểu các chiến lược cấp phát tài nguyên
- Thiết kế kiến trúc đa dịch vụ có khả năng mở rộng

- Triển khai ứng dụng dạng container bằng Azure Container Apps và AZD


#### Các khái niệm chính cần nắm vững
- Cấu trúc mẫu Bicep và các phương pháp tốt nhất
- Phụ thuộc giữa các tài nguyên và thứ tự triển khai
- Tệp tham số và tính mô-đun của mẫu
- Hook tùy chỉnh và tự động hóa triển khai
- Các mẫu triển khai ứng dụng container (khởi động nhanh, môi trường sản xuất, microservices)

#### Bài tập thực hành
1. **Tạo mẫu tùy chỉnh**: Xây dựng mẫu ứng dụng đa dịch vụ
2. **Thành thạo Bicep**: Tạo các thành phần cơ sở hạ tầng dạng mô-đun, có thể tái sử dụng
3. **Tự động hóa triển khai**: Triển khai hook trước/và sau khi triển khai
4. **Thiết kế kiến trúc**: Triển khai kiến trúc microservices phức tạp
5. **Triển khai ứng dụng container**: Triển khai [API Flask đơn giản](../../../examples/container-app/simple-flask-api) và [các ví dụ về kiến trúc microservices](../../../examples/container-app/microservices) bằng AZD

#### Câu hỏi đánh giá
- Làm cách nào để tạo mẫu Bicep tùy chỉnh cho AZD?
- Các phương pháp tốt nhất để tổ chức mã cơ sở hạ tầng là gì?
- Làm cách nào để xử lý sự phụ thuộc giữa các tài nguyên trong mẫu?
- Những mẫu triển khai nào hỗ trợ cập nhật không gián đoạn?

---

### Chương 5: Giải pháp AI đa tác tử (Tuần 6-7)
**Thời lượng**: 2-3 giờ | **Độ phức tạp**: ⭐⭐⭐⭐

#### Mục tiêu học tập
- Thiết kế và triển khai kiến trúc AI đa tác tử
- Điều phối hoạt động phối hợp và giao tiếp giữa các tác tử
- Xác định công việc triển khai và giám sát cần thực hiện trước khi đưa vào môi trường sản xuất
- Hiểu các mẫu chuyên biệt hóa tác tử và quy trình làm việc
- Tích hợp microservices dạng container trong các giải pháp đa tác tử

#### Các khái niệm chính cần nắm vững
- Các mẫu kiến trúc đa tác tử và nguyên tắc thiết kế
- Giao thức giao tiếp và luồng dữ liệu giữa các tác tử
- Chiến lược cân bằng tải và mở rộng quy mô cho tác tử AI
- Giám sát hệ thống đa tác tử trong môi trường sản xuất
- Giao tiếp giữa các dịch vụ trong môi trường container

#### Bài tập thực hành
1. **Đánh giá kiến trúc retail**: Phân tích bản thiết kế retail và xác định những thành phần ứng dụng cần được triển khai trước khi triển khai ứng dụng
2. **Thiết kế tác tử**: Xác định hành vi của tác tử Customer và Inventory như công việc cần triển khai; các container retail không chứa mã tác tử
3. **Mở rộng quy mô kiến trúc**: Soạn thảo các bài kiểm thử cân bằng tải và chuyển đổi dự phòng thay vì cho rằng chúng đã được cung cấp
4. **Giám sát môi trường sản xuất**: Xác định yêu cầu giám sát và cảnh báo; việc cấp phát Application Insights không tự động tích hợp công cụ đo đạc vào ứng dụng
5. **Tích hợp microservices**: Mở rộng ví dụ [Kiến trúc microservices](../../../examples/container-app/microservices) để hỗ trợ quy trình làm việc dựa trên tác tử
6. **Kiểm tra smoke mô hình tùy chọn**: Xem lại bộ kiểm tra suy luận [tổng hợp của retail](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) sau khi đã được phê duyệt cấp phát riêng; cần cả bốn lần triển khai và suy luận mô hình không phải là kiểm thử đầu-cuối của tác tử

#### Câu hỏi đánh giá
- Làm cách nào để thiết kế các mẫu giao tiếp hiệu quả giữa nhiều tác tử?
- Những cân nhắc chính khi mở rộng khối lượng công việc của tác tử AI là gì?
- Làm cách nào để giám sát và gỡ lỗi hệ thống AI đa tác tử?
- Những mẫu triển khai nào trong môi trường sản xuất đảm bảo độ tin cậy cho tác tử AI?

---

### Chương 6: Xác thực & Lập kế hoạch trước khi triển khai (Tuần 8)
**Thời lượng**: 2-4 giờ đọc; dành thêm thời gian cho bài thực hành đã điều chỉnh | **Độ phức tạp**: ⭐⭐

#### Mục tiêu học tập
- Thực hiện hoạch định dung lượng toàn diện và xác thực tài nguyên
- Chọn SKU Azure tối ưu để tiết kiệm chi phí
- Triển khai các bước kiểm tra và xác thực tự động trước khi triển khai
- Lập kế hoạch triển khai với các chiến lược tối ưu chi phí

#### Các khái niệm chính cần nắm vững
- Hạn mức tài nguyên Azure và giới hạn dung lượng
- Tiêu chí chọn SKU và tối ưu chi phí
- Tập lệnh xác thực và kiểm thử tự động
- Lập kế hoạch triển khai và đánh giá rủi ro

#### Bài tập thực hành
1. **Phân tích dung lượng**: Phân tích yêu cầu tài nguyên cho ứng dụng của bạn
2. **Tối ưu SKU**: So sánh và chọn các gói dịch vụ tiết kiệm chi phí
3. **Tự động hóa xác thực**: Triển khai các tập lệnh kiểm tra trước khi triển khai
4. **Lập kế hoạch chi phí**: Lập dự toán chi phí và ngân sách triển khai

#### Câu hỏi đánh giá
- Làm cách nào để xác thực dung lượng Azure trước khi triển khai?
- Những yếu tố nào ảnh hưởng đến quyết định chọn SKU?
- Làm cách nào để tự động hóa việc xác thực trước khi triển khai?
- Những chiến lược nào giúp tối ưu chi phí triển khai?
- Tại sao xác thực ARM và hạn mức mô hình khả dụng có thể thành công dù dịch vụ vẫn từ chối cấp phát?
- Bạn nên làm gì khi Azure báo hạn chế cấp phát ở cấp tài khoản thay vì thiếu dung lượng?

---

### Chương 7: Khắc phục sự cố & Gỡ lỗi (Tuần 9)
**Thời lượng**: 1-1,5 giờ | **Độ phức tạp**: ⭐⭐

#### Mục tiêu học tập
- Phát triển phương pháp gỡ lỗi có hệ thống cho các bản triển khai AZD
- Khắc phục các sự cố triển khai và cấu hình thường gặp
- Gỡ lỗi các vấn đề đặc thù của AI và sự cố hiệu suất
- Triển khai giám sát và cảnh báo để chủ động phát hiện sự cố

#### Các khái niệm chính cần nắm vững
- Kỹ thuật chẩn đoán và chiến lược ghi nhật ký
- Các kiểu lỗi thường gặp và cách khắc phục
- Giám sát và tối ưu hiệu suất
- Quy trình ứng phó sự cố và khôi phục

#### Bài tập thực hành
1. **Kỹ năng chẩn đoán**: Thực hành với các bản triển khai cố ý bị lỗi
2. **Phân tích nhật ký**: Sử dụng Azure Monitor và Application Insights hiệu quả
3. **Điều chỉnh hiệu suất**: Tối ưu các ứng dụng hoạt động chậm
4. **Quy trình khôi phục**: Triển khai sao lưu và khôi phục sau thảm họa
5. **Xử lý lỗi an toàn**: Lược bỏ thông tin chẩn đoán riêng tư; dừng lại và liên hệ bộ phận hỗ trợ Azure nếu có hạn chế cấp phát từ phía dịch vụ, thay vì thay đổi danh tính, khu vực hoặc API để né tránh

#### Câu hỏi đánh giá
- Những lỗi triển khai AZD nào thường gặp nhất?
- Làm cách nào để gỡ lỗi các vấn đề xác thực và quyền?
- Những chiến lược giám sát nào giúp ngăn ngừa sự cố trong môi trường sản xuất?
- Làm cách nào để tối ưu hiệu suất ứng dụng trên Azure?

---

### Chương 8: Mẫu triển khai cho môi trường sản xuất & doanh nghiệp (Tuần 10-11)
**Thời lượng**: 2-3 giờ | **Độ phức tạp**: ⭐⭐⭐⭐

#### Mục tiêu học tập
- Triển khai các chiến lược triển khai cấp doanh nghiệp
- Thiết kế các mẫu bảo mật và khuôn khổ tuân thủ
- Thiết lập hoạt động giám sát, quản trị và quản lý chi phí
- Tạo quy trình CI/CD tích hợp AZD
- Áp dụng các phương pháp tốt nhất cho việc triển khai ứng dụng container trong môi trường sản xuất (bảo mật, giám sát, chi phí, CI/CD)

#### Các khái niệm chính cần nắm vững
- Yêu cầu về bảo mật và tuân thủ doanh nghiệp
- Khuôn khổ quản trị và triển khai chính sách
- Giám sát nâng cao và quản lý chi phí
- CI/Tích hợp CD và quy trình triển khai tự động
- Chiến lược triển khai xanh-lam và canary cho khối lượng công việc dạng container

#### Bài tập thực hành
1. **Bảo mật doanh nghiệp**: Triển khai các mẫu bảo mật toàn diện
2. **Khuôn khổ quản trị**: Thiết lập Azure Policy và quản lý tài nguyên
3. **Giám sát nâng cao**: Tạo bảng điều khiển và cảnh báo tự động
4. **CI/Tích hợp CD**: Xây dựng quy trình triển khai tự động
5. **Ứng dụng Container Apps trong môi trường production**: Áp dụng bảo mật, giám sát và tối ưu hóa chi phí cho [Kiến trúc Microservices](../../../examples/container-app/microservices) ví dụ

#### Câu hỏi đánh giá
- Làm thế nào để triển khai bảo mật doanh nghiệp trong các lượt triển khai AZD?
- Những mô hình quản trị nào đảm bảo tuân thủ và kiểm soát chi phí?
- Làm thế nào để thiết kế khả năng giám sát có thể mở rộng cho các hệ thống production?
- Những mô hình CI/CD nào phù hợp nhất với quy trình AZD?

#### Mục tiêu học tập
- Hiểu các nguyên tắc cơ bản và khái niệm cốt lõi của Azure Developer CLI
- Cài đặt và cấu hình thành công azd trong môi trường phát triển của bạn
- Hoàn tất lượt triển khai đầu tiên bằng một mẫu hiện có
- Điều hướng cấu trúc dự án azd và hiểu các thành phần chính

#### Các khái niệm chính cần nắm vững
- Mẫu, môi trường và dịch vụ
- Cấu trúc cấu hình azure.yaml
- Các lệnh azd cơ bản (init, up, down, deploy)
- Các nguyên tắc Cơ sở hạ tầng dưới dạng mã
- Xác thực và ủy quyền Azure

#### Bài tập thực hành

**Bài tập 1.1: Cài đặt và thiết lập**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**Bài tập 1.2: Lượt triển khai đầu tiên**
```text
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
```

**Bài tập 1.3: Phân tích cấu trúc dự án**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Câu hỏi tự đánh giá
1. Ba khái niệm cốt lõi trong kiến trúc azd là gì?
2. Mục đích của tệp azure.yaml là gì?
3. Môi trường giúp quản lý các đích triển khai khác nhau như thế nào?
4. Có thể sử dụng những phương thức xác thực nào với azd?
5. Điều gì xảy ra khi bạn chạy `azd up` lần đầu tiên?

---

## Theo dõi tiến độ và khung đánh giá
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**Bài tập 2.2: Cấu hình nâng cao**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**Bài tập 2.3: Cấu hình bảo mật**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Câu hỏi tự đánh giá
1. azd xử lý mức độ ưu tiên của biến môi trường như thế nào?
2. Hook triển khai là gì và khi nào nên sử dụng chúng?
3. Làm thế nào để cấu hình các SKU khác nhau cho các môi trường khác nhau?
4. Các phương thức xác thực khác nhau có tác động gì đến bảo mật?
5. Làm thế nào để quản lý bí mật và dữ liệu cấu hình nhạy cảm?

### Mô-đun 3: Triển khai và cung cấp tài nguyên (Tuần 4)

#### Mục tiêu học tập
- Nắm vững quy trình triển khai và các phương pháp tốt nhất
- Hiểu về Cơ sở hạ tầng dưới dạng mã với các mẫu Bicep
- Triển khai kiến trúc phức tạp gồm nhiều dịch vụ
- Tối ưu hóa hiệu suất và độ tin cậy của quá trình triển khai

#### Các khái niệm chính cần nắm vững
- Cấu trúc và mô-đun của mẫu Bicep
- Phụ thuộc và thứ tự tài nguyên
- Chiến lược triển khai (blue-green, cập nhật cuốn chiếu)
- Triển khai nhiều khu vực
- Di chuyển cơ sở dữ liệu và quản lý dữ liệu

#### Bài tập thực hành

**Bài tập 3.1: Cơ sở hạ tầng tùy chỉnh**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Bài tập 3.2: Ứng dụng nhiều dịch vụ**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Bài tập 3.3: Tích hợp cơ sở dữ liệu**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Câu hỏi tự đánh giá
1. Sử dụng Bicep thay cho mẫu ARM có ưu điểm gì?
2. Làm thế nào để xử lý việc di chuyển cơ sở dữ liệu trong các lượt triển khai azd?
3. Có những chiến lược nào để triển khai mà không gây gián đoạn dịch vụ?
4. Làm thế nào để quản lý sự phụ thuộc giữa các dịch vụ?
5. Cần cân nhắc những gì khi triển khai nhiều khu vực?

### Mô-đun 4: Xác thực trước khi triển khai (Tuần 5)

#### Mục tiêu học tập
- Triển khai các bước kiểm tra toàn diện trước khi triển khai
- Nắm vững việc lập kế hoạch dung lượng và xác thực tài nguyên
- Hiểu cách chọn SKU và tối ưu hóa chi phí
- Xây dựng quy trình xác thực tự động

#### Các khái niệm chính cần nắm vững
- Hạn ngạch và giới hạn tài nguyên Azure
- Tiêu chí lựa chọn SKU và ảnh hưởng đến chi phí
- Tập lệnh và công cụ xác thực tự động
- Phương pháp lập kế hoạch dung lượng
- Kiểm thử và tối ưu hóa hiệu suất

#### Bài tập thực hành

**Bài tập 4.1: Lập kế hoạch dung lượng**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**Bài tập 4.2: Xác thực trước khi triển khai**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**Bài tập 4.3: Tối ưu hóa SKU**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Câu hỏi tự đánh giá
1. Những yếu tố nào nên ảnh hưởng đến quyết định lựa chọn SKU?
2. Làm thế nào để xác thực khả năng cung cấp tài nguyên Azure trước khi triển khai?
3. Các thành phần chính của hệ thống kiểm tra trước khi triển khai là gì?
4. Làm thế nào để ước tính và kiểm soát chi phí triển khai?
5. Cần có hoạt động giám sát nào để lập kế hoạch dung lượng?

### Mô-đun 5: Khắc phục sự cố và gỡ lỗi (Tuần 6)

#### Mục tiêu học tập
- Nắm vững các phương pháp khắc phục sự cố có hệ thống
- Phát triển chuyên môn trong việc gỡ lỗi các vấn đề triển khai phức tạp
- Triển khai hoạt động giám sát và cảnh báo toàn diện
- Xây dựng quy trình ứng phó sự cố và khôi phục

#### Các khái niệm chính cần nắm vững
- Các kiểu lỗi triển khai thường gặp
- Kỹ thuật phân tích và đối chiếu nhật ký
- Giám sát và tối ưu hóa hiệu suất
- Phát hiện và ứng phó sự cố bảo mật
- Khôi phục sau thảm họa và duy trì hoạt động kinh doanh

#### Bài tập thực hành

**Bài tập 5.1: Các tình huống khắc phục sự cố**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Bài tập 5.2: Triển khai giám sát**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**Bài tập 5.3: Ứng phó sự cố**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Câu hỏi tự đánh giá
1. Phương pháp có hệ thống để khắc phục sự cố khi triển khai azd là gì?
2. Làm thế nào để đối chiếu nhật ký trên nhiều dịch vụ và tài nguyên?
3. Những chỉ số giám sát nào quan trọng nhất để phát hiện sớm sự cố?
4. Làm thế nào để triển khai các quy trình khôi phục sau thảm họa hiệu quả?
5. Các thành phần chính của kế hoạch ứng phó sự cố là gì?

### Mô-đun 6: Chủ đề nâng cao và phương pháp tốt nhất (Tuần 7-8)

#### Mục tiêu học tập
- Triển khai các mô hình triển khai đạt chuẩn doanh nghiệp
- Nắm vững CI/Tích hợp CD và tự động hóa
- Phát triển mẫu tùy chỉnh và đóng góp cho cộng đồng
- Hiểu các yêu cầu nâng cao về bảo mật và tuân thủ

#### Các khái niệm chính cần nắm vững
- CI/Các mô hình tích hợp quy trình CD
- Phát triển và phân phối mẫu tùy chỉnh
- Quản trị và tuân thủ ở cấp doanh nghiệp
- Cấu hình mạng và bảo mật nâng cao
- Tối ưu hóa hiệu suất và quản lý chi phí

#### Bài tập thực hành

**Bài tập 6.1: Tích hợp CI/CD**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Bài tập 6.2: Phát triển mẫu tùy chỉnh**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Bài tập 6.3: Triển khai cho doanh nghiệp**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Câu hỏi tự đánh giá
1. Làm thế nào để tích hợp azd vào các quy trình CI/CD hiện có?
2. Những điểm chính cần cân nhắc khi phát triển mẫu tùy chỉnh là gì?
3. Làm thế nào để triển khai quản trị và tuân thủ trong các lượt triển khai azd?
4. Các phương pháp tốt nhất để triển khai ở quy mô doanh nghiệp là gì?
5. Làm thế nào để đóng góp hiệu quả cho cộng đồng azd?

## Dự án thực hành

### Dự án 1: Trang web hồ sơ cá nhân
**Độ phức tạp**: Cơ bản  
**Thời lượng**: 1-2 tuần

Xây dựng và triển khai trang web hồ sơ cá nhân bằng cách sử dụng:
- Dịch vụ lưu trữ trang web tĩnh trên Azure Storage
- Cấu hình tên miền tùy chỉnh
- Tích hợp CDN để cải thiện hiệu suất toàn cầu
- Quy trình triển khai tự động

**Sản phẩm bàn giao**:
- Trang web hoạt động được triển khai trên Azure
- Mẫu azd tùy chỉnh để triển khai trang hồ sơ
- Tài liệu mô tả quy trình triển khai
- Phân tích chi phí và đề xuất tối ưu hóa

### Dự án 2: Ứng dụng quản lý công việc
**Độ phức tạp**: Trung cấp  
**Thời lượng**: 2-3 tuần

Tạo ứng dụng quản lý công việc full-stack với:
- Frontend React được triển khai lên App Service
- Backend API Node.js có xác thực
- Cơ sở dữ liệu PostgreSQL kèm các tập lệnh di chuyển
- Giám sát bằng Application Insights

**Sản phẩm bàn giao**:
- Ứng dụng hoàn chỉnh có xác thực người dùng
- Lược đồ cơ sở dữ liệu và tập lệnh di chuyển
- Bảng điều khiển giám sát và quy tắc cảnh báo
- Cấu hình triển khai nhiều môi trường

### Dự án 3: Nền tảng thương mại điện tử Microservices
**Độ phức tạp**: Nâng cao  
**Thời lượng**: 4-6 tuần

Thiết kế và triển khai nền tảng thương mại điện tử dựa trên microservices:
- Nhiều dịch vụ API (danh mục, đơn hàng, thanh toán, người dùng)
- Tích hợp hàng đợi thông báo với Service Bus
- Bộ nhớ đệm Redis để tối ưu hóa hiệu suất
- Ghi nhật ký và giám sát toàn diện

**Ví dụ tham khảo**: Xem [Kiến trúc Microservices](../../../examples/container-app/microservices) để xem ví dụ hướng dẫn học tập gồm hai dịch vụ và hướng dẫn triển khai. Hàng đợi, lưu trữ bền vững, xác thực, xử lý thanh toán và tăng cường bảo mật cho môi trường production là các phần việc riêng của dự án.

**Sản phẩm bàn giao**:
- Kiến trúc microservices hoàn chỉnh
- Các mô hình giao tiếp giữa các dịch vụ
- Kiểm thử và tối ưu hóa hiệu suất
- Triển khai bảo mật sẵn sàng cho production

## Đánh giá và chứng nhận

### Bài kiểm tra kiến thức

Hoàn thành các bài đánh giá này sau mỗi mô-đun:

**Bài đánh giá Mô-đun 1**: Khái niệm cơ bản và cài đặt
- Câu hỏi trắc nghiệm về các khái niệm cốt lõi
- Bài tập thực hành cài đặt và cấu hình
- Bài tập triển khai đơn giản

**Bài đánh giá Mô-đun 2**: Cấu hình và môi trường
- Tình huống quản lý môi trường
- Bài tập khắc phục sự cố cấu hình
- Triển khai cấu hình bảo mật

**Bài đánh giá Mô-đun 3**: Triển khai và cung cấp tài nguyên
- Thử thách thiết kế cơ sở hạ tầng
- Tình huống triển khai nhiều dịch vụ
- Bài tập tối ưu hóa hiệu suất

**Bài đánh giá Mô-đun 4**: Xác thực trước khi triển khai
- Tình huống nghiên cứu về lập kế hoạch dung lượng
- Tình huống tối ưu hóa chi phí
- Triển khai quy trình xác thực

**Bài đánh giá Mô-đun 5**: Khắc phục sự cố và gỡ lỗi
- Bài tập chẩn đoán vấn đề
- Nhiệm vụ triển khai giám sát
- Mô phỏng ứng phó sự cố

**Bài đánh giá Mô-đun 6**: Chủ đề nâng cao
- CI/Thiết kế quy trình CD
- Phát triển mẫu tùy chỉnh
- Tình huống kiến trúc doanh nghiệp

### Dự án tổng kết cuối khóa

Thiết kế và triển khai một giải pháp hoàn chỉnh thể hiện khả năng nắm vững tất cả các khái niệm:

**Yêu cầu**:
- Kiến trúc ứng dụng nhiều tầng
- Nhiều môi trường triển khai
- Giám sát và cảnh báo toàn diện
- Triển khai bảo mật và tuân thủ
- Tối ưu hóa chi phí và tinh chỉnh hiệu suất
- Tài liệu và sổ tay vận hành đầy đủ

**Tiêu chí đánh giá**:
- Chất lượng triển khai kỹ thuật
- Mức độ đầy đủ của tài liệu
- Tuân thủ bảo mật và các phương pháp tốt nhất
- Tối ưu hóa hiệu suất và chi phí
- Hiệu quả khắc phục sự cố và giám sát

## Tài nguyên học tập và tài liệu tham khảo

### Tài liệu chính thức
- [Tài liệu Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Tài liệu Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Trung tâm Kiến trúc Azure](https://learn.microsoft.com/en-us/azure/architecture/)

### Tài nguyên cộng đồng
- [Thư viện mẫu AZD](https://azure.github.io/awesome-azd/)
- [Tổ chức GitHub Azure-Samples](https://github.com/Azure-Samples)
- [Kho lưu trữ GitHub Azure Developer CLI](https://github.com/Azure/azure-dev)

### Môi trường thực hành
- [Tài khoản Azure miễn phí](https://azure.microsoft.com/free/)
- [Gói miễn phí Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Công cụ bổ sung
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Gói tiện ích Azure Tools](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Đề xuất lịch học

### Học toàn thời gian (8 tuần)
- **Tuần 1-2**: Mô-đun 1-2 (Bắt đầu, Cấu hình)
- **Tuần 3-4**: Mô-đun 3-4 (Triển khai, Xác thực trước khi triển khai)
- **Tuần 5-6**: Mô-đun 5-6 (Khắc phục sự cố, Chủ đề nâng cao)
- **Tuần 7-8**: Dự án thực hành và bài đánh giá cuối khóa

### Học bán thời gian (16 tuần)
- **Tuần 1-4**: Mô-đun 1 (Bắt đầu)
- **Tuần 5-7**: Mô-đun 2 (Cấu hình và môi trường)
- **Tuần 8-10**: Mô-đun 3 (Triển khai và cung cấp tài nguyên)
- **Tuần 11-12**: Mô-đun 4 (Xác thực trước khi triển khai)
- **Tuần 13-14**: Mô-đun 5 (Khắc phục sự cố và gỡ lỗi)
- **Tuần 15-16**: Mô-đun 6 (Chủ đề nâng cao và đánh giá)

---

## Theo dõi tiến độ và khung đánh giá

### Danh sách kiểm tra hoàn thành chương

Theo dõi tiến độ qua từng chương bằng các kết quả có thể đo lường sau:

#### 📚 Chương 1: Nền tảng và bắt đầu nhanh
- [ ] **Hoàn tất cài đặt**: Đã cài đặt AZD và xác minh trên nền tảng của bạn
- [ ] **Lượt triển khai đầu tiên**: Đã triển khai thành công mẫu todo-nodejs-mongo
- [ ] **Thiết lập môi trường**: Đã cấu hình các biến môi trường đầu tiên
- [ ] **Điều hướng tài nguyên**: Đã khám phá các tài nguyên được triển khai trong Azure Portal
- [ ] **Nắm vững lệnh**: Sử dụng thành thạo các lệnh AZD cơ bản

#### 🤖 Chương 2: Phát triển ưu tiên AI  
- [ ] **Triển khai mẫu AI**: Đã triển khai thành công azure-search-openai-demo
- [ ] **Triển khai RAG**: Đã cấu hình lập chỉ mục và truy xuất tài liệu
- [ ] **Cấu hình mô hình**: Đã thiết lập nhiều mô hình AI với các mục đích khác nhau
- [ ] **Giám sát AI**: Đã triển khai Application Insights cho khối lượng công việc AI
- [ ] **Tối ưu hóa hiệu suất**: Đã tinh chỉnh hiệu suất ứng dụng AI

#### ⚙️ Chương 3: Cấu hình và xác thực
- [ ] **Thiết lập nhiều môi trường**: Đã cấu hình các môi trường dev, staging và prod
- [ ] **Triển khai bảo mật**: Đã thiết lập xác thực bằng danh tính được quản lý
- [ ] **Quản lý bí mật**: Đã tích hợp Azure Key Vault để lưu trữ dữ liệu nhạy cảm
- [ ] **Quản lý tham số**: Đã tạo cấu hình riêng cho từng môi trường
- [ ] **Nắm vững xác thực**: Đã triển khai các mô hình truy cập bảo mật

#### 🏗️ Chương 4: Cơ sở hạ tầng dưới dạng mã và triển khai
- [ ] **Tạo mẫu tùy chỉnh**: Đã xây dựng mẫu ứng dụng nhiều dịch vụ
- [ ] **Nắm vững Bicep**: Đã tạo các thành phần cơ sở hạ tầng dạng mô-đun có thể tái sử dụng
- [ ] **Tự động hóa triển khai**: Đã triển khai các hook trước khi/triển khai sau
- [ ] **Thiết kế kiến trúc**: Đã triển khai kiến trúc microservices phức tạp
- [ ] **Tối ưu hóa mẫu**: Đã tối ưu hóa mẫu về hiệu suất và chi phí

#### 🎯 Chương 5: Giải pháp AI đa tác tử
- [ ] **Đánh giá kiến trúc bán lẻ**: Đã xác định các thành phần ứng dụng còn thiếu và lập kế hoạch triển khai cũng như xác thực chúng
- [ ] **Tùy chỉnh tác tử**: Đã sửa đổi hành vi của tác tử Customer và Inventory
- [ ] **Mở rộng kiến trúc**: Đã triển khai cân bằng tải và tự động mở rộng
- [ ] **Giám sát production**: Đã thiết lập hoạt động giám sát và cảnh báo toàn diện
- [ ] **Tinh chỉnh hiệu suất**: Đã tối ưu hóa hiệu suất hệ thống đa tác tử

#### 🔍 Chương 6: Xác thực và lập kế hoạch trước khi triển khai
- [ ] **Phân tích năng lực**: Phân tích yêu cầu tài nguyên cho các ứng dụng
- [ ] **Tối ưu hóa SKU**: Chọn các bậc dịch vụ tiết kiệm chi phí
- [ ] **Tự động hóa xác thực**: Triển khai các tập lệnh kiểm tra trước khi triển khai
- [ ] **Lập kế hoạch chi phí**: Lập dự toán chi phí và ngân sách triển khai
- [ ] **Đánh giá rủi ro**: Xác định và giảm thiểu rủi ro triển khai

#### 🚨 Chương 7: Khắc phục sự cố và gỡ lỗi
- [ ] **Kỹ năng chẩn đoán**: Gỡ lỗi thành công các bản triển khai bị cố tình làm hỏng
- [ ] **Phân tích nhật ký**: Sử dụng Azure Monitor và Application Insights hiệu quả
- [ ] **Điều chỉnh hiệu năng**: Tối ưu hóa các ứng dụng hoạt động chậm
- [ ] **Quy trình khôi phục**: Triển khai sao lưu và khôi phục sau thảm họa
- [ ] **Thiết lập giám sát**: Thiết lập giám sát chủ động và cảnh báo

#### 🏢 Chương 8: Các mô hình sản xuất và doanh nghiệp
- [ ] **Bảo mật doanh nghiệp**: Triển khai các mô hình bảo mật toàn diện
- [ ] **Khung quản trị**: Thiết lập Azure Policy và quản lý tài nguyên
- [ ] **Giám sát nâng cao**: Tạo bảng điều khiển và cảnh báo tự động
- [ ] **CI/Tích hợp CD**: Xây dựng quy trình triển khai tự động
- [ ] **Triển khai tuân thủ**: Đáp ứng các yêu cầu tuân thủ của doanh nghiệp

### Lộ trình học tập và các cột mốc

#### Tuần 1–2: Xây dựng nền tảng
- **Cột mốc**: Triển khai ứng dụng AI đầu tiên bằng AZD
- **Xác thực**: Ứng dụng hoạt động và có thể truy cập qua URL công khai
- **Kỹ năng**: Quy trình AZD cơ bản và tích hợp dịch vụ AI

#### Tuần 3–4: Thành thạo cấu hình
- **Cột mốc**: Triển khai đa môi trường với xác thực an toàn
- **Xác thực**: Cùng một ứng dụng được triển khai lên môi trường dev/staging/prod
- **Kỹ năng**: Quản lý môi trường và triển khai bảo mật

#### Tuần 5–6: Chuyên sâu về hạ tầng
- **Cột mốc**: Tạo mẫu tùy chỉnh cho ứng dụng phức tạp gồm nhiều dịch vụ
- **Xác thực**: Một thành viên khác trong nhóm triển khai mẫu có thể tái sử dụng
- **Kỹ năng**: Thành thạo Bicep và tự động hóa hạ tầng

#### Tuần 7–8: Triển khai AI nâng cao
- **Cột mốc**: Giải pháp AI đa tác tử sẵn sàng cho môi trường sản xuất
- **Xác thực**: Hệ thống xử lý tải thực tế và có giám sát
- **Kỹ năng**: Điều phối đa tác tử và tối ưu hóa hiệu năng

#### Tuần 9–10: Sẵn sàng cho môi trường sản xuất
- **Cột mốc**: Triển khai cấp doanh nghiệp với sự tuân thủ đầy đủ
- **Xác thực**: Vượt qua đánh giá bảo mật và kiểm tra tối ưu hóa chi phí
- **Kỹ năng**: Quản trị, giám sát và CI/Tích hợp CD

### Đánh giá và chứng nhận

#### Phương pháp xác thực kiến thức
1. **Triển khai thực hành**: Ứng dụng hoạt động cho từng chương
2. **Đánh giá mã**: Đánh giá chất lượng mẫu và cấu hình
3. **Giải quyết vấn đề**: Các tình huống khắc phục sự cố và giải pháp
4. **Hướng dẫn đồng nghiệp**: Giải thích khái niệm cho những người học khác
5. **Đóng góp cho cộng đồng**: Chia sẻ mẫu hoặc cải tiến

#### Kết quả phát triển nghề nghiệp
- **Dự án trong hồ sơ năng lực**: Các bản triển khai học tập và bài tập kiến trúc; để sẵn sàng cho môi trường sản xuất cần triển khai và đánh giá riêng
- **Kỹ năng kỹ thuật**: Chuyên môn về AZD và triển khai AI theo tiêu chuẩn ngành
- **Khả năng giải quyết vấn đề**: Tự khắc phục sự cố và tối ưu hóa
- **Sự ghi nhận của cộng đồng**: Tham gia tích cực vào cộng đồng nhà phát triển Azure
- **Thăng tiến nghề nghiệp**: Các kỹ năng có thể áp dụng trực tiếp vào những vai trò về đám mây và AI

#### Chỉ số thành công
- **Tỷ lệ triển khai thành công**: >95% số lần triển khai thành công
- **Thời gian khắc phục sự cố**: <30 phút cho các vấn đề thường gặp
- **Tối ưu hóa hiệu năng**: Cải thiện rõ rệt về chi phí và hiệu năng
- **Đánh giá bảo mật**: Ghi lại các biện pháp kiểm soát và những thiếu sót còn lại so với yêu cầu của tổ chức; hoàn thành khóa học không đồng nghĩa với việc được chứng nhận tuân thủ
- **Chuyển giao kiến thức**: Khả năng hướng dẫn các nhà phát triển khác

### Học tập liên tục và gắn kết với cộng đồng

#### Luôn cập nhật
- **Các bản cập nhật Azure**: Theo dõi ghi chú phát hành của Azure Developer CLI
- **Sự kiện cộng đồng**: Tham gia các sự kiện dành cho nhà phát triển Azure và AI
- **Tài liệu**: Đóng góp vào tài liệu và ví dụ của cộng đồng
- **Vòng phản hồi**: Gửi phản hồi về nội dung khóa học và các dịch vụ Azure

#### Phát triển sự nghiệp
- **Mạng lưới chuyên môn**: Kết nối với các chuyên gia về Azure và AI
- **Cơ hội diễn thuyết**: Trình bày những điều đã học tại hội nghị hoặc buổi gặp mặt
- **Đóng góp cho mã nguồn mở**: Đóng góp vào các mẫu và công cụ AZD
- **Cố vấn**: Hướng dẫn các nhà phát triển khác trên hành trình học AZD

---

**Điều hướng chương:**
- **📚 Trang chủ khóa học**: [AZD cho người mới bắt đầu](../README.md)
- **📖 Bắt đầu học**: [Chương 1: Nền tảng và bắt đầu nhanh](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Theo dõi tiến độ**: Theo dõi tiến trình của bạn trong lộ trình học tập toàn diện gồm 8 chương
- **🤝 Cộng đồng**: [Discord Azure](https://discord.gg/microsoft-azure) để được hỗ trợ và thảo luận

**Theo dõi tiến độ học tập**: Sử dụng hướng dẫn có cấu trúc này để thành thạo Azure Developer CLI thông qua lộ trình học tập thực tiễn, tăng dần với kết quả có thể đo lường và lợi ích phát triển nghề nghiệp.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->