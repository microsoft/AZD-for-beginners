# Cẩm nang học tập - Mục tiêu học tập toàn diện

**Điều hướng lộ trình học tập**
- **📚 Trang chủ khóa học**: [AZD cho người mới bắt đầu](../README.md)
- **📖 Bắt đầu học**: [Chương 1: Nền tảng & Bắt đầu nhanh](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Theo dõi tiến độ**: [Hoàn thành khóa học](../README.md#-course-completion--certification)

## Giới thiệu

Cẩm nang học tập toàn diện này cung cấp các mục tiêu học tập có cấu trúc, khái niệm chính, bài tập thực hành và tài liệu đánh giá để giúp bạn thành thạo Azure Developer CLI (azd). Hãy dùng cẩm nang này để theo dõi tiến độ và đảm bảo bạn đã học hết các chủ đề thiết yếu.

## Mục tiêu học tập

Sau khi hoàn thành cẩm nang học tập này, bạn sẽ có thể:
- Thành thạo mọi khái niệm cơ bản và nâng cao của Azure Developer CLI
- Phát triển kỹ năng thực tế trong triển khai và quản lý ứng dụng Azure
- Tự tin khắc phục sự cố và tối ưu hóa các lần triển khai
- Hiểu các phương pháp triển khai sẵn sàng cho môi trường production và các cân nhắc về bảo mật

## Kết quả học tập

Sau khi hoàn thành tất cả các phần của cẩm nang học tập này, bạn sẽ có thể:
- Thiết kế, triển khai và quản lý kiến trúc ứng dụng hoàn chỉnh bằng azd
- Triển khai các chiến lược toàn diện về giám sát, bảo mật và tối ưu hóa chi phí
- Tự khắc phục các sự cố triển khai phức tạp
- Tạo mẫu tùy chỉnh và đóng góp cho cộng đồng azd

## Cấu trúc học tập gồm 8 chương

### Chương 1: Nền tảng & Bắt đầu nhanh (Tuần 1)
**Thời lượng**: 30-45 phút | **Độ phức tạp**: ⭐

#### Mục tiêu học tập
- Hiểu các khái niệm cốt lõi và thuật ngữ của Azure Developer CLI
- Cài đặt và cấu hình AZD thành công trên nền tảng phát triển của bạn
- Triển khai ứng dụng đầu tiên bằng một mẫu có sẵn
- Sử dụng hiệu quả giao diện dòng lệnh AZD

#### Các khái niệm chính cần nắm vững
- Cấu trúc và thành phần dự án AZD (azure.yaml, infra/, src/)
- Quy trình triển khai dựa trên mẫu
- Kiến thức cơ bản về cấu hình môi trường
- Quản lý nhóm tài nguyên và gói đăng ký

#### Bài tập thực hành
1. **Xác minh cài đặt**: Cài đặt AZD và xác minh bằng `azd version`
2. **Triển khai đầu tiên**: Triển khai thành công mẫu todo-nodejs-mongo
3. **Thiết lập môi trường**: Cấu hình các biến môi trường đầu tiên
4. **Khám phá tài nguyên**: Điều hướng đến các tài nguyên đã triển khai trong Azure Portal

#### Câu hỏi đánh giá
- Các thành phần cốt lõi của dự án AZD là gì?
- Làm thế nào để khởi tạo dự án mới từ một mẫu?
- Sự khác nhau giữa `azd up` và `azd deploy`?
- Làm thế nào để quản lý nhiều môi trường bằng AZD?

---

### Chương 2: Phát triển ưu tiên AI (Tuần 2)
**Thời lượng**: 4-5 giờ, bao gồm cả hội thảo thực hành | **Độ phức tạp**: ⭐⭐

#### Mục tiêu học tập
- Tích hợp dịch vụ Microsoft Foundry vào quy trình làm việc AZD
- Sử dụng gói `microsoft.foundry` GA với AZD 1.37.0+ để phát triển tác tử được lưu trữ
- Triển khai và cấu hình ứng dụng hỗ trợ AI
- Hiểu về RAG (Tạo sinh tăng cường truy xuất) và các mẫu triển khai
- Quản lý việc triển khai và mở rộng quy mô mô hình AI

#### Các khái niệm chính cần nắm vững
- Tích hợp dịch vụ Microsoft Foundry Models và quản lý API
- Cấu hình AI Search và lập chỉ mục vector
- Chiến lược triển khai mô hình và hoạch định dung lượng
- Giám sát ứng dụng AI và tối ưu hóa hiệu năng
- Local Agent Inspector so với dấu vết trên đám mây, triển khai mã nguồn và tài sản đánh giá trong hệ thống quản lý phiên bản

#### Bài tập thực hành
1. **Triển khai trò chuyện AI**: Triển khai mẫu azure-search-openai-demo
2. **Triển khai RAG**: Cấu hình lập chỉ mục và truy xuất tài liệu
3. **Cấu hình mô hình**: Thiết lập nhiều mô hình AI với các mục đích khác nhau
4. **Giám sát AI**: Triển khai Application Insights cho khối lượng công việc AI
5. **Tác tử được lưu trữ GA**: Làm theo [hướng dẫn về tác tử được lưu trữ](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); so sánh phản hồi cục bộ và trên đám mây, xem kết quả đánh giá và xác minh quyền sở hữu việc dọn dẹp

#### Câu hỏi đánh giá
- Làm thế nào để cấu hình dịch vụ Microsoft Foundry Models trong mẫu AZD?
- Các thành phần chính của kiến trúc RAG là gì?
- Làm thế nào để quản lý dung lượng và khả năng mở rộng của mô hình AI?
- Những chỉ số giám sát nào quan trọng đối với ứng dụng AI?
- Những tiện ích mở rộng nào được bao gồm trong `microsoft.foundry`, và tại sao các đánh giá được cài đặt riêng?
- Vì sao các bài kiểm thử tác tử cục bộ vẫn phát sinh chi phí sử dụng mô hình Azure?
- Điều gì sẽ `azd down` còn lại khi bạn sử dụng lại một dự án Foundry hiện có?

---

### Chương 3: Cấu hình & Xác thực (Tuần 3)
**Thời lượng**: 45-60 phút | **Độ phức tạp**: ⭐⭐

#### Mục tiêu học tập
- Nắm vững chiến lược cấu hình và quản lý môi trường
- Triển khai các mẫu xác thực an toàn và danh tính được quản lý
- Tổ chức tài nguyên theo quy ước đặt tên phù hợp
- Cấu hình triển khai đa môi trường (dev, staging, prod)

#### Các khái niệm chính cần nắm vững
- Thứ bậc môi trường và mức độ ưu tiên cấu hình
- Xác thực bằng danh tính được quản lý và service principal
- Tích hợp Key Vault để quản lý bí mật
- Quản lý tham số theo từng môi trường

#### Bài tập thực hành
1. **Thiết lập đa môi trường**: Cấu hình môi trường dev, staging và prod
2. **Cấu hình bảo mật**: Triển khai xác thực bằng danh tính được quản lý
3. **Quản lý bí mật**: Tích hợp Azure Key Vault để lưu trữ dữ liệu nhạy cảm
4. **Quản lý tham số**: Tạo cấu hình riêng cho từng môi trường

#### Câu hỏi đánh giá
- Làm thế nào để cấu hình các môi trường khác nhau bằng AZD?
- Lợi ích của việc dùng danh tính được quản lý thay vì service principal là gì?
- Làm thế nào để quản lý bí mật của ứng dụng một cách an toàn?
- Thứ bậc cấu hình trong AZD là gì?

---

### Chương 4: Cơ sở hạ tầng dưới dạng mã & Triển khai (Tuần 4-5)
**Thời lượng**: 1-1,5 giờ | **Độ phức tạp**: ⭐⭐⭐

#### Mục tiêu học tập
- Tạo và tùy chỉnh mẫu cơ sở hạ tầng Bicep
- Triển khai các mẫu và quy trình triển khai nâng cao
- Hiểu các chiến lược cung cấp tài nguyên
- Thiết kế kiến trúc đa dịch vụ có khả năng mở rộng

- Triển khai ứng dụng được đóng gói trong container bằng Azure Container Apps và AZD


#### Các khái niệm chính cần nắm vững
- Cấu trúc mẫu Bicep và các phương pháp hay nhất
- Phụ thuộc giữa các tài nguyên và thứ tự triển khai
- Tệp tham số và tính mô-đun của mẫu
- Hook tùy chỉnh và tự động hóa triển khai
- Các mẫu triển khai ứng dụng container (bắt đầu nhanh, production, microservices)

#### Bài tập thực hành
1. **Tạo mẫu tùy chỉnh**: Xây dựng mẫu ứng dụng đa dịch vụ
2. **Thành thạo Bicep**: Tạo các thành phần cơ sở hạ tầng dạng mô-đun, có thể tái sử dụng
3. **Tự động hóa triển khai**: Triển khai hook trước/và sau khi triển khai
4. **Thiết kế kiến trúc**: Triển khai kiến trúc microservices phức tạp
5. **Triển khai ứng dụng container**: Triển khai [API Flask đơn giản](../../../examples/container-app/simple-flask-api) và [Kiến trúc Microservices](../../../examples/container-app/microservices) các ví dụ bằng AZD

#### Câu hỏi đánh giá
- Làm thế nào để tạo mẫu Bicep tùy chỉnh cho AZD?
- Các phương pháp hay nhất để tổ chức mã cơ sở hạ tầng là gì?
- Làm thế nào để xử lý phụ thuộc giữa các tài nguyên trong mẫu?
- Những mẫu triển khai nào hỗ trợ cập nhật không gián đoạn?

---

### Chương 5: Giải pháp AI đa tác tử (Tuần 6-7)
**Thời lượng**: 2-3 giờ | **Độ phức tạp**: ⭐⭐⭐⭐

#### Mục tiêu học tập
- Thiết kế và triển khai kiến trúc AI đa tác tử
- Điều phối sự cộng tác và giao tiếp giữa các tác tử
- Triển khai giải pháp AI sẵn sàng cho production với khả năng giám sát
- Hiểu các mô hình chuyên biệt hóa tác tử và quy trình làm việc
- Tích hợp microservice được đóng gói trong container như một phần của giải pháp đa tác tử

#### Các khái niệm chính cần nắm vững
- Các mẫu kiến trúc đa tác tử và nguyên tắc thiết kế
- Giao thức giao tiếp giữa tác tử và luồng dữ liệu
- Cân bằng tải và chiến lược mở rộng quy mô cho tác tử AI
- Giám sát hệ thống đa tác tử trong môi trường production
- Giao tiếp giữa các dịch vụ trong môi trường container hóa

#### Bài tập thực hành
1. **Đánh giá kiến trúc bán lẻ**: Phân tích bản thiết kế bán lẻ và xác định những thành phần ứng dụng nào cần được triển khai trước khi triển khai hệ thống
2. **Tùy chỉnh tác tử**: Điều chỉnh hành vi của tác tử Customer và Inventory
3. **Mở rộng quy mô kiến trúc**: Triển khai cân bằng tải và tự động mở rộng quy mô
4. **Giám sát production**: Thiết lập khả năng giám sát và cảnh báo toàn diện
5. **Tích hợp microservices**: Mở rộng ví dụ [Kiến trúc Microservices](../../../examples/container-app/microservices) để hỗ trợ quy trình làm việc dựa trên tác tử

#### Câu hỏi đánh giá
- Làm thế nào để thiết kế các mẫu giao tiếp đa tác tử hiệu quả?
- Những cân nhắc chính khi mở rộng quy mô khối lượng công việc của tác tử AI là gì?
- Làm thế nào để giám sát và gỡ lỗi hệ thống AI đa tác tử?
- Những mẫu production nào đảm bảo độ tin cậy cho tác tử AI?

---

### Chương 6: Xác thực & Lập kế hoạch trước khi triển khai (Tuần 8)
**Thời lượng**: 1 giờ | **Độ phức tạp**: ⭐⭐

#### Mục tiêu học tập
- Thực hiện hoạch định dung lượng và xác thực tài nguyên toàn diện
- Chọn SKU Azure tối ưu để tiết kiệm chi phí
- Triển khai các bước kiểm tra và xác thực tự động trước khi chạy
- Lập kế hoạch triển khai với chiến lược tối ưu hóa chi phí

#### Các khái niệm chính cần nắm vững
- Hạn ngạch tài nguyên Azure và giới hạn dung lượng
- Tiêu chí chọn SKU và tối ưu hóa chi phí
- Tập lệnh xác thực và kiểm thử tự động
- Lập kế hoạch triển khai và đánh giá rủi ro

#### Bài tập thực hành
1. **Phân tích dung lượng**: Phân tích yêu cầu tài nguyên cho ứng dụng của bạn
2. **Tối ưu hóa SKU**: So sánh và chọn các cấp dịch vụ tiết kiệm chi phí
3. **Tự động hóa xác thực**: Triển khai tập lệnh kiểm tra trước khi triển khai
4. **Lập kế hoạch chi phí**: Lập dự toán chi phí và ngân sách triển khai

#### Câu hỏi đánh giá
- Làm thế nào để xác thực dung lượng Azure trước khi triển khai?
- Những yếu tố nào ảnh hưởng đến quyết định chọn SKU?
- Làm thế nào để tự động hóa việc xác thực trước khi triển khai?
- Những chiến lược nào giúp tối ưu hóa chi phí triển khai?

---

### Chương 7: Khắc phục sự cố & Gỡ lỗi (Tuần 9)
**Thời lượng**: 1-1,5 giờ | **Độ phức tạp**: ⭐⭐

#### Mục tiêu học tập
- Phát triển phương pháp gỡ lỗi có hệ thống cho các lần triển khai AZD
- Khắc phục các sự cố triển khai và cấu hình thường gặp
- Gỡ lỗi các vấn đề đặc thù của AI và sự cố hiệu năng
- Triển khai giám sát và cảnh báo để chủ động phát hiện sự cố

#### Các khái niệm chính cần nắm vững
- Kỹ thuật chẩn đoán và chiến lược ghi nhật ký
- Các kiểu lỗi thường gặp và cách khắc phục
- Giám sát và tối ưu hóa hiệu năng
- Quy trình ứng phó sự cố và khôi phục

#### Bài tập thực hành
1. **Kỹ năng chẩn đoán**: Thực hành với các lần triển khai được cố ý làm hỏng
2. **Phân tích nhật ký**: Sử dụng Azure Monitor và Application Insights hiệu quả
3. **Điều chỉnh hiệu năng**: Tối ưu hóa các ứng dụng hoạt động chậm
4. **Quy trình khôi phục**: Triển khai sao lưu và khôi phục sau thảm họa

#### Câu hỏi đánh giá
- Những lỗi triển khai AZD thường gặp nhất là gì?
- Làm thế nào để gỡ lỗi các vấn đề xác thực và quyền?
- Những chiến lược giám sát nào giúp ngăn ngừa sự cố production?
- Làm thế nào để tối ưu hóa hiệu năng ứng dụng trong Azure?

---

### Chương 8: Mẫu Production & Doanh nghiệp (Tuần 10-11)
**Thời lượng**: 2-3 giờ | **Độ phức tạp**: ⭐⭐⭐⭐

#### Mục tiêu học tập
- Triển khai chiến lược triển khai cấp doanh nghiệp
- Thiết kế mẫu bảo mật và khung tuân thủ
- Thiết lập hoạt động giám sát, quản trị và quản lý chi phí
- Tạo các quy trình CI/CD có tích hợp AZD và khả năng mở rộng
- Áp dụng các phương pháp hay nhất để triển khai ứng dụng container trong môi trường production (bảo mật, giám sát, chi phí, CI/CD)

#### Các khái niệm chính cần nắm vững
- Yêu cầu về bảo mật và tuân thủ cấp doanh nghiệp
- Khung quản trị và triển khai chính sách
- Giám sát nâng cao và quản lý chi phí
- CI/Tích hợp CD và quy trình triển khai tự động
- Chiến lược triển khai xanh-lam và canary cho khối lượng công việc được container hóa

#### Bài tập thực hành
1. **Bảo mật doanh nghiệp**: Triển khai các mẫu bảo mật toàn diện
2. **Khung quản trị**: Thiết lập Azure Policy và quản lý tài nguyên
3. **Giám sát nâng cao**: Tạo bảng thông tin và cảnh báo tự động
4. **CI/Tích hợp CD**: Xây dựng quy trình triển khai tự động
5. **Container Apps trong môi trường production**: Áp dụng bảo mật, giám sát và tối ưu hóa chi phí cho [Kiến trúc Microservices](../../../examples/container-app/microservices) ví dụ

#### Câu hỏi đánh giá
- Làm thế nào để triển khai bảo mật doanh nghiệp trong các lần triển khai AZD?
- Những mẫu quản trị nào đảm bảo tuân thủ và kiểm soát chi phí?
- Làm thế nào để thiết kế hoạt động giám sát có khả năng mở rộng cho các hệ thống production?
- Những mẫu CI/CD nào hoạt động hiệu quả nhất với quy trình AZD?

#### Mục tiêu học tập
- Hiểu các kiến thức nền tảng và khái niệm cốt lõi của Azure Developer CLI
- Cài đặt và cấu hình azd thành công trong môi trường phát triển của bạn
- Hoàn thành lần triển khai đầu tiên bằng một mẫu có sẵn
- Điều hướng cấu trúc dự án azd và hiểu các thành phần chính

#### Các khái niệm chính cần nắm vững
- Mẫu, môi trường và dịch vụ
- Cấu trúc cấu hình azure.yaml
- Các lệnh azd cơ bản (init, up, down, deploy)
- Nguyên tắc Cơ sở hạ tầng dưới dạng mã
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

**Bài tập 1.2: Triển khai đầu tiên**
```text
# Deploy a simple web application:
1. Initialize project in an empty directory: azd init --template todo-nodejs-mongo .
2. Review project structure and configuration files
3. Deploy to Azure: azd up
4. Test the deployed application
5. Clean up resources: azd down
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
3. Làm thế nào để cấu hình các SKU khác nhau cho từng môi trường?
4. Những hệ quả về bảo mật của các phương thức xác thực khác nhau là gì?
5. Làm thế nào để quản lý bí mật và dữ liệu cấu hình nhạy cảm?

### Mô-đun 3: Triển khai và cung cấp tài nguyên (Tuần 4)

#### Mục tiêu học tập
- Nắm vững quy trình triển khai và các phương pháp hay nhất
- Hiểu Cơ sở hạ tầng dưới dạng mã với mẫu Bicep
- Triển khai kiến trúc đa dịch vụ phức tạp
- Tối ưu hóa hiệu năng và độ tin cậy khi triển khai

#### Các khái niệm chính cần nắm vững
- Cấu trúc và mô-đun của mẫu Bicep
- Phụ thuộc giữa các tài nguyên và thứ tự triển khai
- Chiến lược triển khai (xanh-lam, cập nhật luân phiên)
- Triển khai đa vùng
- Di chuyển cơ sở dữ liệu và quản lý dữ liệu

#### Bài tập thực hành

**Bài tập 3.1: Hạ tầng tùy chỉnh**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Bài tập 3.2: Ứng dụng đa dịch vụ**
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
1. Việc sử dụng Bicep thay cho mẫu ARM có những ưu điểm gì?
2. Bạn xử lý việc di chuyển cơ sở dữ liệu trong các đợt triển khai azd như thế nào?
3. Có những chiến lược nào để triển khai không gây gián đoạn?
4. Bạn quản lý các phần phụ thuộc giữa các dịch vụ như thế nào?
5. Cần cân nhắc những gì khi triển khai đa khu vực?

### Mô-đun 4: Xác thực trước khi triển khai (Tuần 5)

#### Mục tiêu học tập
- Thực hiện các bước kiểm tra toàn diện trước khi triển khai
- Nắm vững việc lập kế hoạch dung lượng và xác thực tài nguyên
- Hiểu cách chọn SKU và tối ưu hóa chi phí
- Xây dựng các quy trình xác thực tự động

#### Các khái niệm chính cần nắm vững
- Hạn mức và giới hạn tài nguyên Azure
- Tiêu chí chọn SKU và tác động đến chi phí
- Các tập lệnh và công cụ xác thực tự động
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
1. Những yếu tố nào nên ảnh hưởng đến quyết định chọn SKU?
2. Bạn xác thực khả năng cung cấp tài nguyên Azure trước khi triển khai như thế nào?
3. Các thành phần chính của hệ thống kiểm tra trước khi triển khai là gì?
4. Bạn ước tính và kiểm soát chi phí triển khai như thế nào?
5. Cần có những hoạt động giám sát nào để lập kế hoạch dung lượng?

### Mô-đun 5: Khắc phục sự cố và gỡ lỗi (Tuần 6)

#### Mục tiêu học tập
- Nắm vững các phương pháp khắc phục sự cố có hệ thống
- Phát triển chuyên môn trong việc gỡ lỗi các vấn đề triển khai phức tạp
- Triển khai hoạt động giám sát và cảnh báo toàn diện
- Xây dựng quy trình ứng phó sự cố và khôi phục

#### Các khái niệm chính cần nắm vững
- Các dạng lỗi triển khai thường gặp
- Kỹ thuật phân tích và tương quan nhật ký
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
2. Bạn tương quan nhật ký giữa nhiều dịch vụ và tài nguyên như thế nào?
3. Những chỉ số giám sát nào quan trọng nhất để phát hiện sớm sự cố?
4. Bạn triển khai quy trình khôi phục sau thảm họa hiệu quả như thế nào?
5. Các thành phần chính của kế hoạch ứng phó sự cố là gì?

### Mô-đun 6: Chủ đề nâng cao và phương pháp hay nhất (Tuần 7-8)

#### Mục tiêu học tập
- Triển khai các mẫu triển khai cấp doanh nghiệp
- Nắm vững tích hợp CI/CD và tự động hóa
- Phát triển mẫu tùy chỉnh và đóng góp cho cộng đồng
- Hiểu các yêu cầu nâng cao về bảo mật và tuân thủ

#### Các khái niệm chính cần nắm vững
- Tích hợp quy trình CI/CD và các mẫu tự động hóa
- Phát triển và phân phối mẫu tùy chỉnh
- Quản trị và tuân thủ cấp doanh nghiệp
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

**Bài tập 6.3: Triển khai cấp doanh nghiệp**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Câu hỏi tự đánh giá
1. Bạn tích hợp azd vào các quy trình CI/CD hiện có như thế nào?
2. Những điều gì cần cân nhắc khi phát triển mẫu tùy chỉnh?
3. Bạn triển khai quản trị và tuân thủ trong các đợt triển khai azd như thế nào?
4. Các phương pháp hay nhất cho triển khai quy mô doanh nghiệp là gì?
5. Bạn đóng góp hiệu quả cho cộng đồng azd như thế nào?

## Dự án thực hành

### Dự án 1: Trang web hồ sơ cá nhân
**Độ phức tạp**: Người mới bắt đầu  
**Thời lượng**: 1-2 tuần

Xây dựng và triển khai trang web hồ sơ cá nhân bằng cách sử dụng:
- Lưu trữ trang web tĩnh trên Azure Storage
- Cấu hình tên miền tùy chỉnh
- Tích hợp CDN để cải thiện hiệu suất toàn cầu
- Quy trình triển khai tự động

**Sản phẩm bàn giao**:
- Trang web hoạt động được triển khai trên Azure
- Mẫu azd tùy chỉnh cho việc triển khai trang hồ sơ
- Tài liệu về quy trình triển khai
- Phân tích chi phí và đề xuất tối ưu hóa

### Dự án 2: Ứng dụng quản lý công việc
**Độ phức tạp**: Trung cấp  
**Thời lượng**: 2-3 tuần

Tạo ứng dụng quản lý công việc full-stack với:
- Giao diện React được triển khai lên App Service
- Backend API Node.js có xác thực
- Cơ sở dữ liệu PostgreSQL có các tập lệnh di chuyển
- Giám sát bằng Application Insights

**Sản phẩm bàn giao**:
- Ứng dụng hoàn chỉnh có xác thực người dùng
- Lược đồ cơ sở dữ liệu và tập lệnh di chuyển
- Bảng điều khiển giám sát và quy tắc cảnh báo
- Cấu hình triển khai đa môi trường

### Dự án 3: Nền tảng thương mại điện tử vi dịch vụ
**Độ phức tạp**: Nâng cao  
**Thời lượng**: 4-6 tuần

Thiết kế và triển khai nền tảng thương mại điện tử dựa trên vi dịch vụ:
- Nhiều dịch vụ API (danh mục, đơn hàng, thanh toán, người dùng)
- Tích hợp hàng đợi thông báo với Service Bus
- Bộ nhớ đệm Redis để tối ưu hóa hiệu suất
- Ghi nhật ký và giám sát toàn diện

**Ví dụ tham khảo**: Xem [Kiến trúc vi dịch vụ](../../../examples/container-app/microservices) để xem mẫu học tập gồm hai dịch vụ và hướng dẫn triển khai. Hàng đợi, lưu trữ dữ liệu, xác thực, xử lý thanh toán và hoàn thiện cho môi trường sản xuất là những phần việc riêng của dự án.

**Sản phẩm bàn giao**:
- Kiến trúc vi dịch vụ hoàn chỉnh
- Các mẫu giao tiếp giữa các dịch vụ
- Kiểm thử và tối ưu hóa hiệu suất
- Triển khai bảo mật sẵn sàng cho môi trường sản xuất

## Đánh giá và chứng nhận

### Bài kiểm tra kiến thức

Hoàn thành các bài đánh giá này sau mỗi mô-đun:

**Bài đánh giá Mô-đun 1**: Các khái niệm cơ bản và cài đặt
- Câu hỏi trắc nghiệm về các khái niệm cốt lõi
- Bài tập thực hành cài đặt và cấu hình
- Bài tập triển khai đơn giản

**Bài đánh giá Mô-đun 2**: Cấu hình và môi trường
- Các tình huống quản lý môi trường
- Bài tập khắc phục sự cố cấu hình
- Triển khai cấu hình bảo mật

**Bài đánh giá Mô-đun 3**: Triển khai và cấp phát tài nguyên
- Thử thách thiết kế hạ tầng
- Các tình huống triển khai đa dịch vụ
- Bài tập tối ưu hóa hiệu suất

**Bài đánh giá Mô-đun 4**: Xác thực trước khi triển khai
- Nghiên cứu tình huống lập kế hoạch dung lượng
- Các tình huống tối ưu hóa chi phí
- Triển khai quy trình xác thực

**Bài đánh giá Mô-đun 5**: Khắc phục sự cố và gỡ lỗi
- Bài tập chẩn đoán vấn đề
- Bài tập triển khai giám sát
- Mô phỏng ứng phó sự cố

**Bài đánh giá Mô-đun 6**: Chủ đề nâng cao
- CI/Thiết kế quy trình CD
- Phát triển mẫu tùy chỉnh
- Các tình huống kiến trúc doanh nghiệp

### Dự án tổng kết cuối khóa

Thiết kế và triển khai một giải pháp hoàn chỉnh thể hiện sự thành thạo tất cả các khái niệm:

**Yêu cầu**:
- Kiến trúc ứng dụng nhiều tầng
- Nhiều môi trường triển khai
- Giám sát và cảnh báo toàn diện
- Triển khai bảo mật và tuân thủ
- Tối ưu hóa chi phí và tinh chỉnh hiệu suất
- Tài liệu và hướng dẫn vận hành đầy đủ

**Tiêu chí đánh giá**:
- Chất lượng triển khai kỹ thuật
- Mức độ đầy đủ của tài liệu
- Tuân thủ bảo mật và các phương pháp hay nhất
- Tối ưu hóa hiệu suất và chi phí
- Hiệu quả khắc phục sự cố và giám sát

## Tài nguyên học tập và tài liệu tham khảo

### Tài liệu chính thức
- [Tài liệu Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Tài liệu Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Trung tâm kiến trúc Azure](https://learn.microsoft.com/en-us/azure/architecture/)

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
- **Tuần 1-2**: Mô-đun 1-2 (Bắt đầu, cấu hình)
- **Tuần 3-4**: Mô-đun 3-4 (Triển khai, xác thực trước khi triển khai)
- **Tuần 5-6**: Mô-đun 5-6 (Khắc phục sự cố, chủ đề nâng cao)
- **Tuần 7-8**: Dự án thực hành và đánh giá cuối khóa

### Học bán thời gian (16 tuần)
- **Tuần 1-4**: Mô-đun 1 (Bắt đầu)
- **Tuần 5-7**: Mô-đun 2 (Cấu hình và môi trường)
- **Tuần 8-10**: Mô-đun 3 (Triển khai và cấp phát tài nguyên)
- **Tuần 11-12**: Mô-đun 4 (Xác thực trước khi triển khai)
- **Tuần 13-14**: Mô-đun 5 (Khắc phục sự cố và gỡ lỗi)
- **Tuần 15-16**: Mô-đun 6 (Chủ đề nâng cao và đánh giá)

---

## Theo dõi tiến độ và khung đánh giá

### Danh sách kiểm tra hoàn thành chương

Theo dõi tiến độ qua từng chương bằng các kết quả có thể đo lường sau:

#### 📚 Chương 1: Nền tảng và bắt đầu nhanh
- [ ] **Hoàn tất cài đặt**: Đã cài đặt và xác minh AZD trên nền tảng của bạn
- [ ] **Triển khai đầu tiên**: Triển khai thành công mẫu todo-nodejs-mongo
- [ ] **Thiết lập môi trường**: Đã cấu hình các biến môi trường đầu tiên
- [ ] **Khám phá tài nguyên**: Đã khám phá các tài nguyên được triển khai trong Azure Portal
- [ ] **Thành thạo lệnh**: Sử dụng thành thạo các lệnh AZD cơ bản

#### 🤖 Chương 2: Phát triển ưu tiên AI  
- [ ] **Triển khai mẫu AI**: Triển khai thành công azure-search-openai-demo
- [ ] **Triển khai RAG**: Đã cấu hình lập chỉ mục và truy xuất tài liệu
- [ ] **Cấu hình mô hình**: Thiết lập nhiều mô hình AI cho các mục đích khác nhau
- [ ] **Giám sát AI**: Đã triển khai Application Insights cho khối lượng công việc AI
- [ ] **Tối ưu hóa hiệu suất**: Đã tinh chỉnh hiệu suất ứng dụng AI

#### ⚙️ Chương 3: Cấu hình và xác thực
- [ ] **Thiết lập đa môi trường**: Đã cấu hình môi trường dev, staging và prod
- [ ] **Triển khai bảo mật**: Đã thiết lập xác thực bằng danh tính được quản lý
- [ ] **Quản lý bí mật**: Đã tích hợp Azure Key Vault để lưu trữ dữ liệu nhạy cảm
- [ ] **Quản lý tham số**: Đã tạo cấu hình riêng cho từng môi trường
- [ ] **Thành thạo xác thực**: Đã triển khai các mẫu truy cập an toàn

#### 🏗️ Chương 4: Cơ sở hạ tầng dưới dạng mã và triển khai
- [ ] **Tạo mẫu tùy chỉnh**: Đã xây dựng mẫu ứng dụng đa dịch vụ
- [ ] **Thành thạo Bicep**: Đã tạo các thành phần hạ tầng theo mô-đun, có thể tái sử dụng
- [ ] **Tự động hóa triển khai**: Đã triển khai các hook trước/và sau khi triển khai
- [ ] **Thiết kế kiến trúc**: Đã triển khai kiến trúc vi dịch vụ phức tạp
- [ ] **Tối ưu hóa mẫu**: Đã tối ưu hóa mẫu để cải thiện hiệu suất và chi phí

#### 🎯 Chương 5: Giải pháp AI đa tác tử
- [ ] **Đánh giá kiến trúc bán lẻ**: Đã xác định các thành phần ứng dụng còn thiếu và lập kế hoạch triển khai, xác thực chúng
- [ ] **Tùy chỉnh tác tử**: Đã sửa đổi hành vi của tác tử Customer và Inventory
- [ ] **Mở rộng kiến trúc**: Đã triển khai cân bằng tải và tự động mở rộng
- [ ] **Giám sát môi trường sản xuất**: Đã thiết lập hoạt động giám sát và cảnh báo toàn diện
- [ ] **Tinh chỉnh hiệu suất**: Đã tối ưu hóa hiệu suất hệ thống đa tác tử

#### 🔍 Chương 6: Xác thực và lập kế hoạch trước khi triển khai
- [ ] **Phân tích dung lượng**: Đã phân tích yêu cầu tài nguyên của các ứng dụng
- [ ] **Tối ưu hóa SKU**: Đã chọn các bậc dịch vụ tiết kiệm chi phí
- [ ] **Tự động hóa xác thực**: Đã triển khai các tập lệnh kiểm tra trước khi triển khai
- [ ] **Lập kế hoạch chi phí**: Đã lập dự toán chi phí triển khai và ngân sách
- [ ] **Đánh giá rủi ro**: Đã xác định và giảm thiểu rủi ro triển khai

#### 🚨 Chương 7: Khắc phục sự cố và gỡ lỗi
- [ ] **Kỹ năng chẩn đoán**: Đã gỡ lỗi thành công các đợt triển khai được cố ý cấu hình sai
- [ ] **Phân tích nhật ký**: Đã sử dụng Azure Monitor và Application Insights hiệu quả
- [ ] **Tinh chỉnh hiệu suất**: Đã tối ưu hóa các ứng dụng hoạt động chậm
- [ ] **Quy trình khôi phục**: Đã triển khai sao lưu và khôi phục sau thảm họa
- [ ] **Thiết lập giám sát**: Đã tạo hoạt động giám sát và cảnh báo chủ động

#### 🏢 Chương 8: Các mẫu cho môi trường sản xuất và doanh nghiệp
- [ ] **Bảo mật doanh nghiệp**: Đã triển khai các mẫu bảo mật toàn diện
- [ ] **Khung quản trị**: Đã thiết lập Azure Policy và quản lý tài nguyên
- [ ] **Giám sát nâng cao**: Đã tạo bảng điều khiển và cảnh báo tự động
- [ ] **Tích hợp CI/CD**: Đã xây dựng các quy trình triển khai tự động
- [ ] **Triển khai tuân thủ**: Đã đáp ứng các yêu cầu tuân thủ của doanh nghiệp

### Lộ trình học tập và các cột mốc

#### Tuần 1-2: Xây dựng nền tảng
- **Cột mốc**: Triển khai ứng dụng AI đầu tiên bằng AZD
- **Xác thực**: Ứng dụng hoạt động và có thể truy cập qua URL công khai
- **Kỹ năng**: Quy trình AZD cơ bản và tích hợp dịch vụ AI

#### Tuần 3-4: Thành thạo cấu hình
- **Cột mốc**: Triển khai đa môi trường với xác thực an toàn
- **Xác thực**: Cùng một ứng dụng được triển khai lên dev/staging/prod
- **Kỹ năng**: Quản lý môi trường và triển khai bảo mật

#### Tuần 5-6: Chuyên môn về hạ tầng
- **Cột mốc**: Mẫu tùy chỉnh cho ứng dụng đa dịch vụ phức tạp
- **Xác thực**: Một thành viên khác trong nhóm đã triển khai mẫu có thể tái sử dụng
- **Kỹ năng**: Thành thạo Bicep và tự động hóa hạ tầng

#### Tuần 7-8: Triển khai AI nâng cao
- **Cột mốc**: Giải pháp AI đa tác tử sẵn sàng cho môi trường sản xuất
- **Xác thực**: Hệ thống xử lý được tải thực tế và có giám sát
- **Kỹ năng**: Điều phối đa tác tử và tối ưu hóa hiệu suất

#### Tuần 9-10: Sẵn sàng cho môi trường sản xuất
- **Cột mốc**: Triển khai cấp doanh nghiệp với đầy đủ yêu cầu tuân thủ
- **Xác thực**: Đạt yêu cầu đánh giá bảo mật và kiểm toán tối ưu hóa chi phí
- **Kỹ năng**: Quản trị, giám sát và tích hợp CI/CD

### Đánh giá và chứng nhận

#### Phương pháp xác thực kiến thức
1. **Triển khai thực tiễn**: Ứng dụng hoạt động cho từng chương
2. **Đánh giá mã**: Đánh giá chất lượng mẫu và cấu hình
3. **Giải quyết vấn đề**: Các tình huống khắc phục sự cố và giải pháp
4. **Hướng dẫn đồng học**: Giải thích các khái niệm cho những người học khác
5. **Đóng góp cho cộng đồng**: Chia sẻ mẫu hoặc cải tiến

#### Kết quả phát triển chuyên môn
- **Dự án hồ sơ năng lực**: Triển khai để học tập và bài tập về kiến trúc; để sẵn sàng cho môi trường sản xuất cần có quá trình triển khai và đánh giá riêng
- **Kỹ năng kỹ thuật**: Chuyên môn về AZD và triển khai AI theo tiêu chuẩn ngành
- **Khả năng giải quyết vấn đề**: Tự khắc phục sự cố và tối ưu hóa
- **Sự ghi nhận của cộng đồng**: Tham gia tích cực vào cộng đồng nhà phát triển Azure
- **Thăng tiến sự nghiệp**: Các kỹ năng có thể áp dụng trực tiếp vào những vai trò về đám mây và AI

#### Chỉ số thành công
- **Tỷ lệ triển khai thành công**: >95% số lần triển khai thành công
- **Thời gian khắc phục sự cố**: <30 phút cho các vấn đề thường gặp
- **Tối ưu hóa hiệu suất**: Những cải thiện có thể chứng minh về chi phí và hiệu suất
- **Đánh giá bảo mật**: Ghi lại các biện pháp kiểm soát và những thiếu sót còn lại so với yêu cầu của tổ chức bạn; hoàn thành khóa học không đồng nghĩa với việc được chứng nhận tuân thủ
- **Chuyển giao kiến thức**: Khả năng hướng dẫn các nhà phát triển khác

### Học tập liên tục và gắn kết với cộng đồng

#### Luôn cập nhật
- **Cập nhật Azure**: Theo dõi ghi chú phát hành Azure Developer CLI
- **Sự kiện cộng đồng**: Tham gia các sự kiện dành cho nhà phát triển Azure và AI
- **Tài liệu**: Đóng góp cho tài liệu và ví dụ của cộng đồng
- **Vòng phản hồi**: Gửi phản hồi về nội dung khóa học và các dịch vụ Azure

#### Phát triển sự nghiệp
- **Mạng lưới chuyên môn**: Kết nối với các chuyên gia Azure và AI
- **Cơ hội diễn thuyết**: Trình bày những điều đã học tại các hội nghị hoặc buổi gặp mặt
- **Đóng góp cho mã nguồn mở**: Đóng góp cho các mẫu và công cụ AZD
- **Cố vấn**: Hướng dẫn các nhà phát triển khác trên hành trình tìm hiểu AZD

---

**Điều hướng chương:**
- **📚 Trang chủ khóa học**: [AZD cho người mới bắt đầu](../README.md)
- **📖 Bắt đầu học**: [Chương 1: Nền tảng và bắt đầu nhanh](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Theo dõi tiến độ**: Theo dõi tiến trình của bạn trong hệ thống học tập toàn diện gồm 8 chương
- **🤝 Cộng đồng**: [Discord Azure](https://discord.gg/microsoft-azure) để được hỗ trợ và thảo luận

**Theo dõi tiến độ học tập**: Sử dụng hướng dẫn có cấu trúc này để thành thạo Azure Developer CLI thông qua quá trình học tập thực tiễn, tăng dần với các kết quả có thể đo lường và lợi ích cho sự phát triển chuyên môn.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->