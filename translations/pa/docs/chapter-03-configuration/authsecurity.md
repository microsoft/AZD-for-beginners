# ਪ੍ਰਮਾਣੀਕਰਨ ਦੇ ਪੈਟਰਨ ਅਤੇ ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ

⏱️ **ਅਨੁਮਾਨਿਤ ਸਮਾਂ**: ਪੜ੍ਹਨ ਲਈ 45–60 ਮਿੰਟ; ਅਭਿਆਸਾਂ ਨੂੰ ਜੋੜਨ ਲਈ ਵਾਧੂ ਸਮਾਂ ਰੱਖੋ | 💰 **ਲਾਗਤ ਉੱਤੇ ਅਸਰ**: ਪਛਾਣ/RBAC ਮੁਫ਼ਤ ਹਨ; ਲਾਗੂ ਕੀਤੇ compute, storage ਅਤੇ Key Vault ਲਈ ਬਿਲ ਲਿਆ ਜਾਂਦਾ ਹੈ | ⭐ **ਜਟਿਲਤਾ**: ਦਰਮਿਆਨਾ

> ਇਸ ਦੀ ਸਮੀਖਿਆ ਕੀਤੀ ਗਈ ਸੀ `azd 1.37.2` (ਨਵੰਬਰ 2026)। ਇਸ ਪਾਠ ਵਿੱਚ **ਏਕੀਕਰਨ ਦੇ ਉਦਾਹਰਨ ਵਜੋਂ ਦਿੱਤੇ ਟੁਕੜੇ ਹਨ, ਪੂਰੀ ਤਰ੍ਹਾਂ ਡਾਊਨਲੋਡ ਕਰਨ ਯੋਗ `secure-app` ਟੈਂਪਲੇਟ**. ਦਰਸਾਈਆਂ ਫ਼ਾਈਲਾਂ ਬਣਾਓ, ਉਨ੍ਹਾਂ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਬੁਨਿਆਦੀ ਢਾਂਚਾ ਦਿਓ ਅਤੇ ਤੈਨਾਤੀ ਤੋਂ ਪਹਿਲਾਂ ਪਲੇਸਹੋਲਡਰ ਬਦਲੋ। ਸਮੀਖਿਆ ਦੌਰਾਨ ਕੋਈ Azure ਸਰੋਤ ਤਿਆਰ ਨਹੀਂ ਕੀਤੇ ਗਏ।

**📚 ਸਿੱਖਣ ਦਾ ਮਾਰਗ:**
- ← ਪਿਛਲਾ: [ਸੰਰਚਨਾ ਪ੍ਰਬੰਧਨ](configuration.md) - ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਅਤੇ ਸੀਕ੍ਰੇਟਾਂ ਦਾ ਪ੍ਰਬੰਧਨ
- 🎯 **ਤੁਸੀਂ ਇੱਥੇ ਹੋ**: ਪ੍ਰਮਾਣੀਕਰਨ ਅਤੇ ਸੁਰੱਖਿਆ (ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ, Key Vault, ਸੁਰੱਖਿਅਤ ਪੈਟਰਨ)
- → ਅਗਲਾ: [ਬੁਨਿਆਦੀ ਢਾਂਚਾ ਕੋਡ ਵਜੋਂ](../chapter-04-infrastructure/README.md) - ਸਰੋਤਾਂ ਦੀ ਵਿਵਸਥਾ ਅਤੇ ਤੈਨਾਤੀ
- 🏠 [ਕੋਰਸ ਮੁੱਖ-ਪੰਨਾ](../../README.md)

---

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

ਇਹ ਪਾਠ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ:
- Azure ਪ੍ਰਮਾਣੀਕਰਨ ਦੇ ਪੈਟਰਨ ਸਮਝੋਗੇ (ਕੁੰਜੀਆਂ, ਕਨੈਕਸ਼ਨ ਸਟ੍ਰਿੰਗਾਂ, ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ)
- ਲਾਗੂ ਕਰੋਗੇ **ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ** ਪਾਸਵਰਡ-ਰਹਿਤ ਪ੍ਰਮਾਣੀਕਰਨ ਲਈ
- ਸੀਕ੍ਰੇਟਾਂ ਨੂੰ ਸੁਰੱਖਿਅਤ ਕਰੋਗੇ **Azure Key Vault** ਏਕੀਕਰਨ ਨਾਲ
- ਸੰਰਚਿਤ ਕਰੋਗੇ **ਭੂਮਿਕਾ-ਅਧਾਰਿਤ ਪਹੁੰਚ ਨਿਯੰਤਰਣ (RBAC)** AZD ਤੈਨਾਤੀਆਂ ਲਈ
- Container Apps ਅਤੇ Azure ਸੇਵਾਵਾਂ ਵਿੱਚ ਸੁਰੱਖਿਆ ਦੇ ਵਧੀਆ ਅਮਲ ਲਾਗੂ ਕਰੋ
- ਕੁੰਜੀ-ਅਧਾਰਿਤ ਤੋਂ ਪਛਾਣ-ਅਧਾਰਿਤ ਪ੍ਰਮਾਣੀਕਰਨ ਵੱਲ ਮਾਈਗ੍ਰੇਟ ਕਰੋ

## ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਕਿਉਂ ਮਹੱਤਵਪੂਰਨ ਹੈ

### ਸਮੱਸਿਆ: ਰਵਾਇਤੀ ਪ੍ਰਮਾਣੀਕਰਨ

**ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਤੋਂ ਪਹਿਲਾਂ:**
```javascript
// ❌ SECURITY RISK: Hardcoded secrets in code
const connectionString = "Server=mydb.database.windows.net;User=admin;Password=P@ssw0rd123";
const storageKey = "xK7mN9pQ2wR5tY8uI0oP3aS6dF1gH4jK...";
const cosmosKey = "C2x7B9n4M1p8Q5w3E6r0T2y5U8i1O4p7...";
```

**ਸਮੱਸਿਆਵਾਂ:**
- 🔴 **ਬੇਪਰਦ ਹੋਏ ਸੀਕ੍ਰੇਟ** ਕੋਡ, ਸੰਰਚਨਾ ਫ਼ਾਈਲਾਂ ਅਤੇ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਵਿੱਚ
- 🔴 **ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਨੂੰ ਬਦਲਣਾ** ਕੋਡ ਵਿੱਚ ਤਬਦੀਲੀ ਅਤੇ ਮੁੜ ਤੈਨਾਤੀ ਦੀ ਲੋੜ ਪੈਂਦੀ ਹੈ
- 🔴 **ਆਡਿਟ ਦੀਆਂ ਵੱਡੀਆਂ ਮੁਸ਼ਕਲਾਂ** - ਕਿਸ ਨੇ ਕੀ, ਕਦੋਂ ਵਰਤਿਆ?
- 🔴 **ਫੈਲਾਅ** - ਕਈ ਸਿਸਟਮਾਂ ਵਿੱਚ ਖਿੰਡੇ ਹੋਏ ਸੀਕ੍ਰੇਟ
- 🔴 **ਅਨੁਪਾਲਨਾ ਦੇ ਜੋਖਮ** - ਸੁਰੱਖਿਆ ਆਡਿਟ ਵਿੱਚ ਅਸਫਲਤਾ

### ਹੱਲ: ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ

**ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਤੋਂ ਬਾਅਦ:**
```javascript
// ✅ SECURE: No secrets in code
const credential = new DefaultAzureCredential();
const client = new BlobServiceClient(
  "https://mystorageaccount.blob.core.windows.net",
  credential  // Azure automatically handles authentication
);
```

**ਫ਼ਾਇਦੇ:**
- ✅ **ਕੋਈ ਸੀਕ੍ਰੇਟ ਨਹੀਂ** ਕੋਡ ਜਾਂ ਸੰਰਚਨਾ ਵਿੱਚ
- ✅ **ਆਪਣੇ ਆਪ ਬਦਲਾਅ** - Azure ਇਸ ਨੂੰ ਸੰਭਾਲਦਾ ਹੈ
- ✅ **ਪੂਰਾ ਆਡਿਟ ਟ੍ਰੇਲ** Microsoft Entra ID ਲੌਗਾਂ ਵਿੱਚ
- ✅ **ਕੇਂਦਰੀਕ੍ਰਿਤ ਸੁਰੱਖਿਆ** - Azure Portal ਵਿੱਚ ਪ੍ਰਬੰਧਨ ਕਰੋ
- ✅ **ਅਨੁਪਾਲਨਾ ਲਈ ਤਿਆਰ** - ਸੁਰੱਖਿਆ ਮਿਆਰਾਂ ਨੂੰ ਪੂਰਾ ਕਰਦਾ ਹੈ

**ਉਦਾਹਰਨ**: ਰਵਾਇਤੀ ਪ੍ਰਮਾਣੀਕਰਨ ਵੱਖ-ਵੱਖ ਦਰਵਾਜ਼ਿਆਂ ਲਈ ਕਈ ਭੌਤਿਕ ਚਾਬੀਆਂ ਨਾਲ ਰੱਖਣ ਵਰਗਾ ਹੈ। ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਇੱਕ ਅਜਿਹੇ ਸੁਰੱਖਿਆ ਬੈਜ ਵਰਗੀ ਹੈ ਜੋ ਤੁਹਾਡੀ ਪਛਾਣ ਦੇ ਆਧਾਰ ’ਤੇ ਆਪਣੇ ਆਪ ਪਹੁੰਚ ਦਿੰਦਾ ਹੈ—ਗੁਆਉਣ, ਨਕਲ ਕਰਨ ਜਾਂ ਬਦਲਣ ਲਈ ਕੋਈ ਚਾਬੀ ਨਹੀਂ।

---

## ਆਰਕੀਟੈਕਚਰ ਦੀ ਝਲਕ

### ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਨਾਲ ਪ੍ਰਮਾਣੀਕਰਨ ਦਾ ਪ੍ਰਵਾਹ

```mermaid
sequenceDiagram
    participant App as Your Application<br/>(Container App)
    participant MI as Managed Identity<br/>(Microsoft Entra ID)
    participant KV as Key Vault
    participant Storage as Azure Storage
    participant DB as Azure SQL
    
    App->>MI: Request access token<br/>(automatic)
    MI->>MI: Verify identity<br/>(no password needed)
    MI-->>App: Return token for requested audience<br/>(lifetime varies)
    
    App->>KV: Get secret<br/>(using token)
    KV->>KV: Check RBAC permissions
    KV-->>App: Return secret value
    
    App->>Storage: Upload blob<br/>(using token)
    Storage->>Storage: Check RBAC permissions
    Storage-->>App: Success
    
    App->>DB: Query data<br/>(using token)
    DB->>DB: Check SQL permissions
    DB-->>App: Return results
    
    Note over App,DB: Request a separate token for each service audience;<br/>SDK credentials handle caching and renewal
```

### ਪ੍ਰਬੰਧਿਤ ਪਛਾਣਾਂ ਦੀਆਂ ਕਿਸਮਾਂ

```mermaid
graph TB
    MI[Managed Identity]
    SystemAssigned[System-Assigned Identity]
    UserAssigned[User-Assigned Identity]
    
    MI --> SystemAssigned
    MI --> UserAssigned
    
    SystemAssigned --> SA1[Lifecycle tied to resource]
    SystemAssigned --> SA2[Automatic creation/deletion]
    SystemAssigned --> SA3[Best for single resource]
    
    UserAssigned --> UA1[Independent lifecycle]
    UserAssigned --> UA2[Manual creation/deletion]
    UserAssigned --> UA3[Shared across resources]
    
    style SystemAssigned fill:#2196F3,stroke:#1976D2,stroke-width:2px,color:#fff
    style UserAssigned fill:#4CAF50,stroke:#388E3C,stroke-width:2px,color:#fff
```

