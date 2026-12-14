# Triển khai mô hình AI bằng Azure Developer CLI

**Điều hướng chương:**
- **📚 Trang chủ khóa học**: [AZD cho người mới bắt đầu](../../README.md)
- **📖 Chương hiện tại**: Chương 2 - Phát triển ưu tiên AI
- **⬅️ Trước**: [Tác nhân AI](agents.md)
- **➡️ Tiếp**: [Phòng thực hành AI](ai-workshop-lab.md)
- **🚀 Chương tiếp theo**: [Chương 3: Cấu hình](../chapter-03-configuration/configuration.md)

Hướng dẫn này cung cấp chỉ dẫn toàn diện về cách triển khai mô hình AI bằng các mẫu AZD, bao gồm mọi thứ từ lựa chọn mô hình đến các phương thức triển khai trong môi trường production.

> **Rà soát bản phát hành (2026-11-04):** Các thay đổi CLI liên quan đã được rà soát dựa trên `azd` `1.37.2`; khả năng cung cấp mô hình, phiên bản và hạn mức vẫn phụ thuộc vào khu vực và gói đăng ký. `azd deploy --timeout <seconds>` kiểm soát khoảng thời gian triển khai dịch vụ, chứ không đảm bảo tác nhân được kích hoạt. Xem [ghi chú phát hành hiện tại và hướng dẫn di chuyển AI](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Cập nhật mô hình (2026-12-10):** Các ví dụ bên dưới sử dụng những mô hình GA đã được xác minh trong danh mục,
> không phải các phiên bản GPT-4.1 hiện được gắn nhãn `Legacy`. Kiểm tra vòng đời **và** SKU/và hạn mức trước
> mỗi lần triển khai; loại trừ các phiên bản cũ, không dùng nữa và đã ngừng phát hành. Để có một dự án không cần mật khẩu và client v1 hiện tại, hãy dùng
> mẫu trò chuyện cục bộ
> [mẫu trò chuyện cục bộ](../../examples/azure-openai-chat/README.md).

## Mục lục

- [Chiến lược lựa chọn mô hình](#model-selection-strategy)
- [Cấu hình AZD cho mô hình AI](#azd-configuration-for-ai-models)
- [Phương thức triển khai](#deployment-patterns)
- [Quản lý mô hình](#model-management)
- [Các cân nhắc cho môi trường production](#production-considerations)
- [Giám sát và khả năng quan sát](#monitoring-and-observability)

## Chiến lược lựa chọn mô hình

### Các mô hình Azure OpenAI trong Microsoft Foundry

Chọn mô hình phù hợp với trường hợp sử dụng của bạn:

Khai báo các lượt triển khai mô hình trong Bicep (bên dưới), chứ không phải trong các `services.*.config.AZURE_OPENAI_MODELS` cài đặt tùy ý. AZD không diễn giải cài đặt như vậy thành danh sách tài nguyên mô hình. Thuộc tính `project` trỏ đến mã nguồn ứng dụng, không phải `infra/` thư mục.

Các ví dụ sử dụng `gpt-5.4-mini` phiên bản **`2026-03-17`**, `gpt-6.1-sol` phiên bản
**`2026-09-29`**, và phiên bản embedding **`1`**. Chúng được liệt kê là
`GenerallyAvailable` ở East US 2 tại thời điểm rà soát. Xác nhận chính xác phiên bản mô hình
và SKU triển khai trong khu vực/và tài khoản của bạn trước khi cấp phát.

### Lập kế hoạch dung lượng mô hình

| Loại mô hình | Trường hợp sử dụng | Nhu cầu token minh họa | Các cân nhắc về chi phí |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Trò chuyện, Hỏi đáp | 10.000-50.000 TPM | Đánh giá chi phí và chất lượng theo khối lượng công việc của bạn |
| gpt-6.1-sol | Tác vụ phức tạp | 20.000-100.000 TPM | Đánh giá mức cải thiện chất lượng so với chi phí token |
| text-embedding-3-large | Tìm kiếm, RAG | 30.000-120.000 TPM | Tính cả lưu lượng nhập dữ liệu lẫn truy vấn |
| Whisper | Chuyển giọng nói thành văn bản | Lập kế hoạch dựa trên thời lượng âm thanh và giới hạn yêu cầu | Không áp dụng công thức dung lượng TPM của mô hình văn bản |

TPM nghĩa là số token mỗi phút. ARM `sku.capacity` sử dụng **đơn vị dành riêng cho/SKU mô hình**,
chứ không phải TPM thô. Không nên giả định một đơn vị luôn tương đương 1.000 TPM đối với một
mô hình suy luận hiện đại. Xác minh cả TPM trên mỗi đơn vị và RPM trên mỗi đơn vị dựa trên tài liệu về
[hạn mức](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Các khoảng này chỉ minh họa nhu cầu, không phải khuyến nghị về quy mô.

## Cấu hình AZD cho mô hình AI

### Cấu hình mẫu Bicep

Tạo các lượt triển khai mô hình thông qua mẫu Bicep:

```bicep
// infra/main.bicep
param openAiAccountName string
param location string = resourceGroup().location

@description('OpenAI model deployments')
param openAiModelDeployments array = [
  {
    name: 'gpt-5.4-mini'
    model: {
      format: 'OpenAI'
      name: 'gpt-5.4-mini'
      version: '2026-03-17'
    }
    sku: {
      name: 'GlobalStandard'
      capacity: 10
    }
  }
  {
    name: 'text-embedding-3-large'
    model: {
      format: 'OpenAI'
      name: 'text-embedding-3-large'
      version: '1'
    }
    sku: {
      name: 'Standard'
      capacity: 30
    }
  }
]

resource openAi 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: openAiAccountName
  location: location
  kind: 'OpenAI'
  properties: {
    customSubDomainName: openAiAccountName
    disableLocalAuth: true
    networkAcls: {
      defaultAction: 'Allow'
    }
    publicNetworkAccess: 'Enabled'
  }
  sku: {
    name: 'S0'
  }
}

@batchSize(1)
resource deployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = [for deployment in openAiModelDeployments: {
  parent: openAi
  name: deployment.name
  properties: {
    model: deployment.model
  }
  sku: deployment.sku
}]
```

Đây là ví dụ hạ tầng có phạm vi nhóm tài nguyên dành cho **môi trường phát triển**, chứ không phải mẫu ứng dụng AZD hoàn chỉnh. Tài khoản cho phép truy cập mạng công cộng và yêu cầu xác thực Entra ID/bằng RBAC (`Cognitive Services OpenAI User` đối với bên gọi). Môi trường production cần có private endpoint, DNS và kết nối ứng dụng như mô tả trong Chương 8. AZD cũng cần ánh xạ tham số cho mẫu chính/và tài nguyên lưu trữ ứng dụng; hãy dùng một mẫu hoạt động được để triển khai đầy đủ.

### Biến môi trường

Cấu hình môi trường ứng dụng của bạn:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Đây là các tên do ứng dụng định nghĩa; hãy nối chúng với cấu hình máy chủ của bạn. Endpoint Azure OpenAI v1 được health check bên dưới sử dụng không yêu cầu tham số truy vấn `api-version` ; các `AzureOpenAI` client cũ thì có, vì vậy hãy làm theo thế hệ API mà ứng dụng của bạn sử dụng.

## Phương thức triển khai

### Phương thức 1: Triển khai một khu vực

```yaml
# azure.yaml - Single region
services:
  ai-app:
    project: ./src
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
      AZURE_OPENAI_CHAT_DEPLOYMENT: gpt-5.4-mini
```

Phù hợp nhất cho:
- Phát triển và kiểm thử
- Ứng dụng phục vụ một thị trường
- Tối ưu hóa chi phí

### Phương thức 2: Triển khai nhiều khu vực

```bicep
// Illustrative fragment: extend the complete account declaration above.
// Each region must support the selected model/SKU and have quota.
param regions array = ['eastus2', 'westus2', 'francecentral']

resource openAiMultiRegion 'Microsoft.CognitiveServices/accounts@2023-05-01' = [for region in regions: {
  name: '${openAiAccountName}-${region}'
  location: region
  // ... configuration
}]
```

Các thuộc tính tài khoản bị lược bỏ/SKU phải được cung cấp; đoạn này không thể triển khai nguyên trạng. Triển khai mô hình trong từng tài khoản và tự triển khai riêng việc định tuyến/chuyển đổi dự phòng và kiểm soát vị trí lưu trú dữ liệu.

Phù hợp nhất cho:
- Ứng dụng toàn cầu
- Yêu cầu tính sẵn sàng cao
- Phân phối tải

### Phương thức 3: Triển khai kết hợp

Kết hợp các mô hình Microsoft Foundry với những dịch vụ AI khác:

Các đoạn sau giả định rằng tên và `location` được cung cấp bởi mẫu chứa chúng.

```bicep
// Hybrid AI services
resource cognitiveServices 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: cognitiveServicesName
  location: location
  kind: 'CognitiveServices'
  properties: {
    customSubDomainName: cognitiveServicesName
  }
  sku: {
    name: 'S0'
  }
}

resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: documentIntelligenceName
  location: location
  kind: 'FormRecognizer'
  properties: {
    customSubDomainName: documentIntelligenceName
  }
  sku: {
    name: 'S0'
  }
}
```

## Quản lý mô hình

### Kiểm soát phiên bản

Theo dõi phiên bản mô hình trong cấu hình ứng dụng hoặc IaC. JSON này là một ví dụ **do ứng dụng định nghĩa**, không phải lược đồ mô hình tích hợp sẵn của AZD; phải triển khai và hiện thực hóa rõ ràng phương án dự phòng:

```json
{
  "models": {
    "chat": {
      "name": "gpt-5.4-mini",
      "version": "2026-03-17",
      "fallback": "gpt-6.1-sol"
    },
    "embedding": {
      "name": "text-embedding-3-large",
      "version": "1"
    }
  }
}
```

### Cập nhật mô hình

Dùng hook AZD để kiểm tra tình trạng khả dụng chỉ đọc, sau đó cập nhật IaC và cấp phát:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Chạy `azd up` **bên ngoài** hook để áp dụng các thay đổi đối với hạ tầng mô hình và triển khai mã. Tuyệt đối không gọi `azd deploy` từ một `predeploy` hook: thao tác này sẽ kích hoạt lại chính hook đó theo cách đệ quy. `azd deploy --timeout 1800` kéo dài thời gian chờ triển khai ứng dụng; lệnh này không cập nhật tài nguyên Bicep.

### Kiểm thử/A/B

Tài nguyên minh họa bên dưới chọn tên lượt triển khai và dung lượng; tài nguyên này tạo **một** lượt triển khai, chứ không phải thử nghiệm A/B. Để thực hiện thử nghiệm thực tế, hãy cấp phát hai tài nguyên lượt triển khai riêng biệt, định tuyến một tỷ lệ yêu cầu có kiểm soát đến từng tài nguyên, rồi so sánh chất lượng, độ trễ và chi phí. Giả định rằng/được lấy từ ví dụ tài khoản: `openAi` từ ví dụ tài khoản:

```bicep
param enableABTesting bool = false

resource chatDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-5.4-mini-${enableABTesting ? 'v1' : 'prod'}'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-5.4-mini'
      version: '2026-03-17'
    }
  }
  sku: {
    name: 'GlobalStandard'
    capacity: enableABTesting ? 5 : 10
  }
}
```

## Các cân nhắc cho môi trường production

### Lập kế hoạch dung lượng

Tính dung lượng cần thiết dựa trên các kiểu sử dụng:

```python
# Capacity calculation example
import math
def calculate_required_capacity(
    requests_per_minute: int,
    avg_prompt_tokens: int,
    avg_completion_tokens: int,
    safety_margin: float = 0.2
) -> int:
    """Calculate required TPM capacity."""
    total_tokens_per_request = avg_prompt_tokens + avg_completion_tokens
    total_tpm = requests_per_minute * total_tokens_per_request
    return math.ceil(total_tpm * (1 + safety_margin))

# Example usage
required_capacity = calculate_required_capacity(
    requests_per_minute=10,
    avg_prompt_tokens=500,
    avg_completion_tokens=200,
    safety_margin=0.3
)
print(f"Required capacity: {required_capacity} TPM")
```

Đầu ra dự kiến: `Required capacity: 9100 TPM`. Chia cho/SKU mô hình
TPM trên mỗi đơn vị được ghi nhận, làm tròn lên và xác minh RPM cùng ước tính giới hạn tốc độ của dịch vụ,
bao gồm cả ngân sách đầu ra được yêu cầu. Ước tính này không đảm bảo sẽ không bị giới hạn lưu lượng.

### Cấu hình tự động điều chỉnh quy mô

Cấu hình tự động điều chỉnh quy mô cho Container Apps:

**Tài nguyên một phần:** hợp nhất các `template.scale` cài đặt này vào Container App hoàn chỉnh có vị trí, môi trường được quản lý, ảnh container, tài nguyên và ingress. Tăng số bản sao không làm tăng hạn mức mô hình.

```bicep
resource containerApp 'Microsoft.App/containerApps@2024-03-01' = {
  name: containerAppName
  properties: {
    template: {
      scale: {
        minReplicas: 1
        maxReplicas: 10
        rules: [
          {
            name: 'http-rule'
            http: {
              metadata: {
                concurrentRequests: '10'
              }
            }
          }
          {
            name: 'cpu-rule'
            custom: {
              type: 'cpu'
              metadata: {
                type: 'Utilization'
                value: '70'
              }
            }
          }
        ]
      }
    }
  }
}
```

### Tối ưu hóa chi phí

Triển khai các biện pháp kiểm soát chi phí:

**Tài nguyên ngân sách minh họa:** xác định `budgetStartDate` là ngày đầu tiên của tháng hiện tại theo UTC (ví dụ `2026-11-01T00:00:00Z` trong lần rà soát này), và thay địa chỉ liên hệ. Ngày bắt đầu phải đáp ứng các giới hạn ngày hiện hành của dịch vụ. Ngân sách gửi cảnh báo dựa trên dữ liệu thanh toán bị trễ; chúng không ngăn chi tiêu.

```bicep
param budgetStartDate string

@description('Enable cost management alerts')
param enableCostAlerts bool = true

resource budgetAlert 'Microsoft.Consumption/budgets@2024-08-01' = if (enableCostAlerts) {
  name: 'ai-budget-alert'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 1000
    category: 'Cost'
    notifications: {
      Actual_GreaterThan_80_Percent: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'admin@yourcompany.com'
        ]
      }
    }
  }
}
```

## Giám sát và khả năng quan sát

### Tích hợp Application Insights

Cấu hình giám sát cho khối lượng công việc AI:

```bicep
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
  }
}

```

Đoạn tài nguyên giả định có `applicationInsightsName`, `location`và một `logAnalyticsWorkspace`. Đoạn này cấp phát tài nguyên giám sát, nhưng không thiết lập đo lường cho ứng dụng hoặc tạo chỉ số tùy chỉnh.

### Chỉ số tùy chỉnh

Theo dõi các chỉ số dành riêng cho AI:

Sử dụng bản phân phối [Azure Monitor OpenTelemetry được hỗ trợ](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), không dùng `applicationinsights` Python SDK cũ. Cài đặt `azure-monitor-opentelemetry`, cấu hình `APPLICATIONINSIGHTS_CONNECTION_STRING`, rồi khởi tạo một lần khi khởi động:

```python
from azure.monitor.opentelemetry import configure_azure_monitor
from opentelemetry import trace

configure_azure_monitor()
tracer = trace.get_tracer(__name__)

def record_request(model: str, tokens: int, latency_ms: int, success: bool):
    with tracer.start_as_current_span("AI_Model_Request") as span:
        span.set_attribute("ai.model", model)
        span.set_attribute("ai.tokens", tokens)
        span.set_attribute("ai.latency_ms", latency_ms)
        span.set_attribute("ai.success", success)
```

Đây là ví dụ minh họa việc phát thuộc tính, không phải đo lường thực tế các lệnh gọi mô hình. Bọc yêu cầu thực trong một span để đo thời lượng; kiểm tra `dependencies`/`traces` trong Application Insights. Không gửi lời nhắc, phản hồi, khóa hoặc thông báo ngoại lệ thô có chứa dữ liệu nhạy cảm.

### Kiểm tra tình trạng

Triển khai giám sát tình trạng dịch vụ AI:

Cài đặt `fastapi`, `uvicorn`, `httpx`, và `azure-identity`. Đặt endpoint/theo các biến triển khai ở trên và cấp quyền cho bên gọi `Cognitive Services OpenAI User`. Phép kiểm tra **mức sẵn sàng** này sử dụng data plane Azure OpenAI v1 cùng Entra ID; nó thực hiện một lệnh gọi mô hình có tính phí. Chạy bằng `uvicorn health:app` sau khi lưu thành `health.py`. Dùng một kiểm tra liveness nhẹ riêng, giới hạn tần suất/và lưu vào bộ nhớ đệm kết quả kiểm tra readiness; không công khai route này nếu chưa có biện pháp kiểm soát truy cập.

```python
# health.py
import os
from fastapi import FastAPI, HTTPException
import httpx
from azure.identity.aio import DefaultAzureCredential

app = FastAPI()

@app.get("/health/ai-models")
async def check_ai_models():
    """Check AI model availability."""
    try:
        async with DefaultAzureCredential() as credential:
            token = await credential.get_token("https://ai.azure.com/.default")
        endpoint = os.environ["AZURE_OPENAI_ENDPOINT"].rstrip("/")
        async with httpx.AsyncClient(timeout=20.0) as client:
            response = await client.post(
                f"{endpoint}/openai/v1/chat/completions",
                headers={"Authorization": f"Bearer {token.token}"},
                json={
                    "model": os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"],
                    "messages": [{"role": "user", "content": "Reply OK."}],
                    "max_completion_tokens": 4096,
                },
            )
        response.raise_for_status()
        body = response.json()
        choices = body.get("choices", [])
        if not choices or choices[0].get("finish_reason") != "stop" or not choices[0].get("message", {}).get("content"):
            raise RuntimeError("Model did not complete a text response")
        return {"status": "healthy"}
    except Exception:
        # Record sanitized internal diagnostics, not service responses/tokens.
        raise HTTPException(status_code=503, detail="AI readiness check failed") from None
```

Kết quả dự kiến: `GET /health/ai-models` trả về `200 {"status":"healthy"}` khi lượt triển khai trò chuyện được cấu hình có thể sử dụng, hoặc `503` mà không tiết lộ chi tiết từ hệ thống phía sau. Liệt kê các lượt triển khai là thao tác trên management plane, không phải phép kiểm tra tình trạng hợp lệ trên data plane.

## Các bước tiếp theo

1. **Xem [Hướng dẫn tích hợp Microsoft Foundry](microsoft-foundry-integration.md)** để biết các phương thức tích hợp dịch vụ
2. **Hoàn thành [Phòng thực hành AI](ai-workshop-lab.md)** để có trải nghiệm thực hành
3. **Triển khai [Các thực tiễn AI cho môi trường production](../chapter-08-production/production-ai-practices.md)** cho các lượt triển khai doanh nghiệp
4. **Khám phá [Hướng dẫn khắc phục sự cố AI](../chapter-07-troubleshooting/ai-troubleshooting.md)** để tìm hiểu các vấn đề thường gặp

## Tài nguyên

- [Tình trạng khả dụng của mô hình Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Tài liệu Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Tự động điều chỉnh quy mô Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Tối ưu hóa chi phí mô hình AI](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Điều hướng chương:**
- **📚 Trang chủ khóa học**: [AZD cho người mới bắt đầu](../../README.md)
- **📖 Chương hiện tại**: Chương 2 - Phát triển ưu tiên AI
- **⬅️ Trước**: [Tác nhân AI](agents.md)
- **➡️ Tiếp**: [Phòng thực hành AI](ai-workshop-lab.md)
- **🚀 Chương tiếp theo**: [Chương 3: Cấu hình](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->