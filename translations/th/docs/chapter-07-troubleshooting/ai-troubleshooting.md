# คู่มือแก้ไขปัญหาเฉพาะด้าน AI

**การนำทางบท:**
- **📚 หน้าหลักหลักสูตร**: [AZD สำหรับผู้เริ่มต้น](../../README.md)
- **📖 บทปัจจุบัน**: บทที่ 7 - การแก้ไขปัญหาและการดีบัก
- **⬅️ ก่อนหน้า**: [คู่มือการดีบัก](debugging.md)
- **➡️ บทถัดไป**: [บทที่ 8: รูปแบบสำหรับการใช้งานจริงและองค์กร](../chapter-08-production/production-ai-practices.md)
- **🤖 ที่เกี่ยวข้อง**: [บทที่ 2: การพัฒนาโดยให้ AI เป็นอันดับแรก](../chapter-02-ai-development/microsoft-foundry-integration.md)

คู่มือแก้ไขปัญหาฉบับครอบคลุมนี้กล่าวถึงปัญหาที่พบบ่อยเมื่อปรับใช้โซลูชัน AI ด้วย AZD พร้อมแนวทางแก้ไขและเทคนิคการดีบักที่เฉพาะเจาะจงสำหรับบริการ Azure AI

> **ขอบเขต:** คำสั่งใช้ชื่อตัวอย่างของทรัพยากร โปรดแทนที่และเลือกการสมัครใช้งานที่ถูกต้อง บล็อก Bicep เป็นส่วนย่อยที่ต้องผสานเข้ากับเทมเพลตที่มีอยู่ ไม่ใช่การปรับใช้แบบสแตนด์อโลน ข้อมูลโค้ด Python ต้องใช้ SDK และการกำหนดค่าแอปพลิเคชันตามที่ระบุ การตรวจทานนี้ไม่ได้ดำเนินการปรับใช้ Azure จริง

## สารบัญ