| ਵਿਸ਼ੇਸ਼ਤਾ | ਸਿਸਟਮ-ਨਿਰਧਾਰਤ | ਵਰਤੋਂਕਾਰ-ਨਿਰਧਾਰਤ |
|---------|----------------|---------------|
| **ਜੀਵਨ-ਚੱਕਰ** | ਸਰੋਤ ਨਾਲ ਜੁੜੀ | ਸੁਤੰਤਰ |
| **ਸਿਰਜਣਾ** | ਸਰੋਤ ਨਾਲ ਆਪਣੇ ਆਪ | ਹੱਥੀਂ ਸਿਰਜਣਾ |
| **ਮਿਟਾਉਣਾ** | ਸਰੋਤ ਨਾਲ ਮਿਟ ਜਾਂਦੀ ਹੈ | ਸਰੋਤ ਮਿਟਾਉਣ ਤੋਂ ਬਾਅਦ ਵੀ ਮੌਜੂਦ ਰਹਿੰਦੀ ਹੈ |
| **ਸਾਂਝਾ ਕਰਨਾ** | ਸਿਰਫ਼ ਇੱਕ ਸਰੋਤ | ਕਈ ਸਰੋਤ |
| **ਵਰਤੋਂ ਦਾ ਮਾਮਲਾ** | ਸਧਾਰਨ ਸਥਿਤੀਆਂ | ਕਈ ਸਰੋਤਾਂ ਵਾਲੀਆਂ ਗੁੰਝਲਦਾਰ ਸਥਿਤੀਆਂ |
| **ਟੈਂਪਲੇਟ ਦੀ ਚੋਣ** | ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਵਿੱਚ ਪਰਿਭਾਸ਼ਿਤ | ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਵਿੱਚ ਪਰਿਭਾਸ਼ਿਤ |

---

## ਪੂਰਵ-ਲੋੜਾਂ

### ਲੋੜੀਂਦੇ ਟੂਲ

ਪਿਛਲੇ ਪਾਠਾਂ ਦੌਰਾਨ ਇਹ ਪਹਿਲਾਂ ਹੀ ਇੰਸਟਾਲ ਹੋ ਜਾਣੇ ਚਾਹੀਦੇ ਹਨ:

```bash
# Verify Azure Developer CLI
azd version
# ✅ Expected: azd version 1.0.0 or higher

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher
```

### Azure ਦੀਆਂ ਲੋੜਾਂ

- ਕਿਰਿਆਸ਼ੀਲ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ
- ਇਹ ਕਰਨ ਦੀਆਂ ਇਜਾਜ਼ਤਾਂ:
  - ਪ੍ਰਬੰਧਿਤ ਪਛਾਣਾਂ ਬਣਾਉਣਾ
  - RBAC ਭੂਮਿਕਾਵਾਂ ਨਿਰਧਾਰਤ ਕਰਨਾ
  - Key Vault ਸਰੋਤ ਬਣਾਉਣਾ
  - Container Apps ਤੈਨਾਤ ਕਰਨਾ

### ਪੂਰਵ-ਗਿਆਨ ਦੀਆਂ ਲੋੜਾਂ

ਤੁਸੀਂ ਇਹ ਪੂਰਾ ਕੀਤਾ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ:
- [ਇੰਸਟਾਲੇਸ਼ਨ ਗਾਈਡ](../chapter-01-foundation/installation.md) - AZD ਸੈੱਟਅੱਪ
- [AZD ਦੀਆਂ ਬੁਨਿਆਦੀ ਗੱਲਾਂ](../chapter-01-foundation/azd-basics.md) - ਮੁੱਖ ਧਾਰਨਾਵਾਂ
- [ਸੰਰਚਨਾ ਪ੍ਰਬੰਧਨ](configuration.md) - ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ

---

## ਪਾਠ 1: ਪ੍ਰਮਾਣੀਕਰਨ ਦੇ ਪੈਟਰਨ ਸਮਝਣਾ

### ਪੈਟਰਨ 1: ਕਨੈਕਸ਼ਨ ਸਟ੍ਰਿੰਗਾਂ (ਪੁਰਾਣਾ — ਇਸ ਤੋਂ ਬਚੋ)

**ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ:**
```bash
# Connection string contains credentials
STORAGE_CONNECTION_STRING="DefaultEndpointsProtocol=https;AccountName=myaccount;AccountKey=xK7mN9pQ2wR5..."
COSMOS_CONNECTION_STRING="AccountEndpoint=https://myaccount.documents.azure.com:443/;AccountKey=C2x7..."
SQL_CONNECTION_STRING="Server=myserver.database.windows.net;User=admin;Password=P@ssw0rd..."
```

**ਸਮੱਸਿਆਵਾਂ:**
- ❌ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਵਿੱਚ ਸੀਕ੍ਰੇਟ ਦਿਸਦੇ ਹਨ
- ❌ ਤੈਨਾਤੀ ਸਿਸਟਮਾਂ ਵਿੱਚ ਲੌਗ ਹੋ ਜਾਂਦੇ ਹਨ
- ❌ ਬਦਲਣਾ ਔਖਾ
- ❌ ਪਹੁੰਚ ਦਾ ਕੋਈ ਆਡਿਟ ਟ੍ਰੇਲ ਨਹੀਂ

**ਕਦੋਂ ਵਰਤਣਾ ਹੈ:** ਜਦੋਂ ਟਾਰਗੇਟ ਸੇਵਾ ਲਈ ਕੁੰਜੀ-ਅਧਾਰਿਤ ਪ੍ਰਮਾਣੀਕਰਨ ਲੋੜੀਂਦਾ ਹੋਵੇ। ਜਿੱਥੇ ਸਮਰਥਨ ਹੋਵੇ, ਪਛਾਣ ਨੂੰ ਤਰਜੀਹ ਦਿਓ; ਨਹੀਂ ਤਾਂ ਕੁੰਜੀਆਂ ਨੂੰ ਸੁਰੱਖਿਅਤ ਢੰਗ ਨਾਲ ਰੱਖੋ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਬਦਲਦੇ ਰਹੋ, ਉਤਪਾਦਨ ਵਿੱਚ ਵੀ।

---

### ਪੈਟਰਨ 2: Key Vault ਹਵਾਲੇ (ਬਿਹਤਰ)

**ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ:**
**ਅਧੂਰੇ Bicep ਟੁਕੜੇ:** ਲੋੜੀਂਦੇ vault ਫ਼ੀਲਡ, Container App ਦੀ ਪਛਾਣ ਅਤੇ ਇਸਦੀ `configuration.secrets` ਐਂਟਰੀ ਸ਼ਾਮਲ ਨਹੀਂ ਹਨ। `secretRef` ਇੱਕ Container App ਸੀਕ੍ਰੇਟ ਦਾ ਨਾਮ ਦਿੰਦਾ ਹੈ; ਇਹ **ਆਪਣੇ ਆਪ ਵਿੱਚ** Key Vault URI ਨਹੀਂ ਹੈ। Key Vault ਵਰਤਣ ਲਈ, ਉਸ ਨਾਮ ਵਾਲਾ ਸੀਕ੍ਰੇਟ ਪਰਿਭਾਸ਼ਿਤ ਕਰੋ ਜਿਸ ਵਿੱਚ `keyVaultUrl` ਅਤੇ ਅਧਿਕਾਰਤ `identity`.

```bicep
// Store secret in Key Vault
resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: 'mykv'
  properties: {
    enableRbacAuthorization: true
  }
}

// Reference in Container App
env: [
  {
    name: 'STORAGE_KEY'
    secretRef: 'storage-key'  // References Key Vault
  }
]
```

**ਫ਼ਾਇਦੇ:**
- ✅ ਸੀਕ੍ਰੇਟ Key Vault ਵਿੱਚ ਸੁਰੱਖਿਅਤ ਰੱਖੇ ਜਾਂਦੇ ਹਨ
- ✅ ਸੀਕ੍ਰੇਟਾਂ ਦਾ ਕੇਂਦਰੀਕ੍ਰਿਤ ਪ੍ਰਬੰਧਨ
- ✅ ਕੋਡ ਬਦਲੇ ਬਿਨਾਂ ਰੋਟੇਸ਼ਨ

**ਸੀਮਾਵਾਂ:**
- ⚠️ ਹਾਲੇ ਵੀ ਕੁੰਜੀਆਂ ਜਾਂ/ਪਾਸਵਰਡ ਵਰਤੇ ਜਾ ਰਹੇ ਹਨ
- ⚠️ Key Vault ਦੀ ਪਹੁੰਚ ਦਾ ਪ੍ਰਬੰਧਨ ਕਰਨਾ ਪੈਂਦਾ ਹੈ

**ਕਦੋਂ ਵਰਤਣਾ ਹੈ:** ਕਨੈਕਸ਼ਨ ਸਟ੍ਰਿੰਗਾਂ ਤੋਂ ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਵੱਲ ਜਾਣ ਦਾ ਵਿਚਕਾਰਲਾ ਕਦਮ।

---

### ਪੈਟਰਨ 3: ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ (ਵਧੀਆ ਅਮਲ)

**ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ:**
**ਅਧੂਰਾ Bicep:** ਪਛਾਣ ਬਲਾਕ ਨੂੰ ਪੂਰੇ Container App ਵਿੱਚ ਜੋੜੋ ਅਤੇ ਦਿਓ `storageAccount` ਅਤੇ ਭੂਮਿਕਾ ਦੀ ਪਰਿਭਾਸ਼ਾ। ਭੂਮਿਕਾ ਨਿਰਧਾਰਨ ਲਈ ਇੱਕ ਨਿਰਧਾਰਤ `name`.

```bicep
// Enable managed identity
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'myapp'
  identity: {
    type: 'SystemAssigned'  // Automatically creates identity
  }
}

// Grant permissions
resource roleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(storageAccount.id, containerApp.id, storageBlobDataContributorRole)
  scope: storageAccount
  properties: {
    roleDefinitionId: storageBlobDataContributorRole
    principalId: containerApp.identity.principalId
    principalType: 'ServicePrincipal'
  }
}
```

**ਐਪਲੀਕੇਸ਼ਨ ਕੋਡ:**
```javascript
// No secrets needed!
const { DefaultAzureCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');

const credential = new DefaultAzureCredential();
const blobServiceClient = new BlobServiceClient(
  'https://mystorageaccount.blob.core.windows.net',
  credential
);
```

**ਫ਼ਾਇਦੇ:**
- ✅ ਕੋਡ ਵਿੱਚ ਕੋਈ ਸੀਕ੍ਰੇਟ ਨਹੀਂ/ਸੰਰਚਨਾ ਵਿੱਚ
- ✅ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਦਾ ਆਪਣੇ ਆਪ ਬਦਲਾਅ
- ✅ ਪੂਰਾ ਆਡਿਟ ਟ੍ਰੇਲ
- ✅ RBAC-ਅਧਾਰਿਤ ਇਜਾਜ਼ਤਾਂ
- ✅ ਅਨੁਪਾਲਨਾ ਲਈ ਤਿਆਰ

**ਕਦੋਂ ਵਰਤਣਾ ਹੈ:** Azure ’ਤੇ ਹੋਸਟ ਕੀਤੀਆਂ ਉਹਨਾਂ ਐਪਲੀਕੇਸ਼ਨਾਂ ਲਈ ਤਰਜੀਹ ਦਿਓ ਜੋ Microsoft Entra ਪ੍ਰਮਾਣੀਕਰਨ ਦਾ ਸਮਰਥਨ ਕਰਨ ਵਾਲੀਆਂ ਸੇਵਾਵਾਂ ਵਰਤਦੀਆਂ ਹਨ।

---

### ਪੈਟਰਨ 4: ਸੇਵਾ ਪ੍ਰਿੰਸੀਪਲ (CI/CD ਅਤੇ ਆਟੋਮੇਸ਼ਨ)

ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਸਭ ਤੋਂ ਵਧੀਆ ਮਿਆਰ ਹੈ *Azure ਦੇ ਅੰਦਰ ਚੱਲ ਰਹੇ ਸਰੋਤਾਂ ਲਈ*. ਪਰ ਬਾਹਰ ਚੱਲ ਰਹੀਆਂ ਚੀਜ਼ਾਂ ਦਾ ਕੀ? **Azure ਤੋਂ ਬਾਹਰ** ਜਿਵੇਂ ਕਿਸੇ ਬਿਲਡ ਏਜੰਟ ਉੱਤੇ CI/CD ਪਾਈਪਲਾਈਨ, ਜਾਂ ਤੁਹਾਡੇ ਲੈਪਟਾਪ ਉੱਤੇ ਕੋਈ ਸਕ੍ਰਿਪਟ ਜੋ ਤੁਹਾਡੇ ਇੰਟਰਐਕਟਿਵ ਲੌਗਇਨ ਦੀ ਵਰਤੋਂ ਨਹੀਂ ਕਰ ਸਕਦੀ? ਇੱਥੇ **ਸੇਵਾ ਪ੍ਰਿੰਸੀਪਲ** ਕੰਮ ਆਉਂਦਾ ਹੈ: ਆਪਣੇ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਵਾਲੀ ਇੱਕ ਗੈਰ-ਮਨੁੱਖੀ ਪਛਾਣ, ਜਿਸ ਵਜੋਂ ਕੋਈ ਆਟੋਮੇਟਿਡ ਪ੍ਰਕਿਰਿਆ ਸਾਈਨ ਇਨ ਕਰ ਸਕਦੀ ਹੈ।

**ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ:**

ਸਰੋਤ ਸਮੂਹ ਤੱਕ ਸੀਮਿਤ ਸੇਵਾ ਪ੍ਰਿੰਸੀਪਲ ਬਣਾਓ (ਘੱਟੋ-ਘੱਟ ਇਜਾਜ਼ਤਾਂ):

```bash
az ad sp create-for-rbac \
  --name "myapp-cicd" \
  --role contributor \
  --scopes "/subscriptions/<sub-id>/resourceGroups/<rg-name>"
```

ਇਹ ਕਲਾਇੰਟ ID, ਕਲਾਇੰਟ ਸੀਕ੍ਰੇਟ ਅਤੇ ਟੈਨੈਂਟ ID ਦਿਖਾਉਂਦਾ ਹੈ। azd ਇਨ੍ਹਾਂ ਨਾਲ ਬਿਨਾਂ ਇੰਟਰਐਕਟਿਵ ਲੌਗਇਨ ਦੇ ਸਾਈਨ ਇਨ ਕਰ ਸਕਦਾ ਹੈ:

```bash
azd auth login \
  --client-id "<appId>" \
  --client-secret "<password>" \
  --tenant-id "<tenant>"
```

**ਫੈਡਰੇਟ ਕੀਤੇ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਨੂੰ ਤਰਜੀਹ ਦਿਓ (OIDC) ਸੀਕ੍ਰੇਟਾਂ ਦੀ ਥਾਂ.** ਲੰਮੇ ਸਮੇਂ ਤੱਕ ਵਰਤੇ ਜਾਣ ਵਾਲੇ ਕਲਾਇੰਟ ਸੀਕ੍ਰੇਟ ਦੀ ਬਜਾਏ, ਫੈਡਰੇਟ ਕੀਤਾ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਸੰਰਚਿਤ ਕਰੋ ਤਾਂ ਜੋ ਪਾਈਪਲਾਈਨ ਥੋੜ੍ਹੇ ਸਮੇਂ ਲਈ ਵੈਧ ਟੋਕਨ ਲੈ ਸਕੇ—ਲੀਕ ਹੋਣ ਜਾਂ ਬਦਲਣ ਲਈ ਕੋਈ ਸੀਕ੍ਰੇਟ ਨਹੀਂ:

```bash
azd auth login \
  --client-id "<appId>" \
  --federated-credential-provider "github" \
  --tenant-id "<tenant>"
```

> `azd pipeline config` ਇਹ ਤੁਹਾਡੇ ਲਈ ਆਪਣੇ ਆਪ ਸੈੱਟ ਕਰਦਾ ਹੈ। CI/CD ਬਾਰੇ ਜਾਣਕਾਰੀ ਲਈ [ਅਧਿਆਇ 8](../chapter-08-production/production-ai-practices.md).

**ਫ਼ਾਇਦੇ:**
- ✅ Azure ਤੋਂ ਬਾਹਰ ਵੀ ਕੰਮ ਕਰਦਾ ਹੈ (ਬਿਲਡ ਏਜੰਟ, ਸਥਾਨਕ ਸਰਵਰ, ਹੋਰ ਕਲਾਉਡ)
- ✅ ਇੱਕ ਭੂਮਿਕਾ ਨਾਲ ਸਿਰਫ਼ ਇੱਕ ਸਰੋਤ ਸਮੂਹ ਤੱਕ ਸੀਮਿਤ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ
- ✅ ਫੈਡਰੇਟ ਕੀਤਾ (OIDC) ਵਿਕਲਪ ਕੋਈ ਸੰਭਾਲਿਆ ਹੋਇਆ ਸੀਕ੍ਰੇਟ ਨਹੀਂ ਵਰਤਦਾ

**ਸਮਝੌਤੇ:**
- ⚠️ ਸੀਕ੍ਰੇਟ-ਅਧਾਰਿਤ ਵਿਕਲਪ ਲਈ ਧਿਆਨ ਨਾਲ ਸੰਭਾਲ ਅਤੇ ਰੋਟੇਸ਼ਨ ਲੋੜੀਂਦੀ ਹੈ
- ⚠️ ਲੀਕ ਹੋਇਆ ਸੀਕ੍ਰੇਟ SP ਨੂੰ ਉਸਦੇ ਸਾਰੇ ਕੰਮ ਕਰਨ ਦੀ ਪਹੁੰਚ ਦਿੰਦਾ ਹੈ—ਦਾਇਰੇ ਸੀਮਿਤ ਰੱਖੋ

**ਕਦੋਂ ਵਰਤਣਾ ਹੈ:** CI/CD ਪਾਈਪਲਾਈਨਾਂ ਅਤੇ ਉਹ ਆਟੋਮੇਸ਼ਨ ਜੋ ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਨਹੀਂ ਵਰਤ ਸਕਦੀ। ਹਮੇਸ਼ਾ **ਫੈਡਰੇਟ ਕੀਤੇ/OIDC** ਵਿਕਲਪ ਨੂੰ ਕਲਾਇੰਟ ਸੀਕ੍ਰੇਟ ਨਾਲੋਂ ਤਰਜੀਹ ਦਿਓ, ਅਤੇ ਜਦੋਂ ਵੀ ਵਰਕਲੋਡ Azure ਦੇ ਅੰਦਰ ਚੱਲਦਾ ਹੋਵੇ ਤਾਂ ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਨੂੰ ਤਰਜੀਹ ਦਿਓ।

**ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਨੂੰ ਸੁਰੱਖਿਅਤ ਢੰਗ ਨਾਲ ਸੰਭਾਲਣਾ:**
- ਸੀਕ੍ਰੇਟ ਕਦੇ ਵੀ commit ਨਾ ਕਰੋ—ਆਪਣੀ ਪਾਈਪਲਾਈਨ ਦਾ ਸੀਕ੍ਰੇਟ ਸਟੋਰ ਵਰਤੋ (GitHub Actions secrets, Azure DevOps variable groups / Key Vault).
- SP ਨੂੰ ਉਸਦੀ ਲੋੜ ਅਨੁਸਾਰ ਸਭ ਤੋਂ ਸੀਮਿਤ ਭੂਮਿਕਾ ਅਤੇ ਸਰੋਤ ਸਮੂਹ ਤੱਕ ਰੱਖੋ।
- ਮਿਆਦ ਪੁੱਗਣ ਦੀ ਤਾਰੀਖ਼ ਰੱਖੋ ਅਤੇ ਰੋਟੇਟ ਕਰੋ, ਜਾਂ OIDC ਨਾਲ ਸੀਕ੍ਰੇਟ ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਖ਼ਤਮ ਕਰੋ।

---

## ਪਾਠ 2: AZD ਨਾਲ ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਲਾਗੂ ਕਰਨਾ

### ਕਦਮ-ਦਰ-ਕਦਮ ਲਾਗੂਕਰਨ

ਹੇਠਲੇ ਟੁਕੜੇ ਦਿਖਾਉਂਦੇ ਹਨ ਕਿ Container App ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਕਿਵੇਂ ਜੋੜੀ ਜਾਵੇ। ਇਹ **ਕਾਪੀ ਕਰਕੇ ਚਲਾਉਣ ਲਈ ਸ਼ੁਰੂਆਤੀ ਪ੍ਰੋਜੈਕਟ ਨਹੀਂ ਹਨ**: Storage ਮੋਡੀਊਲ, ਪੂਰਾ ਪ੍ਰਬੰਧਿਤ ਵਾਤਾਵਰਣ/ਰਜਿਸਟਰੀ ਬੁਨਿਆਦੀ ਢਾਂਚਾ, Dockerfile ਅਤੇ ਪੈਰਾਮੀਟਰ ਫ਼ਾਈਲ ਇੱਥੇ ਪੂਰੀ ਤਰ੍ਹਾਂ ਨਹੀਂ ਦਿੱਤੇ ਗਏ। ਕੰਮ ਕਰਦੇ Container Apps ਟੈਂਪਲੇਟ ਤੋਂ ਸ਼ੁਰੂ ਕਰੋ ਅਤੇ ਇਹ ਪੈਟਰਨ ਉਸ ਵਿੱਚ ਜੋੜੋ; ਇਸਦੀ ਰਜਿਸਟਰੀ ਸੰਰਚਨਾ ਅਤੇ ਸੇਵਾ ਟੈਗ ਕਾਇਮ ਰੱਖੋ।

### ਪ੍ਰੋਜੈਕਟ ਦੀ ਬਣਤਰ

```
secure-app/
├── azure.yaml                 # AZD configuration
├── infra/
│   ├── main.bicep            # Main infrastructure
│   ├── core/
│   │   ├── identity.bicep    # Managed identity setup
│   │   ├── keyvault.bicep    # Key Vault configuration
│   │   └── storage.bicep     # Storage with RBAC
│   └── app/
│       └── container-app.bicep
└── src/
    ├── app.js                # Application code
    ├── package.json
    └── Dockerfile
```

### 1. AZD ਸੰਰਚਿਤ ਕਰੋ (azure.yaml)

```yaml
name: secure-app
metadata:
  template: secure-app@1.0.0

services:
  api:
    project: ./src
    language: js
    host: containerapp

# Managed identity must be enabled in the infrastructure, not by this YAML.
```

### 2. ਬੁਨਿਆਦੀ ਢਾਂਚਾ: ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਚਾਲੂ ਕਰੋ

**ਫ਼ਾਈਲ: `infra/main.bicep`**

```bicep
targetScope = 'subscription'

param environmentName string
param location string = 'eastus'
param containerAppsEnvironmentId string
param containerImage string

var tags = { 'azd-env-name': environmentName }

// Resource group
resource rg 'Microsoft.Resources/resourceGroups@2021-04-01' = {
  name: 'rg-${environmentName}'
  location: location
  tags: tags
}

// Storage Account
module storage './core/storage.bicep' = {
  name: 'storage'
  scope: rg
  params: {
    name: 'st${uniqueString(rg.id)}'
    location: location
    tags: tags
  }
}

// Key Vault
module keyVault './core/keyvault.bicep' = {
  name: 'keyvault'
  scope: rg
  params: {
    name: 'kv-${uniqueString(rg.id)}'
    location: location
    tags: tags
  }
}

// Container App with Managed Identity
module containerApp './app/container-app.bicep' = {
  name: 'container-app'
  scope: rg
  params: {
    name: 'ca-${environmentName}'
    location: location
    tags: tags
    storageAccountName: storage.outputs.name
    keyVaultName: keyVault.outputs.name
    containerAppsEnvironmentId: containerAppsEnvironmentId
    containerImage: containerImage
  }
}

// Grant Container App access to Storage
module storageRoleAssignment './core/role-assignment.bicep' = {
  name: 'storage-role'
  scope: rg
  params: {
    principalId: containerApp.outputs.identityPrincipalId
    roleDefinitionId: 'ba92f5b4-2d11-453d-a403-e96b0029c9fe'  // Storage Blob Data Contributor
    targetResourceType: 'storage'
    targetResourceName: storage.outputs.name
  }
}

// Grant Container App access to Key Vault
module kvRoleAssignment './core/role-assignment.bicep' = {
  name: 'kv-role'
  scope: rg
  params: {
    principalId: containerApp.outputs.identityPrincipalId
    roleDefinitionId: '4633458b-17de-408a-b874-0445c86b69e6'  // Key Vault Secrets User
    targetResourceType: 'keyvault'
    targetResourceName: keyVault.outputs.name
  }
}

// Outputs
output AZURE_STORAGE_ACCOUNT_NAME string = storage.outputs.name
output AZURE_KEY_VAULT_NAME string = keyVault.outputs.name
output APP_URL string = containerApp.outputs.url
```