- [ปัญหาเกี่ยวกับบริการ Microsoft Foundry Models](#microsoft-foundry-models-service-issues)
- [ปัญหาเกี่ยวกับ Azure AI Search](#azure-ai-search-problems)
- [ปัญหาการปรับใช้ Container Apps](#container-apps-deployment-issues)
- [ข้อผิดพลาดด้านการตรวจสอบสิทธิ์และสิทธิ์](#authentication-and-permission-errors)
- [การปรับใช้โมเดลล้มเหลว](#model-deployment-failures)
- [ปัญหาด้านประสิทธิภาพและการปรับขนาด](#performance-and-scaling-issues)
- [การจัดการค่าใช้จ่ายและโควตา](#cost-and-quota-management)
- [เครื่องมือและเทคนิคการดีบัก](#debugging-tools-and-techniques)

## ปัญหาเกี่ยวกับบริการ Microsoft Foundry Models

### ปัญหา: บริการ OpenAI ไม่พร้อมใช้งานในภูมิภาค

**อาการ:**
```
Error: The requested resource type is not available in the location 'westus'
```

**สาเหตุ:**
- Microsoft Foundry Models ไม่มีให้บริการในภูมิภาคที่เลือก
- โควตาในภูมิภาคที่ต้องการหมดแล้ว
- ข้อจำกัดด้านความจุของภูมิภาค

**วิธีแก้ไข:**

1. **ตรวจสอบความพร้อมใช้งานในภูมิภาค:**
```bash
# Inspect model/deployment-type offerings in a candidate region
az cognitiveservices model list --location eastus2 --output json
# Availability in the catalog does not guarantee quota or physical capacity.
```

2. **อัปเดตการกำหนดค่า AZD:**
```bash
# For a new environment: choose a supported region with available quota
azd env set AZURE_LOCATION eastus2
# Templates with a separate model-location parameter must wire that value
# through infra/main.parameters.json as documented by the template.
```

3. **ใช้ภูมิภาคอื่น:**
```bicep
// infra/main.bicep - Explicit location selection, NOT automatic fallback
@allowed([
  'eastus2'
  'francecentral'
  'canadaeast'
  'swedencentral'
])
param openAiLocation string = 'eastus2'
```

### ปัญหา: โควตาการปรับใช้โมเดลเกินขีดจำกัด

**อาการ:**
```
Error: Deployment failed due to insufficient quota
```

**วิธีแก้ไข:**

1. **ตรวจสอบโควตาปัจจุบัน:**
```bash
# Check quota usage
az cognitiveservices usage list \
  --location eastus2 --output table
```

2. **ขอเพิ่มโควตา:**
ใช้ขั้นตอนการจัดการโควตาในพอร์ทัล Foundry สำหรับการสมัครใช้งาน ภูมิภาค โมเดล และชนิดการปรับใช้ที่ได้รับผลกระทบ ดู[คำแนะนำเกี่ยวกับโควตาอย่างเป็นทางการ](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota) การขอโควตา VM ไม่ได้เพิ่มโควตาโมเดล

3. **ปรับความจุของโมเดลให้เหมาะสม:**
```bicep
// Reduce initial capacity
resource deployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi // Existing account resource declared in your template
  name: 'chat-model'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'GlobalStandard' // Verify this model/version/type in the target region
    capacity: 1  // Capacity units are model/deployment-type specific
  }
}
```

### ปัญหา: เวอร์ชัน API ไม่ถูกต้อง

**อาการ:**
```
Error: The API version '2023-05-15' is not available for OpenAI
```

**วิธีแก้ไข:**

1. **ใช้เวอร์ชัน API ที่รองรับ:**
```python
# Stable dated Azure OpenAI data-plane API, where supported by your feature
AZURE_OPENAI_API_VERSION = "2024-10-21"
```

2. **ตรวจสอบความเข้ากันได้ของเวอร์ชัน API:**
ตรวจสอบ[ข้อมูลอ้างอิงวงจรการใช้งาน Azure OpenAI API](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle) เวอร์ชัน API ของผู้ให้บริการทรัพยากร ARM **ไม่ได้**แสดงรายการเวอร์ชัน API สำหรับ inference/data plane ไคลเอ็นต์ v1 รุ่นใหม่ใช้ `/openai/v1/` โดยไม่มี `api-version` ที่ระบุวันที่ อย่าผสมการกำหนดค่าไคลเอ็นต์ทั้งสองแบบเข้าด้วยกัน

## ปัญหาเกี่ยวกับ Azure AI Search

### ปัญหา: ระดับราคาของบริการ Search ไม่เพียงพอ

**อาการ:**
```
Error: Semantic search requires Basic tier or higher
```

**วิธีแก้ไข:**

1. **ใช้ระดับราคาที่รองรับ:**

Semantic ranker ต้องใช้ Basic ขึ้นไป การย้ายจาก Free/Basic ไปยังระดับอื่นอาจต้องสร้างบริการ search ใหม่และสร้างดัชนีใหม่ การแก้ไข SKU ไม่ได้รับประกันว่าจะอัปเกรดได้โดยไม่ต้องสร้างใหม่
```bicep
// infra/main.bicep - Use Basic tier
resource searchService 'Microsoft.Search/searchServices@2023-11-01' = {
  name: searchServiceName
  location: location
  location: location
  sku: {
    name: 'basic'  // Minimum for semantic search
  }
  properties: {
    replicaCount: 1
    partitionCount: 1
    hostingMode: 'default'
    semanticSearch: 'standard'
  }
}
```

2. **ปิดใช้ Semantic Search (สำหรับการพัฒนา):**
```bicep
// For development environments
resource searchService 'Microsoft.Search/searchServices@2023-11-01' = {
  name: searchServiceName
  sku: {
    name: 'free'
  }
  properties: {
    semanticSearch: 'disabled'
  }
}
```

### ปัญหา: สร้างดัชนีไม่สำเร็จ

**อาการ:**
```
Error: Cannot create index, insufficient permissions
```

**วิธีแก้ไข:**

1. **ตรวจสอบคีย์ของบริการ Search:**
```bash
# Get search service admin key
az search admin-key show \
  --service-name YOUR_SEARCH_SERVICE \
  --resource-group YOUR_RG
```

2. **ตรวจสอบสคีมาดัชนี:**
```python
# Validate index schema
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import SearchIndex

def validate_index_schema(index_definition):
    """Validate index schema before creation."""
    # These are this application's requirements, not universal Search fields.
    required_fields = ['id', 'content']
    field_names = [field.name for field in index_definition.fields]
    
    for required in required_fields:
        if required not in field_names:
            raise ValueError(f"Missing required field: {required}")
```

3. **ใช้ข้อมูลระบุตัวตนที่มีการจัดการ:**
```bicep
// Grant index-definition management permissions to the managed identity.
// Search Index Data Contributor manages documents, not index definitions.
resource searchContributor 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: searchService
  name: guid(searchService.id, containerApp.id, 'Search Service Contributor')
  properties: {
    principalId: containerApp.identity.principalId
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '7ca78c08-252a-4471-8644-bb5ff32d4ba0')
    principalType: 'ServicePrincipal'
  }
}
```

## ปัญหาการปรับใช้ Container Apps

### ปัญหา: การสร้างคอนเทนเนอร์ล้มเหลว

**อาการ:**
```
Error: Failed to build container image
```

**วิธีแก้ไข:**

1. **ตรวจสอบไวยากรณ์ Dockerfile:**
```dockerfile
# Dockerfile - Python AI app example
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

2. **ตรวจสอบความถูกต้องของการขึ้นต่อกัน:**
```txt
# Dependency names for these snippets. Resolve supported versions in your
# project's environment, test together, then commit a lock/pinned requirements file.
fastapi
uvicorn
openai
azure-identity
azure-keyvault-secrets
azure-search-documents
azure-cosmos
```

3. **เพิ่มการตรวจสอบสถานะ:**
```python
# main.py - Add health check endpoint
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

### ปัญหา: แอปคอนเทนเนอร์เริ่มต้นไม่สำเร็จ

**อาการ:**
```
Error: Container failed to start within timeout period
```

**วิธีแก้ไข:**

1. **เพิ่มระยะหมดเวลาการเริ่มต้น:**
```bicep
resource containerApp 'Microsoft.App/containerApps@2024-03-01' = {
  properties: {
    template: {
      containers: [
        {
          name: 'main'
          image: containerImage
          resources: {
            cpu: json('0.5')
            memory: '1Gi'
          }
          probes: [
            {
              type: 'Startup'
              httpGet: {
                path: '/health'
                port: 8000
              }
              initialDelaySeconds: 30
              periodSeconds: 10
              timeoutSeconds: 5
              failureThreshold: 10  // Allow more time for AI models to load
            }
          ]
        }
      ]
    }
  }
}
```

2. **ปรับการโหลดโมเดลให้เหมาะสม:**
```python
# Lazy load models to reduce startup time
# Illustrative skeleton: implement _initialize_client and synchronize concurrent
# initialization before using this pattern in an application.
import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI

class ModelManager:
    def __init__(self):
        self._client = None
        
    async def get_client(self):
        if self._client is None:
            self._client = await self._initialize_client()
        return self._client
        
    async def _initialize_client(self):
        # Initialize AI client here
        pass

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    app.state.model_manager = ModelManager()
    yield
    # Shutdown
    pass

app = FastAPI(lifespan=lifespan)
```

## ข้อผิดพลาดด้านการตรวจสอบสิทธิ์และสิทธิ์

### ปัญหา: ปฏิเสธสิทธิ์ของข้อมูลระบุตัวตนที่มีการจัดการ

**อาการ:**
```
Error: Authentication failed for Microsoft Foundry Models Service
```

**วิธีแก้ไข:**

1. **ตรวจสอบการกำหนดบทบาท:**
```bash
# Check current role assignments
az role assignment list \
  --assignee YOUR_MANAGED_IDENTITY_ID \
  --scope /subscriptions/YOUR_SUBSCRIPTION/resourceGroups/YOUR_RG
```

2. **กำหนดบทบาทที่จำเป็น:**
```bicep
// Required role assignments for AI services
var cognitiveServicesOpenAIUserRole = subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
var searchIndexDataContributorRole = subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8ebe5a00-799e-43f5-93ac-243d3dce84a7')

resource openAiRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAi
  name: guid(openAi.id, containerApp.id, cognitiveServicesOpenAIUserRole)
  properties: {
    principalId: containerApp.identity.principalId
    roleDefinitionId: cognitiveServicesOpenAIUserRole
    principalType: 'ServicePrincipal'
  }
}
```

3. **ทดสอบการตรวจสอบสิทธิ์:**
```python
# Test managed identity authentication
from azure.identity import DefaultAzureCredential
from azure.core.exceptions import ClientAuthenticationError

def test_authentication():
    try:
        with DefaultAzureCredential() as credential:
            token = credential.get_token("https://cognitiveservices.azure.com/.default")
            print(f"Token acquired; expires at Unix time {token.expires_on}")
    except ClientAuthenticationError as e:
        print(f"Authentication failed: {e}")

test_authentication()
```

การรับโทเค็นสำเร็จเป็นการพิสูจน์ว่าการตรวจสอบสิทธิ์ผ่าน ไม่ได้พิสูจน์ว่ามีสิทธิ์เรียกใช้โมเดล ให้ทดสอบการดำเนินการที่ต้องการแยกต่างหาก ในเครื่อง `DefaultAzureCredential` อาจใช้ข้อมูลประจำตัวของนักพัฒนา แต่ใน Azure ให้ตรวจสอบว่าเลือกข้อมูลระบุตัวตนที่มีการจัดการที่ต้องการแล้ว

### ปัญหา: ปฏิเสธการเข้าถึง Key Vault

**อาการ:**
```
Error: The user, group or application does not have secrets get permission
```

**วิธีแก้ไข:**

1. **ให้สิทธิ์เข้าถึง Key Vault:**

ใช้ส่วนย่อยของนโยบายการเข้าถึงต่อไปนี้เฉพาะกับ vault ที่มี `enableRbacAuthorization: false` สำหรับ vault ที่เปิดใช้ RBAC ให้ใช้ตัวเลือก 2 การเพิ่มนโยบายการเข้าถึงไม่ได้ให้สิทธิ์เข้าถึง data plane ในโหมด RBAC
```bicep
resource keyVaultAccessPolicy 'Microsoft.KeyVault/vaults/accessPolicies@2023-07-01' = {
  parent: keyVault
  name: 'add'
  properties: {
    accessPolicies: [
      {
        tenantId: subscription().tenantId
        objectId: containerApp.identity.principalId
        permissions: {
          secrets: ['get', 'list']
        }
      }
    ]
  }
}
```

2. **ใช้ RBAC แทนนโยบายการเข้าถึง:**

vault ต้องมี `enableRbacAuthorization: true` การเปลี่ยนรูปแบบสิทธิ์ต้องมีการวางแผนย้ายสิทธิ์การเข้าถึงที่มีอยู่
```bicep
resource keyVaultSecretsUserRole 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: keyVault
  name: guid(keyVault.id, containerApp.id, 'Key Vault Secrets User')
  properties: {
    principalId: containerApp.identity.principalId
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '4633458b-17de-408a-b874-0445c86b69e6')
    principalType: 'ServicePrincipal'
  }
}
```

## การปรับใช้โมเดลล้มเหลว

### ปัญหา: ไม่มีเวอร์ชันโมเดลที่ต้องการ

**อาการ:**
```
Error: Model version 'gpt-4-32k' is not available
```

**วิธีแก้ไข:**

1. **ตรวจสอบโมเดลที่พร้อมใช้งาน:**
```bash
# List available models
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE \
  --resource-group YOUR_RG \
  --query "[].{name:name, version:version}" \
  --output table
```

2. **เลือกโมเดลที่พร้อมใช้งานอย่างชัดเจน:**
```bicep
// Example model selection; verify version and deployment type in the catalog.
@description('Primary model configuration')
param primaryModel object = {
  name: 'gpt-4.1-mini'
  version: '2025-04-14'
}

// Bicep does not catch provisioning failures and retry a fallback model.
resource primaryDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'chat-model'
  properties: {
    model: {
      format: 'OpenAI'
      name: primaryModel.name
      version: primaryModel.version
    }
  }
  sku: {
    name: 'GlobalStandard'
    capacity: 10
  }
}
```

3. **ตรวจสอบความถูกต้องของโมเดลก่อนปรับใช้:**
```bash
# Management-plane catalog for the actual account
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE --resource-group YOUR_RG --output json
# Inspect model/version and supported SKUs; check regional quota separately.
```

## ปัญหาด้านประสิทธิภาพและการปรับขนาด

### ปัญหา: การตอบสนองมีความหน่วงสูง

**อาการ:**
- เวลาตอบสนอง > 30 วินาที
- ข้อผิดพลาดเกี่ยวกับการหมดเวลา
- ประสบการณ์ผู้ใช้ไม่ดี

**วิธีแก้ไข:**

1. **กำหนดเวลาหมดเวลาของคำขอ:**
```python
# Configure proper timeouts
import httpx

client = httpx.AsyncClient(
    timeout=httpx.Timeout(
        connect=5.0,
        read=30.0,
        write=10.0,
        pool=10.0
    )
)
```

2. **เพิ่มแคชการตอบสนอง:**
```python
# Redis cache for responses
import redis.asyncio as redis
import json

class ResponseCache:
    def __init__(self, redis_url: str):
        self.redis = redis.from_url(redis_url)
        
    async def get_cached_response(self, query_hash: str) -> str | None:
        """Get cached response if available."""
        cached = await self.redis.get(f"ai_response:{query_hash}")
        return cached.decode() if cached else None
        
    async def cache_response(self, query_hash: str, response: str, ttl: int = 3600):
        """Cache AI response with TTL."""
        await self.redis.setex(f"ai_response:{query_hash}", ttl, response)
```

3. **กำหนดค่าการปรับขนาดอัตโนมัติ:**
```bicep
resource containerApp 'Microsoft.App/containerApps@2024-03-01' = {
  properties: {
    template: {
      scale: {
        minReplicas: 2
        maxReplicas: 20
        rules: [
          {
            name: 'http-requests'
            http: {
              metadata: {
                concurrentRequests: '5'  // Scale aggressively for AI workloads
              }
            }
          }
          {
            name: 'cpu-utilization'
            custom: {
              type: 'cpu'
              metadata: {
                type: 'Utilization'
                value: '60'  // Lower threshold for AI apps
              }
            }
          }
        ]
      }
    }
  }
}
```

### ปัญหา: หน่วยความจำไม่เพียงพอ

**อาการ:**
```
Error: Container killed due to memory limit exceeded
```

**วิธีแก้ไข:**

1. **เพิ่มการจัดสรรหน่วยความจำ:**
```bicep
resource containerApp 'Microsoft.App/containerApps@2024-03-01' = {
  properties: {
    template: {
      containers: [
        {
          name: 'main'
          resources: {
            cpu: json('1.0')
            memory: '2Gi'  // Increase for AI workloads
          }
        }
      ]
    }
  }
}
```

2. **ปรับการใช้หน่วยความจำให้เหมาะสม:**
```python
# Memory-efficient model handling
import gc
import psutil

class MemoryOptimizedAI:
    def __init__(self):
        self.max_memory_percent = 80
        
    async def _process_ai_request(self, request):
        raise NotImplementedError("Supply the application's AI operation")

    async def process_request(self, request):
        """Process request with memory monitoring."""
        # Check memory usage before processing
        memory_percent = psutil.virtual_memory().percent
        if memory_percent > self.max_memory_percent:
            gc.collect()  # Force garbage collection
            
        result = await self._process_ai_request(request)
        
        # Clean up after processing
        gc.collect()
        return result
```

## การจัดการค่าใช้จ่ายและโควตา

### ปัญหา: ค่าใช้จ่ายสูงเกินคาด

**อาการ:**
- ใบเรียกเก็บเงิน Azure สูงกว่าที่คาด
- การใช้โทเค็นเกินกว่าที่ประเมินไว้
- มีการเรียกใช้การแจ้งเตือนงบประมาณ

**วิธีแก้ไข:**

1. **ใช้การควบคุมค่าใช้จ่าย:**
```python
# Token usage tracking
class TokenTracker:
    def __init__(self, monthly_limit: int = 100000):
        self.monthly_limit = monthly_limit
        self.current_usage = 0
        
    async def track_usage(self, prompt_tokens: int, completion_tokens: int):
        """Track token usage with limits."""
        total_tokens = prompt_tokens + completion_tokens
        self.current_usage += total_tokens
        
        if self.current_usage > self.monthly_limit:
            raise Exception("Monthly token limit exceeded")
            
        return total_tokens
```

ตัวนับในหน่วยความจำนี้เป็นเพียงตัวอย่างประกอบ ไม่ใช่การควบคุมค่าใช้จ่ายรายเดือน โดยจะเริ่มนับใหม่เมื่อรีสตาร์ต ไม่ใช้ร่วมกันระหว่างเรพลิกา และตรวจสอบการใช้งานหลังจากเรียกใช้แล้วเท่านั้น การกำหนดขีดจำกัดจริงต้องมีการบันทึกบัญชีแบบถาวร การจองที่รองรับการทำงานพร้อมกันก่อนส่งคำขอ และนโยบายรีเซ็ตรายเดือน เมตริกหน่วยความจำของคอนเทนเนอร์ต้องคำนึงถึงขีดจำกัด cgroup ด้วย `psutil.virtual_memory()` ไม่ใช่วิธีวัดขีดจำกัดคอนเทนเนอร์ที่เชื่อถือได้ และการเก็บคืนหน่วยความจำไม่สามารถบังคับใช้ขีดจำกัดหน่วยความจำได้

2. **ตั้งค่าการแจ้งเตือนค่าใช้จ่าย:**
```bicep
resource budgetAlert 'Microsoft.Consumption/budgets@2023-05-01' = {
  name: 'ai-workload-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate // Parameter: first day of a supported budget period
      endDate: budgetEndDate     // Parameter: a future date
    }
    timeGrain: 'Monthly'
    amount: 500  // Notification threshold in the subscription's billing currency
    category: 'Cost'
    notifications: {
      Actual_GreaterThan_80_Percent: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        thresholdType: 'Actual'
        contactEmails: ['admin@company.com']
        contactRoles: ['Owner']
      }
    }
  }
}
```

ประกาศ `budgetStartDate` และ `budgetEndDate` ในเทมเพลตของคุณ งบประมาณจะแจ้งเตือน แต่ไม่ได้หยุดทรัพยากรหรือกำหนดเพดานค่าใช้จ่ายแบบตายตัว

3. **ปรับการเลือกโมเดลให้เหมาะสม:**
```python
# Cost-aware model selection
MODEL_COST_TIERS = {
  'gpt-4.1-mini': 'low',
  'gpt-4.1': 'high'
}

def select_model_by_cost(complexity: str, budget_remaining: float) -> str:
    """Select model based on complexity and budget."""
    if complexity == 'simple' or budget_remaining < 10:
        return 'gpt-4.1-mini'
    else:
        return 'gpt-4.1'
```

## เครื่องมือและเทคนิคการดีบัก

### คำสั่งดีบัก AZD

```bash
# Enable verbose logging
azd up --debug

# Check deployment status
azd show

# View application logs (opens monitoring dashboard)
azd monitor --logs

# View live metrics
azd monitor --live

# Check environment variables
azd env get-values
```

### คำสั่งส่วนขยาย AZD AI สำหรับการวินิจฉัย

หากคุณปรับใช้เอเจนต์โดยใช้ `azd ai agent init` จะมีเครื่องมือเพิ่มเติมเหล่านี้ให้ใช้งาน:

```bash
# Install the GA Foundry bundle (requires azd >= 1.37.0)
azd ext install microsoft.foundry

# Check project storage permissions and agent configuration
azd ai agent doctor

# Inspect the deployed endpoint
azd ai agent endpoint show

# Stream hosted-agent logs
azd ai agent monitor --follow

# Use the MCP server to let AI tools query project state
azd mcp start

# Generate infrastructure files for review and audit
azd infra generate
```

> **เคล็ดลับ:** ใช้ `azd infra generate` เพื่อเขียน IaC ลงดิสก์ เพื่อให้คุณตรวจสอบทรัพยากรที่ได้รับการจัดเตรียมไว้ได้อย่างละเอียด ซึ่งมีประโยชน์อย่างยิ่งเมื่อแก้ไขปัญหาการกำหนดค่าทรัพยากร ดูรายละเอียดทั้งหมดได้ที่[ข้อมูลอ้างอิง AZD AI CLI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions)

**การวินิจฉัยเวิร์กโฟลว์ GA (2026-11-09):** ตรวจสอบว่า `azd version` เป็นเวอร์ชัน 1.37.0 ขึ้นไป และตรวจสอบ `azd ext list --installed` อัปเดต CLI หลักก่อนด้วย `azd update` หรือตัวติดตั้ง จากนั้นอัปเดตบันเดิลด้วย `azd ext upgrade microsoft.foundry` หากพบปัญหาในเครื่อง ให้ตรวจสอบ uv เวอร์ชันปัจจุบัน, Python 3.13+ สำหรับตัวอย่างพื้นฐาน, `PYTHONNOUSERSITE: "1"` ในการกำหนดค่าบริการ และข้อมูลประจำตัว Azure ที่ใช้โดย `DefaultAzureCredential` เปิด `azd ai agent run` ค้างไว้ขณะเรียกใช้ `--local` จากเทอร์มินัลที่สองในไดเรกทอรีโครงการ

การจัดเตรียมทรัพยากรสำเร็จไม่ได้พิสูจน์ว่านักพัฒนามีสิทธิ์เข้าถึง data plane โปรดตรวจสอบคำเตือน RBAC และ[เมทริกซ์สิทธิ์ของเอเจนต์ที่โฮสต์](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions) การหมดเวลาไม่ได้ยืนยันว่าการปรับใช้ล้มเหลว ให้ตรวจสอบเวอร์ชันที่พยายามใช้และบันทึกก่อนลองอีกครั้ง เอเจนต์รุ่นก่อนหน้า beta.23 ปรับปรุงคำเตือนเหล่านี้และผลลัพธ์ A2A โดยระบุการแก้ไขในอดีตดังกล่าวไว้ใน[บันทึกประจำรุ่น](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes) ซึ่งไม่ได้หมายความว่าต้องติดตั้งรุ่นเบต้านั้น

หากไม่มี `azd ai eval` ให้ติดตั้ง `azure.ai.evaluations` แยกต่างหาก เนื่องจากบันเดิล GA ไม่มีส่วนนี้ หากคำสั่งประเมินเอเจนต์ในบทช่วยสอนรุ่นเก่าแสดงเพียงคำแนะนำการย้ายระบบ ให้ใช้เวิร์กโฟลว์ `azd ai eval` แยกต่างหาก `--config` ของ Optimization ไม่รองรับไฟล์ประเมินแบบเก่าอีกต่อไป ดู[การย้ายระบบการประเมิน](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) และ[การย้ายระบบ Optimization](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration)

### การดีบักแอปพลิเคชัน

1. **การบันทึกข้อมูลแบบมีโครงสร้าง:**
```python
import logging
import json

# Configure structured logging for AI applications
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

def log_ai_request(model: str, tokens: int, latency: float, success: bool):
    """Log AI request details."""
    logger.info(json.dumps({
        'event': 'ai_request',
        'model': model,
        'tokens': tokens,
        'latency_ms': latency,
        'success': success
    }))
```

2. **ปลายทางตรวจสอบสถานะ:**
```python
# Integration fragment: add to an existing FastAPI app, protect this diagnostic
# endpoint, and configure AZURE_SEARCH_ENDPOINT. This tests Search index-list
# authorization, not Azure OpenAI inference.
import os
from azure.identity.aio import DefaultAzureCredential
from azure.search.documents.indexes.aio import SearchIndexClient
from fastapi import Response

@app.get("/debug/health")
async def detailed_health_check(response: Response):
    """Comprehensive health check for debugging."""
    checks = {}
    
    # Check Search service
    try:
        async with DefaultAzureCredential() as credential:
            async with SearchIndexClient(
                endpoint=os.environ['AZURE_SEARCH_ENDPOINT'],
                credential=credential
            ) as search_client:
                # AsyncItemPaged is iterated asynchronously, not awaited as a list.
                async for _ in search_client.list_index_names():
                    break
        checks['search'] = {'status': 'healthy'}
    except Exception:
        response.status_code = 503
        checks['search'] = {'status': 'unhealthy'}
    
    return checks
```

3. **การตรวจสอบประสิทธิภาพ:**
```python
import time
from functools import wraps

def monitor_performance(func):
    """Decorator to monitor function performance."""
    @wraps(func)
    async def wrapper(*args, **kwargs):
        start_time = time.time()
        try:
            result = await func(*args, **kwargs)
            success = True
        except Exception as e:
            result = None
            success = False
            raise
        finally:
            end_time = time.time()
            latency = (end_time - start_time) * 1000
            
            logger.info(json.dumps({
                'function': func.__name__,
                'latency_ms': latency,
                'success': success
            }))
        
        return result
    return wrapper
```

## รหัสข้อผิดพลาดที่พบบ่อยและวิธีแก้ไข

| รหัสข้อผิดพลาด | คำอธิบาย | วิธีแก้ไข |
|------------|-------------|----------|
| 401 | ไม่ได้รับอนุญาต | ตรวจสอบคีย์ API และการกำหนดค่าข้อมูลระบุตัวตนที่มีการจัดการ |
| 403 | ถูกห้าม | ตรวจสอบการกำหนดบทบาท RBAC |
| 429 | ถูกจำกัดอัตราการเรียกใช้ | ใช้ตรรกะการลองใหม่โดยเพิ่มช่วงเวลารอแบบทวีคูณ |
| 500 | ข้อผิดพลาดภายในเซิร์ฟเวอร์ | ตรวจสอบสถานะการปรับใช้โมเดลและบันทึก |
| 503 | บริการไม่พร้อมใช้งาน | ตรวจสอบสถานะบริการและความพร้อมใช้งานในภูมิภาค |

## ขั้นตอนถัดไป

1. **ทบทวน [คู่มือการปรับใช้โมเดล AI](../chapter-02-ai-development/ai-model-deployment.md)** เพื่อดูแนวทางปฏิบัติที่ดีที่สุดในการปรับใช้
2. **ทำ [แนวทางปฏิบัติ AI สำหรับระบบใช้งานจริง](../chapter-08-production/production-ai-practices.md) ให้เสร็จสมบูรณ์** เพื่อสร้างโซลูชันที่พร้อมสำหรับองค์กร
3. **เข้าร่วม [Microsoft Foundry Discord](https://aka.ms/foundry/discord)** เพื่อรับการสนับสนุนจากชุมชน
4. **ส่งปัญหา** ไปยัง [ที่เก็บ GitHub ของ AZD](https://github.com/Azure/azure-dev) หากเป็นปัญหาเฉพาะของ AZD

## แหล่งข้อมูล

- [การแก้ไขปัญหาโควตาและการจำกัดอัตราการเรียกใช้ของ Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)
- [การแก้ไขปัญหา Container Apps](https://learn.microsoft.com/azure/container-apps/troubleshooting)
- [การแก้ไขปัญหา Azure AI Search](https://learn.microsoft.com/azure/search/search-monitor-logs)
- [**ทักษะ Azure Diagnostics Agent**](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics) - ติดตั้งทักษะการแก้ไขปัญหา Azure ในเอดิเตอร์ของคุณ: `npx skills add microsoft/github-copilot-for-azure`

---

**การนำทางบท:**
- **📚 หน้าหลักหลักสูตร**: [AZD สำหรับผู้เริ่มต้น](../../README.md)
- **📖 บทปัจจุบัน**: บทที่ 7 - การแก้ไขปัญหาและการดีบัก
- **⬅️ ก่อนหน้า**: [คู่มือการดีบัก](debugging.md)
- **➡️ บทถัดไป**: [บทที่ 8: รูปแบบสำหรับการใช้งานจริงและองค์กร](../chapter-08-production/production-ai-practices.md)
- **🤖 ที่เกี่ยวข้อง**: [บทที่ 2: การพัฒนาโดยให้ AI เป็นอันดับแรก](../chapter-02-ai-development/microsoft-foundry-integration.md)
- **📖 ข้อมูลอ้างอิง**: [การแก้ไขปัญหา Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/troubleshoot)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->