### 3. ਸਿਸਟਮ-ਨਿਰਧਾਰਤ ਪਛਾਣ ਵਾਲਾ Container App

**ਫ਼ਾਈਲ: `infra/app/container-app.bicep`**

```bicep
param name string
param location string
param tags object = {}
param storageAccountName string
param keyVaultName string
param containerAppsEnvironmentId string
param containerImage string

resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: name
  location: location
  tags: union(tags, { 'azd-service-name': 'api' })
  identity: {
    type: 'SystemAssigned'  // 🔑 Enable managed identity
  }
  properties: {
    managedEnvironmentId: containerAppsEnvironmentId
    configuration: {
      ingress: {
        external: true
        targetPort: 3000
      }
    }
    template: {
      containers: [
        {
          name: 'api'
          image: containerImage // Must exist; configure registry credentials for private images
          resources: {
            cpu: json('0.5')
            memory: '1Gi'
          }
          env: [
            {
              name: 'AZURE_STORAGE_ACCOUNT_NAME'
              value: storageAccountName
            }
            {
              name: 'AZURE_KEY_VAULT_NAME'
              value: keyVaultName
            }
            // 🔑 No secrets - managed identity handles authentication!
          ]
        }
      ]
    }
  }
}

// Output the identity for RBAC assignments
output identityPrincipalId string = containerApp.identity.principalId
output id string = containerApp.id
output url string = 'https://${containerApp.properties.configuration.ingress.fqdn}'
```

### 4. RBAC ਭੂਮਿਕਾ ਨਿਰਧਾਰਨ ਮੋਡੀਊਲ

**ਫ਼ਾਈਲ: `infra/core/role-assignment.bicep`**

```bicep
param principalId string
param roleDefinitionId string  // Azure built-in role ID
@allowed(['storage', 'keyvault'])
param targetResourceType string
param targetResourceName string

// Typed existing resources give Bicep a valid resource scope, not a string ID.
resource storageTarget 'Microsoft.Storage/storageAccounts@2023-01-01' existing = {
  name: targetResourceName
}
resource vaultTarget 'Microsoft.KeyVault/vaults@2023-02-01' existing = {
  name: targetResourceName
}

resource storageAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = if (targetResourceType == 'storage') {
  name: guid(storageTarget.id, principalId, roleDefinitionId)
  scope: storageTarget
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', roleDefinitionId)
    principalId: principalId
    principalType: 'ServicePrincipal'
  }
}

resource vaultAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = if (targetResourceType == 'keyvault') {
  name: guid(vaultTarget.id, principalId, roleDefinitionId)
  scope: vaultTarget
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', roleDefinitionId)
    principalId: principalId
    principalType: 'ServicePrincipal'
  }
}

// This module assigns at the target resource scope, not the whole resource group.
```

### 5. ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਵਾਲਾ ਐਪਲੀਕੇਸ਼ਨ ਕੋਡ

**ਫ਼ਾਈਲ: `src/app.js`**

```javascript
const express = require('express');
const { DefaultAzureCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');
const { SecretClient } = require('@azure/keyvault-secrets');

const app = express();
const PORT = process.env.PORT || 3000;

// 🔑 Initialize credential (works automatically with managed identity)
const credential = new DefaultAzureCredential();

// Azure Storage setup
const storageAccountName = process.env.AZURE_STORAGE_ACCOUNT_NAME;
const blobServiceClient = new BlobServiceClient(
  `https://${storageAccountName}.blob.core.windows.net`,
  credential  // No keys needed!
);

// Key Vault setup
const keyVaultName = process.env.AZURE_KEY_VAULT_NAME;
const secretClient = new SecretClient(
  `https://${keyVaultName}.vault.azure.net`,
  credential  // No keys needed!
);

// Health check
app.get('/health', (req, res) => {
  res.json({ status: 'healthy', authentication: 'managed-identity' });
});

// Upload file to blob storage
app.post('/upload', async (req, res) => {
  try {
    const containerClient = blobServiceClient.getContainerClient('uploads');
    await containerClient.createIfNotExists();
    
    const blobName = `file-${Date.now()}.txt`;
    const blockBlobClient = containerClient.getBlockBlobClient(blobName);
    
    const content = 'Hello from managed identity!';
    await blockBlobClient.upload(content, Buffer.byteLength(content));
    
    res.json({
      success: true,
      blobName: blobName,
      message: 'File uploaded using managed identity!'
    });
  } catch (error) {
    console.error('Upload error:', error);
    res.status(500).json({ error: error.message });
  }
});

// Get secret from Key Vault
app.get('/secret/:name', async (req, res) => {
  try {
    const secretName = req.params.name;
    const secret = await secretClient.getSecret(secretName);
    
    res.json({
      name: secretName,
      retrieved: secret.value !== undefined, // Never return the secret value to callers
      message: 'Secret retrieved using managed identity!'
    });
  } catch (error) {
    console.error('Secret error:', error);
    res.status(500).json({ error: error.message });
  }
});

// List blob containers (demonstrates read access)
app.get('/containers', async (req, res) => {
  try {
    const containers = [];
    for await (const container of blobServiceClient.listContainers()) {
      containers.push(container.name);
    }
    
    res.json({
      containers: containers,
      count: containers.length,
      message: 'Containers listed using managed identity!'
    });
  } catch (error) {
    console.error('List error:', error);
    res.status(500).json({ error: error.message });
  }
});

app.listen(PORT, () => {
  console.log(`Secure API listening on port ${PORT}`);
  console.log('Authentication: Managed Identity (passwordless)');
});
```

**ਫ਼ਾਈਲ: `src/package.json`**

```json
{
  "name": "secure-app",
  "version": "1.0.0",
  "dependencies": {
    "express": "^4.18.2",
    "@azure/identity": "^4.0.0",
    "@azure/storage-blob": "^12.17.0",
    "@azure/keyvault-secrets": "^4.7.0"
  },
  "scripts": {
    "start": "node app.js"
  }
}
```

### 6. ਤੈਨਾਤ ਕਰੋ ਅਤੇ ਜਾਂਚੋ

ਇਹ ਕਮਾਂਡਾਂ ਸਿਰਫ਼ **ਪੂਰਾ ਕਰਨ** ਤੋਂ ਬਾਅਦ ਹੀ ਚਲਾਓ—ਆਪਣੇ ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਗੁੰਮ ਬੁਨਿਆਦੀ ਢਾਂਚਾ, Dockerfile ਅਤੇ ਉਸ ਨਾਲ ਮੇਲ ਖਾਂਦਾ `main.parameters.json` ਪੂਰਾ ਕਰੋ। azd ਨੂੰ ਇਸ ਨਾਲ ਪ੍ਰਮਾਣਿਤ ਕਰੋ `azd auth login`; ਬਾਅਦ ਦੀਆਂ Azure CLI ਜਾਂਚਾਂ ਲਈ ਵੱਖਰੇ ਤੌਰ ’ਤੇ ਸਾਈਨ ਇਨ ਕਰੋ `az login` । ਦਰਸਾਏ ਐਂਡਪੁਆਇੰਟ ਸਿਰਫ਼ ਉਦਾਹਰਨ ਹਨ ਅਤੇ ਜਨਤਕ ਵਰਤੋਂ ਤੋਂ ਪਹਿਲਾਂ ਉਨ੍ਹਾਂ ਲਈ ਢੁਕਵੇਂ ਪਹੁੰਚ ਨਿਯੰਤਰਣ ਲੋੜੀਂਦੇ ਹਨ।

```bash
# Initialize AZD environment
azd init

# Deploy infrastructure and application
azd up

# Get the app URL
APP_URL=$(azd env get-value APP_URL)

# Test health check
curl $APP_URL/health
```

**✅ ਉਮੀਦ ਕੀਤਾ ਨਤੀਜਾ:**
```json
{
  "status": "healthy",
  "authentication": "managed-identity"
}
```

**ਬਲੌਬ ਅੱਪਲੋਡ ਦੀ ਜਾਂਚ:**
```bash
curl -X POST $APP_URL/upload
```

**✅ ਉਮੀਦ ਕੀਤਾ ਨਤੀਜਾ:**
```json
{
  "success": true,
  "blobName": "file-1700404800000.txt",
  "message": "File uploaded using managed identity!"
}
```

**ਕੰਟੇਨਰ ਸੂਚੀਬੱਧ ਕਰਨ ਦੀ ਜਾਂਚ:**
```bash
curl $APP_URL/containers
```

**✅ ਉਮੀਦ ਕੀਤਾ ਨਤੀਜਾ:**
```json
{
  "containers": ["uploads"],
  "count": 1,
  "message": "Containers listed using managed identity!"
}
```

---

## ਆਮ Azure RBAC ਭੂਮਿਕਾਵਾਂ

### ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਲਈ ਅੰਦਰੂਨੀ ਭੂਮਿਕਾ IDs

| ਸੇਵਾ | ਭੂਮਿਕਾ ਦਾ ਨਾਮ | ਭੂਮਿਕਾ ID | ਇਜਾਜ਼ਤਾਂ |
|---------|-----------|---------|-------------|
| **Storage** | Storage Blob Data Reader | `2a2b9908-6ea1-4ae2-8e65-a410df84e7d1` | ਬਲੌਬ ਅਤੇ ਕੰਟੇਨਰ ਪੜ੍ਹੋ |
| **Storage** | Storage Blob Data Contributor | `ba92f5b4-2d11-453d-a403-e96b0029c9fe` | ਬਲੌਬ ਪੜ੍ਹੋ, ਲਿਖੋ ਅਤੇ ਮਿਟਾਓ |
| **Storage** | Storage Queue Data Contributor | `974c5e8b-45b9-4653-ba55-5f855dd0fb88` | ਕਤਾਰਾਂ ਪੜ੍ਹੋ, ਲਿਖੋ ਅਤੇ ਮਿਟਾਓ/ਸੁਨੇਹੇ |
| **Key Vault** | Key Vault Secrets User | `4633458b-17de-408a-b874-0445c86b69e6` | ਸੀਕ੍ਰੇਟ ਪੜ੍ਹੋ |
| **Key Vault** | Key Vault Secrets Officer | `b86a8fe4-44ce-4948-aee5-eccb2c155cd7` | ਸੀਕ੍ਰੇਟ ਪੜ੍ਹੋ, ਲਿਖੋ ਅਤੇ ਮਿਟਾਓ |
| **Cosmos DB** | Cosmos DB Built-in Data Reader | `00000000-0000-0000-0000-000000000001` | Cosmos DB ਡਾਟਾ ਪੜ੍ਹੋ |
| **Cosmos DB** | Cosmos DB Built-in Data Contributor | `00000000-0000-0000-0000-000000000002` | Cosmos DB ਡਾਟਾ ਪੜ੍ਹੋ ਅਤੇ ਲਿਖੋ |
| **SQL Database** | SQL DB Contributor | `9b7fa17d-e63e-47b0-bb0a-15c516ac86ec` | ਡਾਟਾਬੇਸ ਸਰੋਤਾਂ ਦਾ ਪ੍ਰਬੰਧਨ; SQL ਡਾਟਾ ਤੱਕ ਪਹੁੰਚ ਨਹੀਂ ਦਿੰਦਾ |
| **Service Bus** | Azure Service Bus Data Owner | `090c5cfd-751d-490a-894a-3ce6f1109419` | ਸੁਨੇਹੇ ਭੇਜੋ, ਪ੍ਰਾਪਤ ਕਰੋ ਅਤੇ ਪ੍ਰਬੰਧਿਤ ਕਰੋ |

### ਭੂਮਿਕਾ IDs ਕਿਵੇਂ ਲੱਭਣੇ ਹਨ

ਉੱਪਰ ਦਿੱਤੇ Cosmos DB for NoSQL ਦੇ ਦੋ IDs **ਮੂਲ Cosmos ਡਾਟਾ-ਪਲੇਨ ਭੂਮਿਕਾ ਪਰਿਭਾਸ਼ਾਵਾਂ ਹਨ**, Azure RBAC ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਭੂਮਿਕਾ IDs ਨਹੀਂ। ਉਨ੍ਹਾਂ ਨੂੰ ਇਹ ਵਰਤ ਕੇ ਨਿਰਧਾਰਤ ਕਰੋ `az cosmosdb sql role assignment create` (ਜਾਂ `Microsoft.DocumentDB/databaseAccounts/sqlRoleAssignments`); ਇਹ ਨਹੀਂ `az role assignment create`। SQL ਡਾਟਾ ਤੱਕ ਪਹੁੰਚ ਲਈ Entra ਡਾਟਾਬੇਸ ਵਰਤੋਂਕਾਰ ਅਤੇ SQL ਇਜਾਜ਼ਤਾਂ ਲੋੜੀਂਦੀਆਂ ਹਨ।

```bash
# List all built-in roles
az role definition list --query "[].{Name:roleName, ID:name}" --output table

# Search for specific role
az role definition list --query "[?contains(roleName, 'Storage Blob')].{Name:roleName, ID:name}" --output table

# Get role details
az role definition list --name "Storage Blob Data Contributor"
```

---

## ਅਮਲੀ ਅਭਿਆਸ

**ਤਿੰਨਾਂ ਅਭਿਆਸਾਂ ਲਈ ਏਕੀਕਰਨ ਦੀਆਂ ਪੂਰਵ-ਲੋੜਾਂ:** ਆਪਣੇ ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਕੰਮ ਕਰਦਾ Container App ਟੈਂਪਲੇਟ, ਉਸ ਨਾਲ ਮੇਲ ਖਾਂਦੇ Bicep ਸਰੋਤ, Azure CLI/azd ਸਾਈਨ-ਇਨ ਅਤੇ ਲੋੜੀਂਦੀਆਂ ਭੂਮਿਕਾਵਾਂ ਨਿਰਧਾਰਤ ਕਰਨ ਦਾ ਅਧਿਕਾਰ। ਇਹ ਮਾਰਗਦਰਸ਼ਿਤ ਤਬਦੀਲੀਆਂ ਹਨ, ਇਕੱਲੇ ਚੱਲਣ ਵਾਲੇ ਸਥਾਨਕ ਸ਼ੁਰੂਆਤੀ ਪ੍ਰੋਜੈਕਟ ਨਹੀਂ; ਨਮੂਨੇ ਵਾਲੇ ਸਰੋਤ ਨਾਮਾਂ ਨੂੰ ਆਪਣੇ ਤੈਨਾਤ ਸਰੋਤਾਂ ਦੇ ਨਾਮਾਂ ਨਾਲ ਬਦਲੋ।

### ਅਭਿਆਸ 1: ਮੌਜੂਦਾ ਐਪ ਲਈ ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਚਾਲੂ ਕਰੋ ⭐⭐ (ਦਰਮਿਆਨਾ)

**ਟੀਚਾ**: ਮੌਜੂਦਾ Container App ਤੈਨਾਤੀ ਵਿੱਚ ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਜੋੜੋ

**ਸਥਿਤੀ**: ਤੁਹਾਡੇ ਕੋਲ ਕਨੈਕਸ਼ਨ ਸਟ੍ਰਿੰਗਾਂ ਵਰਤਣ ਵਾਲਾ Container App ਹੈ। ਇਸਨੂੰ ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਵਿੱਚ ਬਦਲੋ।

**ਸ਼ੁਰੂਆਤੀ ਹਾਲਤ**: ਇਸ ਸੰਰਚਨਾ ਵਾਲਾ Container App:

```bicep
// ❌ Current: Using connection string
env: [
  {
    name: 'STORAGE_CONNECTION_STRING'
    secretRef: 'storage-connection'
  }
]
```

**ਕਦਮ**:

1. **Bicep ਵਿੱਚ ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਚਾਲੂ ਕਰੋ:**

```bicep
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'myapp'
  identity: {
    type: 'SystemAssigned'  // Add this
  }
  // ... rest of configuration
}
```

2. **Storage ਤੱਕ ਪਹੁੰਚ ਦਿਓ:**

```bicep
// Get storage account reference
resource storageAccount 'Microsoft.Storage/storageAccounts@2023-01-01' existing = {
  name: storageAccountName
}

// Assign role
resource roleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(containerApp.id, 'ba92f5b4-2d11-453d-a403-e96b0029c9fe', storageAccount.id)
  scope: storageAccount
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', 'ba92f5b4-2d11-453d-a403-e96b0029c9fe')
    principalId: containerApp.identity.principalId
    principalType: 'ServicePrincipal'
  }
}
```

3. **ਐਪਲੀਕੇਸ਼ਨ ਕੋਡ ਅੱਪਡੇਟ ਕਰੋ:**

**ਪਹਿਲਾਂ (ਕਨੈਕਸ਼ਨ ਸਟ੍ਰਿੰਗ):**
```javascript
const { BlobServiceClient } = require('@azure/storage-blob');

const blobServiceClient = BlobServiceClient.fromConnectionString(
  process.env.STORAGE_CONNECTION_STRING
);
```

**ਬਾਅਦ ਵਿੱਚ (ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ):**
```javascript
const { DefaultAzureCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');

const credential = new DefaultAzureCredential();
const blobServiceClient = new BlobServiceClient(
  `https://${process.env.STORAGE_ACCOUNT_NAME}.blob.core.windows.net`,
  credential
);
```

4. **ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਅੱਪਡੇਟ ਕਰੋ:**

```bicep
env: [
  {
    name: 'STORAGE_ACCOUNT_NAME'
    value: storageAccountName  // Just the name, no secrets!
  }
  // Remove STORAGE_CONNECTION_STRING
]
```

5. **ਤੈਨਾਤ ਕਰੋ ਅਤੇ ਜਾਂਚੋ:**

```bash
# Redeploy
azd up

# Test that it still works
APP_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail -X POST "$APP_URL/upload"
```

**✅ ਸਫਲਤਾ ਦੇ ਮਾਪਦੰਡ:**
- ✅ ਐਪਲੀਕੇਸ਼ਨ ਬਿਨਾਂ ਗ਼ਲਤੀਆਂ ਦੇ ਤੈਨਾਤ ਹੁੰਦੀ ਹੈ
- ✅ Storage ਕਾਰਵਾਈਆਂ ਕੰਮ ਕਰਦੀਆਂ ਹਨ (ਅੱਪਲੋਡ, ਸੂਚੀਬੱਧ ਕਰਨਾ, ਡਾਊਨਲੋਡ)
- ✅ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਵਿੱਚ ਕੋਈ ਕਨੈਕਸ਼ਨ ਸਟ੍ਰਿੰਗ ਨਹੀਂ
- ✅ Azure Portal ਦੇ "Identity" ਬਲੇਡ ਵਿੱਚ ਪਛਾਣ ਦਿਖਾਈ ਦਿੰਦੀ ਹੈ

**ਜਾਂਚ:**

```bash
# Check managed identity is enabled
az containerapp show \
  --name myapp \
  --resource-group rg-myapp \
  --query "identity.type"
# ✅ Expected: "SystemAssigned"

# Check role assignment
az role assignment list \
  --assignee $(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv) \
  --scope /subscriptions/{sub-id}/resourceGroups/rg-myapp/providers/Microsoft.Storage/storageAccounts/mystorageaccount
# ✅ Expected: Shows "Storage Blob Data Contributor" role
```

**ਸਮਾਂ**: 20–30 ਮਿੰਟ

---

### ਅਭਿਆਸ 2: ਵਰਤੋਂਕਾਰ-ਨਿਰਧਾਰਤ ਪਛਾਣ ਨਾਲ ਕਈ ਸੇਵਾਵਾਂ ਤੱਕ ਪਹੁੰਚ ⭐⭐⭐ (ਉੱਨਤ)

**ਟੀਚਾ**: ਕਈ Container Apps ਵਿੱਚ ਸਾਂਝੀ ਵਰਤੋਂ ਲਈ ਵਰਤੋਂਕਾਰ-ਨਿਰਧਾਰਤ ਪਛਾਣ ਬਣਾਓ

**ਸਥਿਤੀ**: ਤੁਹਾਡੀਆਂ 3 ਮਾਈਕ੍ਰੋਸੇਵਾਵਾਂ ਨੂੰ ਇੱਕੋ Storage ਖਾਤੇ ਅਤੇ Key Vault ਤੱਕ ਪਹੁੰਚ ਦੀ ਲੋੜ ਹੈ।

**ਕਦਮ**:

1. **ਵਰਤੋਂਕਾਰ-ਨਿਰਧਾਰਤ ਪਛਾਣ ਬਣਾਓ:**

**ਫ਼ਾਈਲ: `infra/core/identity.bicep`**

```bicep
param name string
param location string
param tags object = {}

resource userAssignedIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: name
  location: location
  tags: tags
}

output id string = userAssignedIdentity.id
output principalId string = userAssignedIdentity.properties.principalId
output clientId string = userAssignedIdentity.properties.clientId
```

2. **ਵਰਤੋਂਕਾਰ-ਨਿਰਧਾਰਤ ਪਛਾਣ ਨੂੰ ਭੂਮਿਕਾਵਾਂ ਦਿਓ:**

```bicep
// In main.bicep
module userIdentity './core/identity.bicep' = {
  name: 'user-identity'
  scope: rg
  params: {
    name: 'id-${environmentName}'
    location: location
    tags: tags
  }
}

// Grant Storage access
resource storageRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(storageAccount.id, environmentName, 'storage-contributor')
  scope: storageAccount
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', 'ba92f5b4-2d11-453d-a403-e96b0029c9fe')
    principalId: userIdentity.outputs.principalId
    principalType: 'ServicePrincipal'
  }
}

// Grant Key Vault access
resource kvRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(keyVault.id, environmentName, 'kv-secrets-user')
  scope: keyVault
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '4633458b-17de-408a-b874-0445c86b69e6')
    principalId: userIdentity.outputs.principalId
    principalType: 'ServicePrincipal'
  }
}
```

3. **ਕਈ Container Apps ਨੂੰ ਇੱਕੋ ਪਛਾਣ ਦਿਓ:**

```bicep
resource apiGateway 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'api-gateway'
  identity: {
    type: 'UserAssigned'
    userAssignedIdentities: {
      '${userIdentity.outputs.id}': {}
    }
  }
  // ... rest of config
}

resource productService 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'product-service'
  identity: {
    type: 'UserAssigned'
    userAssignedIdentities: {
      '${userIdentity.outputs.id}': {}
    }
  }
  // ... rest of config
}

resource orderService 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'order-service'
  identity: {
    type: 'UserAssigned'
    userAssignedIdentities: {
      '${userIdentity.outputs.id}': {}
    }
  }
  // ... rest of config
}
```

4. **ਐਪਲੀਕੇਸ਼ਨ ਕੋਡ (ਸਾਰੀਆਂ ਸੇਵਾਵਾਂ ਇੱਕੋ ਪੈਟਰਨ ਵਰਤਦੀਆਂ ਹਨ):**

```javascript
const { ManagedIdentityCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');

// For user-assigned identity, specify the client ID
const credential = new ManagedIdentityCredential(
  process.env.AZURE_CLIENT_ID  // User-assigned identity client ID
);

// Alternative (choose ONE credential declaration):
// const { DefaultAzureCredential } = require('@azure/identity');
// const credential = new DefaultAzureCredential({
//   managedIdentityClientId: process.env.AZURE_CLIENT_ID
// });

const blobServiceClient = new BlobServiceClient(
  `https://${process.env.STORAGE_ACCOUNT_NAME}.blob.core.windows.net`,
  credential
);
```

ਹਰੇਕ Container App ਦਾ ਰਨਟਾਈਮ ਸੈੱਟ ਕਰੋ `AZURE_CLIENT_ID` ਨੂੰ `userIdentity.outputs.clientId` ਅਤੇ `STORAGE_ACCOUNT_NAME` Bicep ਵਿੱਚ ਆਪਣੇ ਸਟੋਰੇਜ ਨਾਮ ਵਜੋਂ ਸੈੱਟ ਕਰੋ। ਸਿਰਫ਼ ਪਛਾਣ ਨਿਰਧਾਰਤ ਕਰਨ ਜਾਂ `azd env set` ਇਹ ਰਨਟਾਈਮ ਮੁੱਲ ਕੌਂਫਿਗਰ ਨਹੀਂ ਕਰਦਾ।

5. **ਡਿਪਲੌਏ ਕਰੋ ਅਤੇ ਪੁਸ਼ਟੀ ਕਰੋ:**

```bash
azd up

# Test all services can access storage
# Replace with the actual ingress URLs reported for your three services
curl --fail -X POST "$API_GATEWAY_URL/upload"
curl --fail -X POST "$PRODUCT_SERVICE_URL/upload"
curl --fail -X POST "$ORDER_SERVICE_URL/upload"
```

**✅ ਸਫਲਤਾ ਦੇ ਮਾਪਦੰਡ:**
- ✅ 3 ਸੇਵਾਵਾਂ ਵਿੱਚ ਸਾਂਝੀ ਇੱਕ ਪਛਾਣ
- ✅ ਸਾਰੀਆਂ ਸੇਵਾਵਾਂ Storage ਅਤੇ Key Vault ਤੱਕ ਪਹੁੰਚ ਕਰ ਸਕਦੀਆਂ ਹਨ
- ✅ ਜੇ ਤੁਸੀਂ ਇੱਕ ਸੇਵਾ ਮਿਟਾ ਦਿਓ, ਤਾਂ ਵੀ ਪਛਾਣ ਕਾਇਮ ਰਹਿੰਦੀ ਹੈ
- ✅ ਇਜਾਜ਼ਤਾਂ ਦਾ ਕੇਂਦਰੀਕ੍ਰਿਤ ਪ੍ਰਬੰਧਨ

**User-Assigned Identity ਦੇ ਫ਼ਾਇਦੇ:**
- ਪ੍ਰਬੰਧਨ ਲਈ ਇੱਕੋ ਪਛਾਣ
- ਸੇਵਾਵਾਂ ਵਿੱਚ ਇੱਕੋ ਜਿਹੀਆਂ ਇਜਾਜ਼ਤਾਂ
- ਸੇਵਾ ਮਿਟਾਉਣ ਤੋਂ ਬਾਅਦ ਵੀ ਕਾਇਮ ਰਹਿੰਦੀ ਹੈ
- ਗੁੰਝਲਦਾਰ ਆਰਕੀਟੈਕਚਰ ਲਈ ਵਧੀਆ

**ਸਮਾਂ**: 30-40 ਮਿੰਟ

---

### ਅਭਿਆਸ 3: Key Vault Secret Rotation ਲਾਗੂ ਕਰੋ ⭐⭐⭐ (ਉੱਨਤ)

**ਟੀਚਾ**: ਤੀਜੀ-ਧਿਰ ਦੀਆਂ API ਕੁੰਜੀਆਂ Key Vault ਵਿੱਚ ਸਟੋਰ ਕਰੋ ਅਤੇ managed identity ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਉਹਨਾਂ ਤੱਕ ਪਹੁੰਚ ਕਰੋ

**ਦ੍ਰਿਸ਼**: ਤੁਹਾਡੀ ਐਪ ਨੂੰ ਇੱਕ ਬਾਹਰੀ API ਕਾਲ ਕਰਨੀ ਹੈ (OpenAI, Stripe, SendGrid) ਜਿਸ ਲਈ API ਕੁੰਜੀਆਂ ਲੋੜੀਂਦੀਆਂ ਹਨ।

**ਕਦਮ**:

1. **RBAC ਨਾਲ Key Vault ਬਣਾਓ:**

**ਫ਼ਾਈਲ: `infra/core/keyvault.bicep`**

```bicep
param name string
param location string
param tags object = {}

resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: name
  location: location
  tags: tags
  properties: {
    enableRbacAuthorization: true  // Use RBAC instead of access policies
    sku: {
      family: 'A'
      name: 'standard'
    }
    tenantId: subscription().tenantId
    enableSoftDelete: true
    softDeleteRetentionInDays: 90
  }
}

// Allow Container App to read secrets
output id string = keyVault.id
output name string = keyVault.name
output uri string = keyVault.properties.vaultUri
```

2. **ਰਾਜ਼ਾਂ ਨੂੰ Key Vault ਵਿੱਚ ਸਟੋਰ ਕਰੋ:**

```bash
# Get Key Vault name
KV_NAME=$(azd env get-value AZURE_KEY_VAULT_NAME)

# Store third-party API keys
az keyvault secret set \
  --vault-name $KV_NAME \
  --name "OpenAI-ApiKey" \
  --value "sk-proj-xxxxxxxxxxxxx"

az keyvault secret set \
  --vault-name $KV_NAME \
  --name "Stripe-ApiKey" \
  --value "sk_live_xxxxxxxxxxxxx"

az keyvault secret set \
  --vault-name $KV_NAME \
  --name "SendGrid-ApiKey" \
  --value "SG.xxxxxxxxxxxxx"
```

3. **ਰਾਜ਼ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ ਐਪਲੀਕੇਸ਼ਨ ਕੋਡ:**

**ਫ਼ਾਈਲ: `src/config.js`**

```javascript
const { DefaultAzureCredential } = require('@azure/identity');
const { SecretClient } = require('@azure/keyvault-secrets');

class Config {
  constructor() {
    this.credential = new DefaultAzureCredential();
    this.secretClient = new SecretClient(
      `https://${process.env.AZURE_KEY_VAULT_NAME}.vault.azure.net`,
      this.credential
    );
    this.cache = {};
  }

  async getSecret(secretName) {
    // Check cache first
    if (this.cache[secretName]) {
      return this.cache[secretName];
    }

    try {
      const secret = await this.secretClient.getSecret(secretName);
      this.cache[secretName] = secret.value;
      console.log(`✅ Retrieved secret: ${secretName}`);
      return secret.value;
    } catch (error) {
      console.error(`❌ Failed to get secret ${secretName}:`, error.message);
      throw error;
    }
  }

  async getOpenAIKey() {
    return this.getSecret('OpenAI-ApiKey');
  }

  async getStripeKey() {
    return this.getSecret('Stripe-ApiKey');
  }

  async getSendGridKey() {
    return this.getSecret('SendGrid-ApiKey');
  }
}

module.exports = new Config();
```

4. **ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਰਾਜ਼ ਵਰਤੋ:**

**ਫ਼ਾਈਲ: `src/app.js`**

ਇਹ **ਬਦਲਿਆ ਹੋਇਆ ਐਪਲੀਕੇਸ਼ਨ ਫ੍ਰੈਗਮੈਂਟ** ਲੋੜੀਂਦਾ ਹੈ `npm install openai`ਇੱਕ ਅਸਲ ਤੀਜੀ-ਧਿਰ ਦੀ ਕੁੰਜੀ, ਪਹੁੰਚਯੋਗ ਮਾਡਲ ਅਤੇ ਤੁਹਾਡੇ ਚੱਲ ਰਹੇ ਪ੍ਰੋਜੈਕਟ ਦਾ ਇੰਫਰਾਸਟਰਕਚਰ। ਇਹ OpenAI ਨੂੰ ਸਿੱਧਾ ਕਾਲ ਕਰਦਾ ਹੈ, Azure OpenAI deployment ਨੂੰ ਨਹੀਂ। ਹੇਠਾਂ ਦਿੱਤੀਆਂ placeholder ਕੁੰਜੀਆਂ ਕਿਸੇ ਬੇਨਤੀ ਨੂੰ ਅਧਿਕਾਰਤ ਨਹੀਂ ਕਰਦੀਆਂ।

```javascript
const express = require('express');
const config = require('./config');
const { OpenAI } = require('openai');

const app = express();

// Initialize OpenAI with key from Key Vault
let openaiClient;

async function initializeServices() {
  const openaiKey = await config.getOpenAIKey();
  openaiClient = new OpenAI({ apiKey: openaiKey });
  console.log('✅ Services initialized with secrets from Key Vault');
}

app.post('/chat', async (req, res) => {
  try {
    const completion = await openaiClient.chat.completions.create({
      model: 'gpt-4.1',
      messages: [{ role: 'user', content: 'Hello!' }]
    });
    
    res.json({
      response: completion.choices[0].message.content,
      authentication: 'Key from Key Vault via Managed Identity'
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Start listening only after initialization succeeds.
initializeServices().then(() => {
  app.listen(3000, () => console.log('Key Vault demo running'));
}).catch(error => {
  console.error('Initialization failed:', error.message);
  process.exitCode = 1;
});
```

5. **ਡਿਪਲੌਏ ਕਰੋ ਅਤੇ ਟੈਸਟ ਕਰੋ:**

```bash
azd up

# Test that API keys work
curl -X POST https://myapp.azurecontainerapps.io/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello AI"}'
```

**✅ ਸਫਲਤਾ ਦੇ ਮਾਪਦੰਡ:**
- ✅ ਕੋਡ ਜਾਂ ਵਾਤਾਵਰਣ ਵੈਰੀਏਬਲਾਂ ਵਿੱਚ ਕੋਈ API ਕੁੰਜੀਆਂ ਨਹੀਂ
- ✅ ਐਪਲੀਕੇਸ਼ਨ Key Vault ਤੋਂ ਕੁੰਜੀਆਂ ਪ੍ਰਾਪਤ ਕਰਦੀ ਹੈ
- ✅ ਤੀਜੀ-ਧਿਰ ਦੇ APIs ਸਹੀ ਤਰ੍ਹਾਂ ਕੰਮ ਕਰਦੇ ਹਨ
- ✅ ਕੋਡ ਵਿੱਚ ਤਬਦੀਲੀਆਂ ਕੀਤੇ ਬਿਨਾਂ ਕੁੰਜੀਆਂ ਬਦਲ ਸਕਦੇ ਹੋ

**ਕਿਸੇ ਰਾਜ਼ ਦੀ ਕੁੰਜੀ ਬਦਲੋ:**

```bash
# Update secret in Key Vault
az keyvault secret set \
  --vault-name $KV_NAME \
  --name "OpenAI-ApiKey" \
  --value "sk-proj-NEW_KEY_HERE"

# Find the active revision name, then restart it to clear the in-process cache
az containerapp revision list --name myapp --resource-group rg-myapp --output table
az containerapp revision restart \
  --name myapp \
  --resource-group rg-myapp \
  --revision "<active-revision-name>"
```

**ਸਮਾਂ**: 25-35 ਮਿੰਟ

---

## ਗਿਆਨ ਜਾਂਚ

### 1. ਪ੍ਰਮਾਣੀਕਰਨ ਪੈਟਰਨ ✓

ਆਪਣੀ ਸਮਝ ਪਰਖੋ:

- [ ] **ਪ੍ਰ1**: ਪ੍ਰਮਾਣੀਕਰਨ ਦੇ ਤਿੰਨ ਮੁੱਖ ਪੈਟਰਨ ਕਿਹੜੇ ਹਨ? 
  - **ਉ**: Connection strings (ਪੁਰਾਣਾ), Key Vault references (ਤਬਦੀਲੀ ਵਾਲਾ), Managed Identity (ਸਭ ਤੋਂ ਵਧੀਆ)

- [ ] **ਪ੍ਰ2**: Managed identity, connection strings ਨਾਲੋਂ ਬਿਹਤਰ ਕਿਉਂ ਹੈ?
  - **ਉ**: ਕੋਡ ਵਿੱਚ ਕੋਈ ਰਾਜ਼ ਨਹੀਂ, ਆਟੋਮੈਟਿਕ ਰੋਟੇਸ਼ਨ, ਪੂਰਾ ਆਡਿਟ ਟ੍ਰੇਲ, RBAC ਇਜਾਜ਼ਤਾਂ

- [ ] **ਪ੍ਰ3**: System-assigned ਦੀ ਬਜਾਏ user-assigned identity ਕਦੋਂ ਵਰਤੋਗੇ?
  - **ਉ**: ਜਦੋਂ ਕਈ ਸਰੋਤਾਂ ਵਿੱਚ ਪਛਾਣ ਸਾਂਝੀ ਕਰਨੀ ਹੋਵੇ ਜਾਂ ਪਛਾਣ ਦਾ ਜੀਵਨ-ਚੱਕਰ ਸਰੋਤ ਦੇ ਜੀਵਨ-ਚੱਕਰ ਤੋਂ ਸੁਤੰਤਰ ਹੋਵੇ

**ਅਮਲੀ ਪੁਸ਼ਟੀ:**
```bash
# Check what type of identity your app uses
az containerapp show \
  --name myapp \
  --resource-group rg-myapp \
  --query "identity.type"

# List all role assignments for the identity
az role assignment list \
  --assignee $(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv)
```

---

### 2. RBAC ਅਤੇ ਇਜਾਜ਼ਤਾਂ ✓

ਆਪਣੀ ਸਮਝ ਪਰਖੋ:

- [ ] **ਪ੍ਰ1**: "Storage Blob Data Contributor" ਦੀ role ID ਕੀ ਹੈ?
  - **ਉ**: `ba92f5b4-2d11-453d-a403-e96b0029c9fe`

- [ ] **ਪ੍ਰ2**: "Key Vault Secrets User" ਕਿਹੜੀਆਂ ਇਜਾਜ਼ਤਾਂ ਦਿੰਦਾ ਹੈ?
  - **ਉ**: ਰਾਜ਼ਾਂ ਤੱਕ ਸਿਰਫ਼ ਪੜ੍ਹਨ ਦੀ ਪਹੁੰਚ (ਬਣਾ, ਅੱਪਡੇਟ ਜਾਂ ਮਿਟਾ ਨਹੀਂ ਸਕਦਾ)

- [ ] **ਪ੍ਰ3**: Container App ਨੂੰ Azure SQL ਤੱਕ ਪਹੁੰਚ ਕਿਵੇਂ ਦਿੰਦੇ ਹੋ?
  - **ਉ**: Microsoft Entra ਪ੍ਰਮਾਣੀਕਰਨ ਕੌਂਫਿਗਰ ਕਰੋ, ਪਛਾਣ ਨੂੰ ਡਾਟਾਬੇਸ ਯੂਜ਼ਰ ਵਜੋਂ ਬਣਾਓ ਅਤੇ ਲੋੜੀਂਦੀਆਂ SQL ਇਜਾਜ਼ਤਾਂ ਦਿਓ। "SQL DB Contributor" ਸਿਰਫ਼ Azure ਸਰੋਤਾਂ ਦਾ ਪ੍ਰਬੰਧਨ ਕਰਦਾ ਹੈ; ਇਹ ਪੁੱਛਗਿੱਛਾਂ ਨੂੰ ਅਧਿਕਾਰਤ ਨਹੀਂ ਕਰਦਾ।

**ਅਮਲੀ ਪੁਸ਼ਟੀ:**
```bash
# Find specific role
az role definition list --name "Storage Blob Data Contributor"

# Check what roles are assigned to your identity
PRINCIPAL_ID=$(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv)
az role assignment list --assignee $PRINCIPAL_ID --output table
```

---

### 3. Key Vault ਏਕੀਕਰਨ ✓

ਆਪਣੀ ਸਮਝ ਪਰਖੋ:

- [ ] **ਪ੍ਰ1**: Access policies ਦੀ ਬਜਾਏ Key Vault ਲਈ RBAC ਕਿਵੇਂ ਚਾਲੂ ਕਰਦੇ ਹੋ?
  - **ਉ**: Bicep ਵਿੱਚ `enableRbacAuthorization: true` ਸੈੱਟ ਕਰੋ

- [ ] **ਪ੍ਰ2**: Managed identity ਪ੍ਰਮਾਣੀਕਰਨ ਕਿਹੜੀ Azure SDK ਲਾਇਬ੍ਰੇਰੀ ਸੰਭਾਲਦੀ ਹੈ?
  - **ਉ**: `@azure/identity` ਦੇ ਨਾਲ `DefaultAzureCredential` ਕਲਾਸ

- [ ] **ਪ੍ਰ3**: Key Vault ਦੇ ਰਾਜ਼ ਕੈਸ਼ ਵਿੱਚ ਕਿੰਨਾ ਸਮਾਂ ਰਹਿੰਦੇ ਹਨ?
  - **ਉ**: ਐਪਲੀਕੇਸ਼ਨ 'ਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ; ਆਪਣੀ ਕੈਸ਼ਿੰਗ ਰਣਨੀਤੀ ਲਾਗੂ ਕਰੋ

**ਅਮਲੀ ਪੁਸ਼ਟੀ:**
```bash
# Test Key Vault access
az keyvault secret show \
  --vault-name $KV_NAME \
  --name "OpenAI-ApiKey" \
  --query "{name:name,enabled:attributes.enabled}"

# Check RBAC is enabled
az keyvault show \
  --name $KV_NAME \
  --query "properties.enableRbacAuthorization"
# ✅ Expected: true
```

---

## ਸੁਰੱਖਿਆ ਦੇ ਸਭ ਤੋਂ ਵਧੀਆ ਅਮਲ

### ✅ ਕਰੋ:

1. **ਉਤਪਾਦਨ ਵਿੱਚ ਹਮੇਸ਼ਾ managed identity ਵਰਤੋ**
   ```bicep
   identity: {
     type: 'SystemAssigned'
   }
   ```

2. **ਘੱਟੋ-ਘੱਟ ਲੋੜੀਂਦੀਆਂ ਇਜਾਜ਼ਤਾਂ ਵਾਲੀਆਂ RBAC roles ਵਰਤੋ**
   - ਜਿੱਥੇ ਸੰਭਵ ਹੋਵੇ "Reader" roles ਵਰਤੋ
   - ਜਦੋਂ ਤੱਕ ਲੋੜੀਂਦਾ ਨਾ ਹੋਵੇ, "Owner" ਜਾਂ "Contributor" ਤੋਂ ਬਚੋ

3. **ਤੀਜੀ-ਧਿਰ ਦੀਆਂ ਕੁੰਜੀਆਂ Key Vault ਵਿੱਚ ਸਟੋਰ ਕਰੋ**
   ```javascript
   const apiKey = await secretClient.getSecret('ThirdPartyApiKey');
   ```

4. **ਆਡਿਟ ਲੌਗਿੰਗ ਚਾਲੂ ਕਰੋ** (ਅਧੂਰਾ resource fragment; ਇਸਨੂੰ ਆਪਣੇ vault ਅਤੇ workspace ਦੇ ਐਲਾਨਾਂ ਨਾਲ ਜੋੜੋ)
   ```bicep
   resource vaultDiagnostics 'Microsoft.Insights/diagnosticSettings@2021-05-01-preview' = {
     name: 'vault-audit'
     scope: keyVault
     properties: {
       workspaceId: logAnalytics.id
       logs: [{ category: 'AuditEvent', enabled: true }]
     }
   }
   ```

5. **dev ਲਈ ਵੱਖਰੀਆਂ ਪਛਾਣਾਂ ਵਰਤੋ/staging/prod**
   ```bash
   azd env new dev
   azd env new staging
   azd env new prod
   ```

6. **ਰਾਜ਼ਾਂ ਨੂੰ ਨਿਯਮਿਤ ਤੌਰ 'ਤੇ ਬਦਲੋ**
   - Key Vault ਦੇ ਰਾਜ਼ਾਂ ਲਈ ਮਿਆਦ ਪੁੱਗਣ ਦੀਆਂ ਤਾਰੀਖਾਂ ਸੈੱਟ ਕਰੋ
   - Azure Functions ਨਾਲ ਰੋਟੇਸ਼ਨ ਆਟੋਮੈਟਿਕ ਕਰੋ

### ❌ ਨਾ ਕਰੋ:

1. **ਕਦੇ ਵੀ ਰਾਜ਼ਾਂ ਨੂੰ ਕੋਡ ਵਿੱਚ ਸਿੱਧਾ ਨਾ ਲਿਖੋ**
   ```javascript
   // ❌ BAD
   const apiKey = "sk-proj-xxxxxxxxxxxxx";
   ```

2. **ਉਤਪਾਦਨ ਵਿੱਚ connection strings ਨਾ ਵਰਤੋ**
   ```javascript
   // ❌ BAD
   BlobServiceClient.fromConnectionString(process.env.STORAGE_CONNECTION_STRING)
   ```

3. **ਹੱਦ ਤੋਂ ਵੱਧ ਇਜਾਜ਼ਤਾਂ ਨਾ ਦਿਓ**
   ```bicep
   // ❌ BAD - too much access
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8e3af657-a8ff-443c-a75c-2fe8c4bcb635')
   
   // ✅ GOOD - least privilege
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '2a2b9908-6ea1-4ae2-8e65-a410df84e7d1')
   ```

4. **ਰਾਜ਼ਾਂ ਨੂੰ ਲੌਗ ਨਾ ਕਰੋ**
   ```javascript
   // ❌ BAD
   console.log('API Key:', apiKey);
   
   // ✅ GOOD
   console.log('API Key retrieved successfully');
   ```

5. **ਵੱਖ-ਵੱਖ ਵਾਤਾਵਰਣਾਂ ਵਿੱਚ ਉਤਪਾਦਨ ਦੀਆਂ ਪਛਾਣਾਂ ਸਾਂਝੀਆਂ ਨਾ ਕਰੋ**
   ```bicep
   // ❌ BAD - same identity for dev and prod
   // ✅ GOOD - separate identities per environment
   ```

---

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ ਗਾਈਡ

### ਸਮੱਸਿਆ: Azure Storage ਤੱਕ ਪਹੁੰਚ ਵੇਲੇ "Unauthorized"

**ਲੱਛਣ:**
```
Error: Unauthorized (403)
AuthorizationPermissionMismatch: This request is not authorized to perform this operation
```

**ਜਾਂਚ:**

```bash
# Check if managed identity is enabled
az containerapp show \
  --name myapp \
  --resource-group rg-myapp \
  --query "identity.type"
# ✅ Expected: "SystemAssigned" or "UserAssigned"

# Check role assignments
PRINCIPAL_ID=$(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv)
az role assignment list --assignee $PRINCIPAL_ID

# Expected: Should see "Storage Blob Data Contributor" or similar role
```

**ਹੱਲ:**

1. **ਸਹੀ RBAC role ਦਿਓ:**
```bash
STORAGE_ID=$(az storage account show --name mystorageaccount --resource-group rg-myapp --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Storage Blob Data Contributor" \
  --scope $STORAGE_ID
```

2. **ਲਾਗੂ ਹੋਣ ਲਈ ਉਡੀਕੋ (ਇਸ ਵਿੱਚ 5-10 ਮਿੰਟ ਲੱਗ ਸਕਦੇ ਹਨ):**
```bash
# Check role assignment status
az role assignment list --assignee $PRINCIPAL_ID --scope $STORAGE_ID
```

3. **ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਐਪਲੀਕੇਸ਼ਨ ਕੋਡ ਸਹੀ credential ਵਰਤਦਾ ਹੈ:**
```javascript
// Make sure you're using DefaultAzureCredential
const credential = new DefaultAzureCredential();
```

---

### ਸਮੱਸਿਆ: Key Vault ਤੱਕ ਪਹੁੰਚ ਮਨ੍ਹਾਂ ਹੈ

**ਲੱਛਣ:**
```
Error: Forbidden (403)
The user, group or application does not have secrets get permission
```

**ਜਾਂਚ:**

```bash
# Check Key Vault RBAC is enabled
az keyvault show \
  --name $KV_NAME \
  --query "properties.enableRbacAuthorization"
# ✅ Expected: true

# Check role assignments
az role assignment list \
  --assignee $PRINCIPAL_ID \
  --scope /subscriptions/{sub-id}/resourceGroups/rg-myapp/providers/Microsoft.KeyVault/vaults/$KV_NAME
```

**ਹੱਲ:**

1. **Key Vault 'ਤੇ RBAC ਚਾਲੂ ਕਰੋ:**
```bash
az keyvault update \
  --name $KV_NAME \
  --enable-rbac-authorization true
```

2. **Key Vault Secrets User role ਦਿਓ:**
```bash
KV_ID=$(az keyvault show --name $KV_NAME --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Key Vault Secrets User" \
  --scope $KV_ID
```

---

### ਸਮੱਸਿਆ: DefaultAzureCredential ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਅਸਫਲ ਹੁੰਦਾ ਹੈ

**ਲੱਛਣ:**
```
Error: DefaultAzureCredential failed to retrieve a token
CredentialUnavailableError: No credential available
```

**ਜਾਂਚ:**

```bash
# Check if you're logged in
az account show

# Check Azure CLI authentication
az ad signed-in-user show
```

**ਹੱਲ:**

1. **Azure CLI ਵਿੱਚ ਸਾਈਨ ਇਨ ਕਰੋ:**
```bash
az login
```

2. **Azure subscription ਸੈੱਟ ਕਰੋ:**
```bash
az account set --subscription "Your Subscription Name"
```

3. **ਸਥਾਨਕ ਵਿਕਾਸ ਲਈ ਵਾਤਾਵਰਣ ਵੈਰੀਏਬਲ ਵਰਤੋ:**
```bash
export AZURE_TENANT_ID="your-tenant-id"
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
```

4. **ਜਾਂ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਵੱਖਰਾ credential ਵਰਤੋ:**
```javascript
const { DefaultAzureCredential, AzureCliCredential } = require('@azure/identity');

// Use AzureCliCredential for local dev
const credential = process.env.NODE_ENV === 'production' 
  ? new DefaultAzureCredential()
  : new AzureCliCredential();
```

---

### ਸਮੱਸਿਆ: Role assignment ਲਾਗੂ ਹੋਣ ਵਿੱਚ ਬਹੁਤ ਸਮਾਂ ਲੈਂਦੀ ਹੈ

**ਲੱਛਣ:**
- Role ਸਫਲਤਾਪੂਰਵਕ ਦਿੱਤੀ ਗਈ
- ਫਿਰ ਵੀ 403 ਤਰੁੱਟੀਆਂ ਆ ਰਹੀਆਂ ਹਨ
- ਕਦੇ-ਕਦੇ ਪਹੁੰਚ ਮਿਲਦੀ ਹੈ (ਕਈ ਵਾਰ ਕੰਮ ਕਰਦਾ ਹੈ, ਕਈ ਵਾਰ ਨਹੀਂ)

**ਵਿਆਖਿਆ:**
Azure RBAC ਤਬਦੀਲੀਆਂ ਨੂੰ ਵਿਸ਼ਵ ਪੱਧਰ 'ਤੇ ਲਾਗੂ ਹੋਣ ਵਿੱਚ 5-10 ਮਿੰਟ ਲੱਗ ਸਕਦੇ ਹਨ।

**ਹੱਲ:**

```bash
# Wait and retry
echo "Waiting for RBAC propagation..."
sleep 300  # Wait 5 minutes

# Test access
curl --fail -X POST "$APP_URL/upload"

# If still failing, restart the app
az containerapp revision restart \
  --name myapp \
  --resource-group rg-myapp \
  --revision "<active-revision-name>"
```

---

## ਲਾਗਤ ਸੰਬੰਧੀ ਵਿਚਾਰ

### Managed Identity ਦੀਆਂ ਲਾਗਤਾਂ

| ਸਰੋਤ | ਲਾਗਤ |
|----------|------|
| **Managed Identity** | 🆓 **ਮੁਫ਼ਤ** - ਕੋਈ ਖਰਚਾ ਨਹੀਂ |
| **RBAC Role Assignments** | 🆓 **ਮੁਫ਼ਤ** - ਕੋਈ ਖਰਚਾ ਨਹੀਂ |
| **Microsoft Entra ID Token ਬੇਨਤੀਆਂ** | 🆓 **ਮੁਫ਼ਤ** - ਸ਼ਾਮਲ ਹੈ |
| **Key Vault ਓਪਰੇਸ਼ਨ** | $10,000 ਓਪਰੇਸ਼ਨਾਂ ਲਈ 0.03 |
| **Key Vault ਰਾਜ਼ਾਂ ਦੀ ਸਟੋਰੇਜ** | ਮੌਜੂਦਾ ਕੀਮਤਾਂ ਜਾਂਚੋ; ਪ੍ਰਤੀ ਰਾਜ਼ ਮਹੀਨਾਵਾਰ ਸਟੋਰੇਜ ਫੀਸ ਮੰਨ ਕੇ ਨਾ ਚੱਲੋ |

**Managed identity ਨਾਲ ਪੈਸੇ ਬਚਦੇ ਹਨ, ਕਿਉਂਕਿ ਇਹ:**
- ✅ ਸੇਵਾ-ਤੋਂ-ਸੇਵਾ ਪ੍ਰਮਾਣੀਕਰਨ ਲਈ Key Vault ਓਪਰੇਸ਼ਨ ਖਤਮ ਕਰਦੀ ਹੈ
- ✅ ਸੁਰੱਖਿਆ ਘਟਨਾਵਾਂ ਘਟਾਉਂਦੀ ਹੈ (ਕੋਈ ਲੀਕ ਹੋਏ credentials ਨਹੀਂ)
- ✅ ਸੰਚਾਲਕੀ ਬੋਝ ਘਟਾਉਂਦੀ ਹੈ (ਹੱਥੀਂ ਰੋਟੇਸ਼ਨ ਦੀ ਲੋੜ ਨਹੀਂ)

ਐਪਲੀਕੇਸ਼ਨ ਦੀਆਂ ਬੇਨਤੀਆਂ ਦੀ ਗਿਣਤੀ, Key Vault ਓਪਰੇਸ਼ਨਾਂ ਦੀ ਗਿਣਤੀ ਦੇ ਬਰਾਬਰ ਨਹੀਂ ਹੁੰਦੀ: ਕੈਸ਼ਿੰਗ ਅਤੇ ਰੋਟੇਸ਼ਨ ਦੇ ਤਰੀਕੇ ਰਾਜ਼ ਪੜ੍ਹਨ ਦੀ ਲਾਗਤ ਤੈਅ ਕਰਦੇ ਹਨ। ਪਛਾਣ ਨਾਲ ਕੰਪਿਊਟ/ਅਤੇ ਸਟੋਰੇਜ ਦੇ ਖਰਚੇ ਖਤਮ ਨਹੀਂ ਹੁੰਦੇ। ਵੇਖੋ [Key Vault ਦੀਆਂ ਕੀਮਤਾਂ](https://azure.microsoft.com/pricing/details/key-vault/) ਅਤੇ ਆਪਣੇ ਖੇਤਰ ਲਈ Azure Pricing Calculator ਵਰਤੋ; ਸਿਰਫ਼ ਬੇਨਤੀਆਂ ਦੀ ਗਿਣਤੀ ਦੇ ਆਧਾਰ 'ਤੇ ਮਹੀਨਾਵਾਰ ਬਚਤ ਦਾ ਅੰਦਾਜ਼ਾ ਨਾ ਲਗਾਓ।

---

## ਹੋਰ ਜਾਣੋ

### ਅਧਿਕਾਰਤ ਦਸਤਾਵੇਜ਼
- [Azure Managed Identity](https://learn.microsoft.com/entra/identity/managed-identities-azure-resources/overview)
- [Azure RBAC](https://learn.microsoft.com/azure/role-based-access-control/overview)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/overview)
- [DefaultAzureCredential](https://learn.microsoft.com/dotnet/api/azure.identity.defaultazurecredential)

### SDK ਦਸਤਾਵੇਜ਼
- [@azure/identity (Node.js)](https://www.npmjs.com/package/@azure/identity)
- [Azure.Identity (C#)](https://www.nuget.org/packages/Azure.Identity/)
- [azure-identity (Python)](https://pypi.org/project/azure-identity/)

### ਇਸ ਕੋਰਸ ਵਿੱਚ ਅਗਲੇ ਕਦਮ
- ← ਪਿਛਲਾ: [ਕੌਂਫਿਗਰੇਸ਼ਨ ਪ੍ਰਬੰਧਨ](configuration.md)
- → ਅਗਲਾ: [Infrastructure as Code](../chapter-04-infrastructure/README.md)
- 🏠 [ਕੋਰਸ ਦਾ ਮੁੱਖ ਪੰਨਾ](../../README.md)

### ਸੰਬੰਧਿਤ ਉਦਾਹਰਨਾਂ
- [Microsoft Foundry Models Chat ਉਦਾਹਰਨ](../../../../examples/azure-openai-chat) - Microsoft Foundry Models ਲਈ managed identity ਵਰਤਦਾ ਹੈ
- [Microservices ਉਦਾਹਰਨ](../../../../examples/microservices) - ਕਈ ਸੇਵਾਵਾਂ ਲਈ ਪ੍ਰਮਾਣੀਕਰਨ ਦੇ ਪੈਟਰਨ

---

## ਸਾਰ

**ਤੁਸੀਂ ਸਿੱਖਿਆ:**
- ✅ ਪ੍ਰਮਾਣੀਕਰਨ ਦੇ ਤਿੰਨ ਪੈਟਰਨ (connection strings, Key Vault, managed identity)
- ✅ AZD ਵਿੱਚ managed identity ਨੂੰ ਚਾਲੂ ਅਤੇ ਕੌਂਫਿਗਰ ਕਰਨਾ
- ✅ Azure ਸੇਵਾਵਾਂ ਲਈ RBAC role assignments
- ✅ ਤੀਜੀ-ਧਿਰ ਦੇ ਰਾਜ਼ਾਂ ਲਈ Key Vault ਏਕੀਕਰਨ
- ✅ User-assigned ਅਤੇ system-assigned ਪਛਾਣਾਂ
- ✅ ਸੁਰੱਖਿਆ ਦੇ ਸਭ ਤੋਂ ਵਧੀਆ ਅਮਲ ਅਤੇ ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

**ਮੁੱਖ ਗੱਲਾਂ:**
1. **ਉਤਪਾਦਨ ਵਿੱਚ ਹਮੇਸ਼ਾ managed identity ਵਰਤੋ** - ਕੋਈ ਰਾਜ਼ ਨਹੀਂ, ਆਟੋਮੈਟਿਕ ਰੋਟੇਸ਼ਨ
2. **ਘੱਟੋ-ਘੱਟ ਲੋੜੀਂਦੀਆਂ ਇਜਾਜ਼ਤਾਂ ਵਾਲੀਆਂ RBAC roles ਵਰਤੋ** - ਸਿਰਫ਼ ਲੋੜੀਂਦੀਆਂ ਇਜਾਜ਼ਤਾਂ ਦਿਓ
3. **ਤੀਜੀ-ਧਿਰ ਦੀਆਂ ਕੁੰਜੀਆਂ Key Vault ਵਿੱਚ ਸਟੋਰ ਕਰੋ** - ਰਾਜ਼ਾਂ ਦਾ ਕੇਂਦਰੀਕ੍ਰਿਤ ਪ੍ਰਬੰਧਨ
4. **ਹਰੇਕ ਵਾਤਾਵਰਣ ਲਈ ਵੱਖਰੀ ਪਛਾਣ ਰੱਖੋ** - dev, staging, prod ਨੂੰ ਅਲੱਗ ਰੱਖੋ
5. **ਆਡਿਟ ਲੌਗਿੰਗ ਚਾਲੂ ਕਰੋ** - ਪਤਾ ਲਗਾਓ ਕਿ ਕਿਸ ਨੇ ਕੀ ਪਹੁੰਚਿਆ

**ਅਗਲੇ ਕਦਮ:**
1. ਉੱਪਰ ਦਿੱਤੇ ਅਮਲੀ ਅਭਿਆਸ ਪੂਰੇ ਕਰੋ
2. ਕਿਸੇ ਮੌਜੂਦਾ ਐਪ ਨੂੰ connection strings ਤੋਂ managed identity 'ਤੇ ਮਾਈਗਰੇਟ ਕਰੋ
3. ਸ਼ੁਰੂਆਤੀ ਡਿਪਲੌਇਮੈਂਟ ਪ੍ਰਵਾਹ ਮੁੜ ਵੇਖੋ: [ਪਹਿਲਾ ਪ੍ਰੋਜੈਕਟ](../chapter-01-foundation/first-project.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->