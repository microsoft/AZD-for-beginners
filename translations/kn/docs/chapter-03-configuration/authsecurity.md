# ದೃಢೀಕರಣ ಮಾದರಿಗಳು ಮತ್ತು ನಿರ್ವಹಿತ ಗುರುತು

⏱️ **ಅಂದಾಜು ಸಮಯ**: ಓದಲು 45–60 ನಿಮಿಷಗಳು; ಅಭ್ಯಾಸಗಳನ್ನು ಸಂಯೋಜಿಸಲು ಹೆಚ್ಚುವರಿ ಸಮಯ ಮೀಸಲಿಡಿ | 💰 **ವೆಚ್ಚದ ಪರಿಣಾಮ**: ಗುರುತು/RBAC ಉಚಿತ; ನಿಯೋಜಿಸಲಾದ ಕಂಪ್ಯೂಟ್, ಸಂಗ್ರಹಣೆ ಮತ್ತು Key Vault ಗೆ ಶುಲ್ಕ ವಿಧಿಸಲಾಗುತ್ತದೆ | ⭐ **ಸಂಕೀರ್ಣತೆ**: ಮಧ್ಯಂತರ

> ಪರಿಶೀಲಿಸಿದ ದಿನಾಂಕ `azd 1.37.2` (ನವೆಂಬರ್ 2026). ಈ ಪಾಠದಲ್ಲಿ **ಸಂಪೂರ್ಣವಾಗಿ ಡೌನ್‌ಲೋಡ್ ಮಾಡಬಹುದಾದ ಟೆಂಪ್ಲೇಟ್ ಅಲ್ಲದ, ಉದಾಹರಣಾರ್ಥ ಸಂಯೋಜನಾ ತುಣುಕುಗಳಿವೆ `secure-app` ಟೆಂಪ್ಲೇಟ್**. ಉಲ್ಲೇಖಿಸಲಾದ ಫೈಲ್‌ಗಳನ್ನು ರಚಿಸಿ, ಹೊಂದಾಣಿಕೆಯ ಮೂಲಸೌಕರ್ಯ ಒದಗಿಸಿ ಮತ್ತು ನಿಯೋಜಿಸುವ ಮೊದಲು ಪ್ಲೇಸ್‌ಹೋಲ್ಡರ್‌ಗಳನ್ನು ಬದಲಾಯಿಸಿ. ಪರಿಶೀಲನೆಯ ಸಮಯದಲ್ಲಿ ಯಾವುದೇ Azure ಸಂಪನ್ಮೂಲಗಳನ್ನು ಒದಗಿಸಲಾಗಿಲ್ಲ.

**📚 ಕಲಿಕಾ ಮಾರ್ಗ:**
- ← ಹಿಂದಿನದು: [ಸಂರಚನೆ ನಿರ್ವಹಣೆ](configuration.md) - ಪರಿಸರ ಚರಗಳು ಮತ್ತು ರಹಸ್ಯಗಳ ನಿರ್ವಹಣೆ
- 🎯 **ನೀವು ಇಲ್ಲಿದ್ದೀರಿ**: ದೃಢೀಕರಣ ಮತ್ತು ಭದ್ರತೆ (ನಿರ್ವಹಿತ ಗುರುತು, Key Vault, ಸುರಕ್ಷಿತ ಮಾದರಿಗಳು)
- → ಮುಂದಿನದು: [ಕೋಡ್‌ನಂತೆ ಮೂಲಸೌಕರ್ಯ](../chapter-04-infrastructure/README.md) - ಸಂಪನ್ಮೂಲಗಳನ್ನು ಒದಗಿಸಿ ಮತ್ತು ನಿಯೋಜಿಸಿ
- 🏠 [ಕೋರ್ಸ್ ಮುಖಪುಟ](../../README.md)

---

## ನೀವು ಏನು ಕಲಿಯುವಿರಿ

ಈ ಪಾಠವನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನೀವು:
- Azure ದೃಢೀಕರಣ ಮಾದರಿಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವಿರಿ (ಕೀಗಳು, ಸಂಪರ್ಕ ಸ್ಟ್ರಿಂಗ್‌ಗಳು, ನಿರ್ವಹಿತ ಗುರುತು)
- ಅಳವಡಿಸುವಿರಿ **ನಿರ್ವಹಿತ ಗುರುತು** ಪಾಸ್‌ವರ್ಡ್‌ರಹಿತ ದೃಢೀಕರಣಕ್ಕಾಗಿ
- ಇದರೊಂದಿಗೆ ರಹಸ್ಯಗಳನ್ನು ಸುರಕ್ಷಿತಗೊಳಿಸುವಿರಿ **Azure Key Vault** ಸಂಯೋಜನೆ
- ಸಂರಚಿಸುವಿರಿ **ಪಾತ್ರ-ಆಧಾರಿತ ಪ್ರವೇಶ ನಿಯಂತ್ರಣ (RBAC)** AZD ನಿಯೋಜನೆಗಳಿಗಾಗಿ
- Container Apps ಮತ್ತು Azure ಸೇವೆಗಳಲ್ಲಿ ಭದ್ರತೆಯ ಉತ್ತಮ ಅಭ್ಯಾಸಗಳನ್ನು ಅನುಸರಿಸಿ
- ಕೀ-ಆಧಾರಿತದಿಂದ ಗುರುತು-ಆಧಾರಿತ ದೃಢೀಕರಣಕ್ಕೆ ವಲಸೆ ಮಾಡಿ

## ನಿರ್ವಹಿತ ಗುರುತು ಏಕೆ ಮುಖ್ಯ

### ಸಮಸ್ಯೆ: ಸಾಂಪ್ರದಾಯಿಕ ದೃಢೀಕರಣ

**ನಿರ್ವಹಿತ ಗುರುತಿಗೆ ಮೊದಲು:**
```javascript
// ❌ SECURITY RISK: Hardcoded secrets in code
const connectionString = "Server=mydb.database.windows.net;User=admin;Password=P@ssw0rd123";
const storageKey = "xK7mN9pQ2wR5tY8uI0oP3aS6dF1gH4jK...";
const cosmosKey = "C2x7B9n4M1p8Q5w3E6r0T2y5U8i1O4p7...";
```

**ಸಮಸ್ಯೆಗಳು:**
- 🔴 **ಬಹಿರಂಗಗೊಂಡ ರಹಸ್ಯಗಳು** ಕೋಡ್, ಸಂರಚನಾ ಫೈಲ್‌ಗಳು ಮತ್ತು ಪರಿಸರ ಚರಗಳಲ್ಲಿ
- 🔴 **ರುಜುವಾತುಗಳ ತಿರುಗಾವಣೆ** ಕೋಡ್ ಬದಲಾವಣೆಗಳು ಮತ್ತು ಮರುನಿಯೋಜನೆ ಅಗತ್ಯವಿರುತ್ತದೆ
- 🔴 **ಲೆಕ್ಕಪರಿಶೋಧನೆಯ ದುಃಸ್ವಪ್ನಗಳು** - ಯಾರು, ಯಾವಾಗ, ಯಾವುದನ್ನು ಪ್ರವೇಶಿಸಿದರು?
- 🔴 **ಚದುರಿಕೆ** - ಹಲವು ವ್ಯವಸ್ಥೆಗಳಲ್ಲಿ ಚದುರಿರುವ ರಹಸ್ಯಗಳು
- 🔴 **ಅನುಸರಣೆ ಅಪಾಯಗಳು** - ಭದ್ರತಾ ಪರಿಶೀಲನೆಗಳಲ್ಲಿ ವಿಫಲವಾಗುತ್ತದೆ

### ಪರಿಹಾರ: ನಿರ್ವಹಿತ ಗುರುತು

**ನಿರ್ವಹಿತ ಗುರುತಿನ ನಂತರ:**
```javascript
// ✅ SECURE: No secrets in code
const credential = new DefaultAzureCredential();
const client = new BlobServiceClient(
  "https://mystorageaccount.blob.core.windows.net",
  credential  // Azure automatically handles authentication
);
```

**ಪ್ರಯೋಜನಗಳು:**
- ✅ **ರಹಸ್ಯಗಳೇ ಇಲ್ಲ** ಕೋಡ್ ಅಥವಾ ಸಂರಚನೆಯಲ್ಲಿ
- ✅ **ಸ್ವಯಂಚಾಲಿತ ತಿರುಗಾವಣೆ** - Azure ಇದನ್ನು ನಿರ್ವಹಿಸುತ್ತದೆ
- ✅ **ಸಂಪೂರ್ಣ ಲೆಕ್ಕಪರಿಶೋಧನಾ ದಾಖಲೆ** Microsoft Entra ID ಲಾಗ್‌ಗಳಲ್ಲಿ
- ✅ **ಕೇಂದ್ರೀಕೃತ ಭದ್ರತೆ** - Azure Portal ನಲ್ಲಿ ನಿರ್ವಹಿಸಿ
- ✅ **ಅನುಸರಣೆಗೆ ಸಿದ್ಧ** - ಭದ್ರತಾ ಮಾನದಂಡಗಳನ್ನು ಪೂರೈಸುತ್ತದೆ

**ಉದಾಹರಣೆ**: ಸಾಂಪ್ರದಾಯಿಕ ದೃಢೀಕರಣವೆಂದರೆ ಬೇರೆ ಬೇರೆ ಬಾಗಿಲುಗಳಿಗೆ ಹಲವು ಭೌತಿಕ ಕೀಲಿಗಳನ್ನು ಕೊಂಡೊಯ್ಯುವಂತಿದೆ. ನಿರ್ವಹಿತ ಗುರುತು ಎಂದರೆ ನೀವು ಯಾರು ಎಂಬುದರ ಆಧಾರದಲ್ಲಿ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಪ್ರವೇಶ ನೀಡುವ ಭದ್ರತಾ ಬ್ಯಾಡ್ಜ್ ಹೊಂದಿರುವಂತಿದೆ—ಕಳೆದುಕೊಳ್ಳಲು, ನಕಲಿಸಲು ಅಥವಾ ತಿರುಗಾಯಿಸಲು ಯಾವುದೇ ಕೀಲಿಗಳಿಲ್ಲ.

---

## ವಾಸ್ತುಶಿಲ್ಪದ ಅವಲೋಕನ

### ನಿರ್ವಹಿತ ಗುರುತಿನೊಂದಿಗೆ ದೃಢೀಕರಣದ ಹರಿವು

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

### ನಿರ್ವಹಿತ ಗುರುತುಗಳ ವಿಧಗಳು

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

| ವೈಶಿಷ್ಟ್ಯ | ಸಿಸ್ಟಮ್-ನಿಯೋಜಿತ | ಬಳಕೆದಾರ-ನಿಯೋಜಿತ |
|---------|----------------|---------------|
| **ಜೀವನಚಕ್ರ** | ಸಂಪನ್ಮೂಲಕ್ಕೆ ಜೋಡಿಸಲಾಗಿದೆ | ಸ್ವತಂತ್ರ |
| **ರಚನೆ** | ಸಂಪನ್ಮೂಲದೊಂದಿಗೆ ಸ್ವಯಂಚಾಲಿತ | ಹಸ್ತಚಾಲಿತ ರಚನೆ |
| **ಅಳಿಸುವಿಕೆ** | ಸಂಪನ್ಮೂಲದೊಂದಿಗೆ ಅಳಿಸಲಾಗುತ್ತದೆ | ಸಂಪನ್ಮೂಲ ಅಳಿಸಿದ ನಂತರವೂ ಉಳಿಯುತ್ತದೆ |
| **ಹಂಚಿಕೆ** | ಒಂದು ಸಂಪನ್ಮೂಲಕ್ಕೆ ಮಾತ್ರ | ಹಲವು ಸಂಪನ್ಮೂಲಗಳು |
| **ಬಳಕೆಯ ಸಂದರ್ಭ** | ಸರಳ ಸಂದರ್ಭಗಳು | ಸಂಕೀರ್ಣ ಬಹು-ಸಂಪನ್ಮೂಲ ಸಂದರ್ಭಗಳು |
| **ಟೆಂಪ್ಲೇಟ್ ಆಯ್ಕೆ** | ಮೂಲಸೌಕರ್ಯದಲ್ಲಿ ವ್ಯಾಖ್ಯಾನಿಸಲಾಗಿದೆ | ಮೂಲಸೌಕರ್ಯದಲ್ಲಿ ವ್ಯಾಖ್ಯಾನಿಸಲಾಗಿದೆ |

---

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

### ಅಗತ್ಯವಿರುವ ಪರಿಕರಗಳು

ಹಿಂದಿನ ಪಾಠಗಳಿಂದ ಇವುಗಳನ್ನು ಈಗಾಗಲೇ ಸ್ಥಾಪಿಸಿರಬೇಕು:

```bash
# Verify Azure Developer CLI
azd version
# ✅ Expected: azd version 1.0.0 or higher

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher
```

### Azure ಅವಶ್ಯಕತೆಗಳು

- ಸಕ್ರಿಯ Azure ಚಂದಾದಾರಿಕೆ
- ಇದಕ್ಕೆ ಅನುಮತಿಗಳು:
  - ನಿರ್ವಹಿತ ಗುರುತುಗಳನ್ನು ರಚಿಸಿ
  - RBAC ಪಾತ್ರಗಳನ್ನು ನಿಯೋಜಿಸಿ
  - Key Vault ಸಂಪನ್ಮೂಲಗಳನ್ನು ರಚಿಸಿ
  - Container Apps ನಿಯೋಜಿಸಿ

### ಪೂರ್ವಾಪೇಕ್ಷಿತ ಜ್ಞಾನ

ನೀವು ಇವುಗಳನ್ನು ಪೂರ್ಣಗೊಳಿಸಿರಬೇಕು:
- [ಸ್ಥಾಪನಾ ಮಾರ್ಗದರ್ಶಿ](../chapter-01-foundation/installation.md) - AZD ಸೆಟಪ್
- [AZD ಮೂಲಭೂತಗಳು](../chapter-01-foundation/azd-basics.md) - ಮುಖ್ಯ ಪರಿಕಲ್ಪನೆಗಳು
- [ಸಂರಚನೆ ನಿರ್ವಹಣೆ](configuration.md) - ಪರಿಸರ ಚರಗಳು

---

## ಪಾಠ 1: ದೃಢೀಕರಣ ಮಾದರಿಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು

### ಮಾದರಿ 1: ಸಂಪರ್ಕ ಸ್ಟ್ರಿಂಗ್‌ಗಳು (ಹಳೆಯದು - ತಪ್ಪಿಸಿ)

**ಇದು ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ:**
```bash
# Connection string contains credentials
STORAGE_CONNECTION_STRING="DefaultEndpointsProtocol=https;AccountName=myaccount;AccountKey=xK7mN9pQ2wR5..."
COSMOS_CONNECTION_STRING="AccountEndpoint=https://myaccount.documents.azure.com:443/;AccountKey=C2x7..."
SQL_CONNECTION_STRING="Server=myserver.database.windows.net;User=admin;Password=P@ssw0rd..."
```

**ಸಮಸ್ಯೆಗಳು:**
- ❌ ಪರಿಸರ ಚರಗಳಲ್ಲಿ ರಹಸ್ಯಗಳು ಕಾಣಿಸುತ್ತವೆ
- ❌ ನಿಯೋಜನಾ ವ್ಯವಸ್ಥೆಗಳಲ್ಲಿ ಲಾಗ್ ಆಗುತ್ತವೆ
- ❌ ತಿರುಗಾಯಿಸಲು ಕಷ್ಟ
- ❌ ಪ್ರವೇಶದ ಲೆಕ್ಕಪರಿಶೋಧನಾ ದಾಖಲೆ ಇಲ್ಲ

**ಯಾವಾಗ ಬಳಸಬೇಕು:** ಗುರಿ ಸೇವೆಗೆ ಕೀ-ಆಧಾರಿತ ದೃಢೀಕರಣ ಅಗತ್ಯವಿರುವಾಗ. ಬೆಂಬಲಿತವಾದಲ್ಲಿ ಗುರುತು ಬಳಕೆಗೆ ಆದ್ಯತೆ ನೀಡಿ; ಇಲ್ಲವಾದರೆ ಕೀಗಳನ್ನು ಸುರಕ್ಷಿತವಾಗಿ ಸಂಗ್ರಹಿಸಿ ಮತ್ತು ಉತ್ಪಾದನಾ ಪರಿಸರ ಸೇರಿದಂತೆ ಅವುಗಳನ್ನು ತಿರುಗಾಯಿಸಿ.

---

### ಮಾದರಿ 2: Key Vault ಉಲ್ಲೇಖಗಳು (ಉತ್ತಮ)

**ಇದು ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ:**
**ಭಾಗಶಃ Bicep ತುಣುಕುಗಳು:** ಅಗತ್ಯವಾದ ವಾಲ್ಟ್ ಕ್ಷೇತ್ರಗಳು, Container App ಗುರುತು ಮತ್ತು ಅದರ `configuration.secrets` ಪ್ರವೇಶವನ್ನು ಇಲ್ಲಿ ಸೇರಿಸಲಾಗಿಲ್ಲ. `secretRef` Container App ರಹಸ್ಯವೊಂದನ್ನು ಹೆಸರಿಸುತ್ತದೆ; ಅದು **ಸ್ವತಃ** Key Vault URI ಅಲ್ಲ. Key Vault ಬಳಸಲು, ಆ ಹೆಸರಿನ ರಹಸ್ಯವನ್ನು ಇದರೊಂದಿಗೆ ವ್ಯಾಖ್ಯಾನಿಸಿ `keyVaultUrl` ಮತ್ತು ಅಧಿಕೃತಗೊಳಿಸಿದ `identity`.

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

**ಪ್ರಯೋಜನಗಳು:**
- ✅ Key Vault ನಲ್ಲಿ ರಹಸ್ಯಗಳನ್ನು ಸುರಕ್ಷಿತವಾಗಿ ಸಂಗ್ರಹಿಸಲಾಗುತ್ತದೆ
- ✅ ಕೇಂದ್ರೀಕೃತ ರಹಸ್ಯ ನಿರ್ವಹಣೆ
- ✅ ಕೋಡ್ ಬದಲಾವಣೆಗಳಿಲ್ಲದೆ ತಿರುಗಾವಣೆ

**ಮಿತಿಗಳು:**
- ⚠️ ಇನ್ನೂ ಕೀಗಳನ್ನು ಬಳಸುತ್ತಿದೆ/ಪಾಸ್‌ವರ್ಡ್‌ಗಳನ್ನು
- ⚠️ Key Vault ಪ್ರವೇಶವನ್ನು ನಿರ್ವಹಿಸಬೇಕಾಗುತ್ತದೆ

**ಯಾವಾಗ ಬಳಸಬೇಕು:** ಸಂಪರ್ಕ ಸ್ಟ್ರಿಂಗ್‌ಗಳಿಂದ ನಿರ್ವಹಿತ ಗುರುತಿಗೆ ಸಾಗುವ ಮಧ್ಯಂತರ ಹಂತ.

---

### ಮಾದರಿ 3: ನಿರ್ವಹಿತ ಗುರುತು (ಉತ್ತಮ ಅಭ್ಯಾಸ)

**ಇದು ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ:**
**ಭಾಗಶಃ Bicep:** ಗುರುತು ಬ್ಲಾಕ್ ಅನ್ನು ಸಂಪೂರ್ಣ Container App ಗೆ ವಿಲೀನಗೊಳಿಸಿ ಮತ್ತು ಒದಗಿಸಿ `storageAccount` ಮತ್ತು ಪಾತ್ರದ ವ್ಯಾಖ್ಯಾನ. ಪಾತ್ರ ನಿಯೋಜನೆಗೆ ನಿರ್ಧಾರಿತ `name`.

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

**ಅಪ್ಲಿಕೇಶನ್ ಕೋಡ್:**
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

**ಪ್ರಯೋಜನಗಳು:**
- ✅ ಕೋಡ್‌ನಲ್ಲಿ ರಹಸ್ಯಗಳಿಲ್ಲ/ಸಂರಚನೆ
- ✅ ಸ್ವಯಂಚಾಲಿತ ರುಜುವಾತು ತಿರುಗಾವಣೆ
- ✅ ಸಂಪೂರ್ಣ ಲೆಕ್ಕಪರಿಶೋಧನಾ ದಾಖಲೆ
- ✅ RBAC-ಆಧಾರಿತ ಅನುಮತಿಗಳು
- ✅ ಅನುಸರಣೆಗೆ ಸಿದ್ಧ

**ಯಾವಾಗ ಬಳಸಬೇಕು:** Microsoft Entra ದೃಢೀಕರಣವನ್ನು ಬೆಂಬಲಿಸುವ ಸೇವೆಗಳನ್ನು ಪ್ರವೇಶಿಸುವ Azure-ಹೋಸ್ಟ್ ಮಾಡಿದ ಅಪ್ಲಿಕೇಶನ್‌ಗಳಿಗೆ ಇದನ್ನು ಆದ್ಯತೆಯಿಂದ ಬಳಸಿ.

---

### ಮಾದರಿ 4: ಸೇವಾ ಪ್ರಿನ್ಸಿಪಲ್‌ಗಳು (CI/CD ಮತ್ತು ಸ್ವಯಂಚಾಲನೆ)

ನಿರ್ವಹಿತ ಗುರುತು ಅತ್ಯುತ್ತಮ ಮಾನದಂಡವಾಗಿದೆ *Azure ಒಳಗೆ ಚಾಲನೆಯಾಗುವ ಸಂಪನ್ಮೂಲಗಳಿಗಾಗಿ*. ಆದರೆ ಚಾಲನೆಯಾಗುವ ವಿಷಯಗಳ ಬಗ್ಗೆ ಏನು **ಹೊರಗೆ** Azure—ಉದಾಹರಣೆಗೆ CI/ಬಿಲ್ಡ್ ಏಜೆಂಟ್‌ನಲ್ಲಿನ CD ಪೈಪ್‌ಲೈನ್, ಅಥವಾ ನಿಮ್ಮ ಸಂವಾದಾತ್ಮಕ ಲಾಗಿನ್ ಬಳಸಲಾಗದ ಲ್ಯಾಪ್‌ಟಾಪ್‌ನಲ್ಲಿನ ಸ್ಕ್ರಿಪ್ಟ್? ಅಲ್ಲಿ **ಸೇವಾ ಪ್ರಿನ್ಸಿಪಲ್** ಬಳಕೆಗೆ ಬರುತ್ತದೆ: ಸ್ವಂತ ರುಜುವಾತುಗಳನ್ನು ಹೊಂದಿರುವ, ಸ್ವಯಂಚಾಲಿತ ಪ್ರಕ್ರಿಯೆಯು ಸೈನ್ ಇನ್ ಮಾಡಲು ಬಳಸಬಹುದಾದ ಮಾನವೇತರ ಗುರುತು.

**ಇದು ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ:**

ಸಂಪನ್ಮೂಲ ಗುಂಪಿಗೆ ಸೀಮಿತಗೊಳಿಸಿದ ಸೇವಾ ಪ್ರಿನ್ಸಿಪಲ್ ರಚಿಸಿ (ಕನಿಷ್ಠ ಸವಲತ್ತು):

```bash
az ad sp create-for-rbac \
  --name "myapp-cicd" \
  --role contributor \
  --scopes "/subscriptions/<sub-id>/resourceGroups/<rg-name>"
```

ಇದು ಕ್ಲೈಂಟ್ ID, ಕ್ಲೈಂಟ್ ರಹಸ್ಯ ಮತ್ತು ಟೆನಂಟ್ ID ಅನ್ನು ಮುದ್ರಿಸುತ್ತದೆ. azd ಇವುಗಳೊಂದಿಗೆ ಸಂವಾದವಿಲ್ಲದೆ ಸೈನ್ ಇನ್ ಮಾಡಬಹುದು:

```bash
azd auth login \
  --client-id "<appId>" \
  --client-secret "<password>" \
  --tenant-id "<tenant>"
```

**ಫೆಡರೇಟೆಡ್ ರುಜುವಾತುಗಳಿಗೆ ಆದ್ಯತೆ ನೀಡಿ (OIDC) ರಹಸ್ಯಗಳಿಗಿಂತ.** ದೀರ್ಘಕಾಲ ಉಳಿಯುವ ಕ್ಲೈಂಟ್ ರಹಸ್ಯದ ಬದಲು, ಪೈಪ್‌ಲೈನ್ ಅಲ್ಪಾವಧಿಯ ಟೋಕನ್ ವಿನಿಮಯ ಮಾಡುವಂತೆ ಫೆಡರೇಟೆಡ್ ರುಜುವಾತು ಸಂರಚಿಸಿ—ಸೋರಿಕೆಯಾಗಲು ಅಥವಾ ತಿರುಗಾಯಿಸಲು ರಹಸ್ಯವೇ ಇರುವುದಿಲ್ಲ:

```bash
azd auth login \
  --client-id "<appId>" \
  --federated-credential-provider "github" \
  --tenant-id "<tenant>"
```

> `azd pipeline config` ಇದನ್ನು ನಿಮಗಾಗಿ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಹೊಂದಿಸುತ್ತದೆ. CI/ನಲ್ಲಿನ CD ಮಾರ್ಗದರ್ಶಿಗಳನ್ನು ನೋಡಿ [ಅಧ್ಯಾಯ 8](../chapter-08-production/production-ai-practices.md).

**ಪ್ರಯೋಜನಗಳು:**
- ✅ Azure ಹೊರಗೂ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ (ಬಿಲ್ಡ್ ಏಜೆಂಟ್‌ಗಳು, ಸ್ಥಳೀಯ ಡೇಟಾ ಕೇಂದ್ರಗಳು, ಇತರ ಕ್ಲೌಡ್‌ಗಳು)
- ✅ ಒಂದು ಪಾತ್ರದೊಂದಿಗೆ ಒಂದೇ ಸಂಪನ್ಮೂಲ ಗುಂಪಿಗೆ ಸೀಮಿತಗೊಳಿಸಬಹುದು
- ✅ ಫೆಡರೇಟೆಡ್ (OIDC) ವಿಧದಲ್ಲಿ ಸಂಗ್ರಹಿತ ರಹಸ್ಯ ಬಳಸುವುದಿಲ್ಲ

**ವಿನಿಮಯಗಳು:**
- ⚠️ ರಹಸ್ಯ-ಆಧಾರಿತ ವಿಧಕ್ಕೆ ಎಚ್ಚರಿಕೆಯಿಂದ ಸಂಗ್ರಹಣೆ ಮತ್ತು ತಿರುಗಾವಣೆ ಅಗತ್ಯ
- ⚠️ ಸೋರಿಕೆಯಾದ ರಹಸ್ಯವು SP ಮಾಡಬಹುದಾದ ಎಲ್ಲವನ್ನೂ ಮಾಡಲು ಅವಕಾಶ ನೀಡುತ್ತದೆ—ವ್ಯಾಪ್ತಿಗಳನ್ನು ಸೀಮಿತವಾಗಿಡಿ

**ಯಾವಾಗ ಬಳಸಬೇಕು:** CI/ನಿರ್ವಹಿತ ಗುರುತು ಬಳಸಲಾಗದ CD ಪೈಪ್‌ಲೈನ್‌ಗಳು ಮತ್ತು ಸ್ವಯಂಚಾಲನೆಗಾಗಿ. ಯಾವಾಗಲೂ **ಫೆಡರೇಟೆಡ್/OIDC** ವಿಧಕ್ಕೆ ಕ್ಲೈಂಟ್ ರಹಸ್ಯಕ್ಕಿಂತ ಆದ್ಯತೆ ನೀಡಿ; ಕೆಲಸದ ಹೊರೆ Azure ಒಳಗೆ ಚಾಲನೆಯಾಗುವಾಗ ನಿರ್ವಹಿತ ಗುರುತಿಗೆ ಆದ್ಯತೆ ನೀಡಿ.

**ರುಜುವಾತುಗಳನ್ನು ಸುರಕ್ಷಿತವಾಗಿ ಸಂಗ್ರಹಿಸುವುದು:**
- ರಹಸ್ಯಗಳನ್ನು ಎಂದಿಗೂ ಕಮಿಟ್ ಮಾಡಬೇಡಿ—ನಿಮ್ಮ ಪೈಪ್‌ಲೈನ್‌ನ ರಹಸ್ಯ ಸಂಗ್ರಹಣೆಯನ್ನು ಬಳಸಿ (GitHub Actions ರಹಸ್ಯಗಳು, Azure DevOps ಚರ ಗುಂಪುಗಳು / Key Vault).
- SP ಗೆ ಅಗತ್ಯವಿರುವ ಅತ್ಯಂತ ಸೀಮಿತ ಪಾತ್ರ ಮತ್ತು ಸಂಪನ್ಮೂಲ ಗುಂಪನ್ನಷ್ಟೇ ನಿಯೋಜಿಸಿ.
- ಅವಧಿ ಮುಕ್ತಾಯವನ್ನು ಹೊಂದಿಸಿ ಮತ್ತು ತಿರುಗಾಯಿಸಿ, ಅಥವಾ OIDC ಮೂಲಕ ರಹಸ್ಯವನ್ನೇ ಸಂಪೂರ್ಣವಾಗಿ ತೆಗೆದುಹಾಕಿ.

---

## ಪಾಠ 2: AZD ಬಳಸಿ ನಿರ್ವಹಿತ ಗುರುತನ್ನು ಅಳವಡಿಸುವುದು

### ಹಂತ-ಹಂತದ ಅಳವಡಿಕೆ

ಮುಂದಿನ ತುಣುಕುಗಳು Container App ಯೋಜನೆಯಲ್ಲಿ ನಿರ್ವಹಿತ ಗುರುತನ್ನು ಹೇಗೆ ಸಂಯೋಜಿಸಬೇಕೆಂದು ತೋರಿಸುತ್ತವೆ. ಇವು **ನಕಲಿಸಿ ತಕ್ಷಣ ಚಾಲನೆ ಮಾಡಬಹುದಾದ ಆರಂಭಿಕ ಟೆಂಪ್ಲೇಟ್ ಅಲ್ಲ**: Storage ಮಾಡ್ಯೂಲ್, ಸಂಪೂರ್ಣ ನಿರ್ವಹಿತ ಪರಿಸರ/ರಿಜಿಸ್ಟ್ರಿ ಮೂಲಸೌಕರ್ಯ, Dockerfile ಮತ್ತು ಪ್ಯಾರಾಮೀಟರ್ ಫೈಲ್ ಎಲ್ಲವನ್ನೂ ಇಲ್ಲಿ ಒದಗಿಸಲಾಗಿಲ್ಲ. ಕಾರ್ಯನಿರ್ವಹಿಸುವ Container Apps ಟೆಂಪ್ಲೇಟ್‌ನಿಂದ ಪ್ರಾರಂಭಿಸಿ, ಅದರ ರಿಜಿಸ್ಟ್ರಿ ಸಂರಚನೆ ಮತ್ತು ಸೇವಾ ಟ್ಯಾಗ್‌ಗಳನ್ನು ಉಳಿಸಿಕೊಂಡು ಈ ಮಾದರಿಗಳನ್ನು ವಿಲೀನಗೊಳಿಸಿ.

### ಯೋಜನೆಯ ರಚನೆ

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

### 1. AZD ಸಂರಚಿಸಿ (azure.yaml)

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

### 2. ಮೂಲಸೌಕರ್ಯ: ನಿರ್ವಹಿತ ಗುರುತನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ

**ಫೈಲ್: `infra/main.bicep`**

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

### 3. ಸಿಸ್ಟಮ್-ನಿಯೋಜಿತ ಗುರುತಿನೊಂದಿಗೆ Container App

**ಫೈಲ್: `infra/app/container-app.bicep`**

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

### 4. RBAC ಪಾತ್ರ ನಿಯೋಜನೆ ಮಾಡ್ಯೂಲ್

**ಫೈಲ್: `infra/core/role-assignment.bicep`**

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

### 5. ನಿರ್ವಹಿತ ಗುರುತಿನೊಂದಿಗೆ ಅಪ್ಲಿಕೇಶನ್ ಕೋಡ್

**ಫೈಲ್: `src/app.js`**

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

**ಫೈಲ್: `src/package.json`**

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

### 6. ನಿಯೋಜಿಸಿ ಮತ್ತು ಪರೀಕ್ಷಿಸಿ

ಈ ಆಜ್ಞೆಗಳನ್ನು ಮಾತ್ರ ಚಲಾಯಿಸಿ **ನಂತರ** ನಿಮ್ಮ ಸ್ವಂತ ಯೋಜನೆಯಲ್ಲಿ ಕಾಣೆಯಾದ ಮೂಲಸೌಕರ್ಯ, Dockerfile ಮತ್ತು ಹೊಂದಾಣಿಕೆಯ `main.parameters.json` ಪೂರ್ಣಗೊಳಿಸಿದ ಬಳಿಕ. azd ಅನ್ನು ಇದರೊಂದಿಗೆ ದೃಢೀಕರಿಸಿ `azd auth login`; ನಂತರದ Azure CLI ಪರಿಶೀಲನೆಗಳಿಗಾಗಿ ಪ್ರತ್ಯೇಕವಾಗಿ ಸೈನ್ ಇನ್ ಮಾಡಿ `az login` . ತೋರಿಸಿರುವ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳು ಉದಾಹರಣೆಗಳಾಗಿದ್ದು, ಸಾರ್ವಜನಿಕ ಬಳಕೆಗೆ ಮೊದಲು ಸೂಕ್ತ ಪ್ರವೇಶ ನಿಯಂತ್ರಣಗಳ ಅಗತ್ಯವಿದೆ.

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

**✅ ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್:**
```json
{
  "status": "healthy",
  "authentication": "managed-identity"
}
```

**ಬ್ಲಾಬ್ ಅಪ್‌ಲೋಡ್ ಪರೀಕ್ಷೆ:**
```bash
curl -X POST $APP_URL/upload
```

**✅ ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್:**
```json
{
  "success": true,
  "blobName": "file-1700404800000.txt",
  "message": "File uploaded using managed identity!"
}
```

**ಕಂಟೇನರ್ ಪಟ್ಟಿ ಪರೀಕ್ಷೆ:**
```bash
curl $APP_URL/containers
```

**✅ ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್:**
```json
{
  "containers": ["uploads"],
  "count": 1,
  "message": "Containers listed using managed identity!"
}
```

---

## ಸಾಮಾನ್ಯ Azure RBAC ಪಾತ್ರಗಳು

### ನಿರ್ವಹಿತ ಗುರುತಿಗಾಗಿ ಅಂತರ್ನಿರ್ಮಿತ ಪಾತ್ರ IDಗಳು

| ಸೇವೆ | ಪಾತ್ರದ ಹೆಸರು | ಪಾತ್ರ ID | ಅನುಮತಿಗಳು |
|---------|-----------|---------|-------------|
| **Storage** | Storage Blob Data Reader | `2a2b9908-6ea1-4ae2-8e65-a410df84e7d1` | ಬ್ಲಾಬ್‌ಗಳು ಮತ್ತು ಕಂಟೇನರ್‌ಗಳನ್ನು ಓದಿ |
| **Storage** | Storage Blob Data Contributor | `ba92f5b4-2d11-453d-a403-e96b0029c9fe` | ಬ್ಲಾಬ್‌ಗಳನ್ನು ಓದಿ, ಬರೆಯಿರಿ, ಅಳಿಸಿ |
| **Storage** | Storage Queue Data Contributor | `974c5e8b-45b9-4653-ba55-5f855dd0fb88` | ಕ್ಯೂಗಳನ್ನು ಓದಿ, ಬರೆಯಿರಿ, ಅಳಿಸಿ/ಸಂದೇಶಗಳು |
| **Key Vault** | Key Vault Secrets User | `4633458b-17de-408a-b874-0445c86b69e6` | ರಹಸ್ಯಗಳನ್ನು ಓದಿ |
| **Key Vault** | Key Vault Secrets Officer | `b86a8fe4-44ce-4948-aee5-eccb2c155cd7` | ರಹಸ್ಯಗಳನ್ನು ಓದಿ, ಬರೆಯಿರಿ, ಅಳಿಸಿ |
| **Cosmos DB** | Cosmos DB Built-in Data Reader | `00000000-0000-0000-0000-000000000001` | Cosmos DB ಡೇಟಾವನ್ನು ಓದಿ |
| **Cosmos DB** | Cosmos DB Built-in Data Contributor | `00000000-0000-0000-0000-000000000002` | Cosmos DB ಡೇಟಾವನ್ನು ಓದಿ, ಬರೆಯಿರಿ |
| **SQL Database** | SQL DB Contributor | `9b7fa17d-e63e-47b0-bb0a-15c516ac86ec` | ಡೇಟಾಬೇಸ್ ಸಂಪನ್ಮೂಲಗಳನ್ನು ನಿರ್ವಹಿಸಿ; SQL ಡೇಟಾ ಪ್ರವೇಶವನ್ನು ನೀಡುವುದಿಲ್ಲ |
| **Service Bus** | Azure Service Bus Data Owner | `090c5cfd-751d-490a-894a-3ce6f1109419` | ಸಂದೇಶಗಳನ್ನು ಕಳುಹಿಸಿ, ಸ್ವೀಕರಿಸಿ, ನಿರ್ವಹಿಸಿ |

### ಪಾತ್ರ IDಗಳನ್ನು ಕಂಡುಹಿಡಿಯುವುದು ಹೇಗೆ

ಮೇಲಿನ Cosmos DB for NoSQL ನ ಎರಡು IDಗಳು **ಸ್ಥಳೀಯ Cosmos ಡೇಟಾ-ಪ್ಲೇನ್ ಪಾತ್ರ ವ್ಯಾಖ್ಯಾನಗಳಾಗಿವೆ**, Azure RBAC ಚಂದಾದಾರಿಕೆ ಪಾತ್ರ IDಗಳಲ್ಲ. ಅವುಗಳನ್ನು ಇದರೊಂದಿಗೆ ನಿಯೋಜಿಸಿ `az cosmosdb sql role assignment create` (ಅಥವಾ `Microsoft.DocumentDB/databaseAccounts/sqlRoleAssignments`), ಇದರಿಂದಲ್ಲ `az role assignment create`. SQL ಡೇಟಾ ಪ್ರವೇಶಕ್ಕೆ Entra ಡೇಟಾಬೇಸ್ ಬಳಕೆದಾರ ಮತ್ತು SQL ಅನುಮತಿಗಳು ಅಗತ್ಯ.

```bash
# List all built-in roles
az role definition list --query "[].{Name:roleName, ID:name}" --output table

# Search for specific role
az role definition list --query "[?contains(roleName, 'Storage Blob')].{Name:roleName, ID:name}" --output table

# Get role details
az role definition list --name "Storage Blob Data Contributor"
```

---

## ಪ್ರಾಯೋಗಿಕ ಅಭ್ಯಾಸಗಳು

**ಮೂರು ಅಭ್ಯಾಸಗಳಿಗೂ ಅಗತ್ಯವಾದ ಸಂಯೋಜನಾ ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು:** ನಿಮ್ಮ ಸ್ವಂತ ಯೋಜನೆಯಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುವ Container App ಟೆಂಪ್ಲೇಟ್, ಹೊಂದಾಣಿಕೆಯ Bicep ಸಂಪನ್ಮೂಲಗಳು, Azure CLI/azd ಸೈನ್-ಇನ್ ಮತ್ತು ಅಗತ್ಯ ಪಾತ್ರಗಳನ್ನು ನಿಯೋಜಿಸುವ ಅಧಿಕಾರ. ಇವು ಮಾರ್ಗದರ್ಶಿತ ರೂಪಾಂತರಗಳೇ ಹೊರತು, ಸ್ವತಂತ್ರ ಸ್ಥಳೀಯ ಆರಂಭಿಕ ಟೆಂಪ್ಲೇಟ್‌ಗಳಲ್ಲ; ಉದಾಹರಣೆಯ ಸಂಪನ್ಮೂಲ ಹೆಸರುಗಳನ್ನು ನಿಮ್ಮ ನಿಯೋಜಿತ ಹೆಸರುಗಳಿಂದ ಬದಲಾಯಿಸಿ.

### ಅಭ್ಯಾಸ 1: ಈಗಿರುವ ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ನಿರ್ವಹಿತ ಗುರುತನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ ⭐⭐ (ಮಧ್ಯಮ)

**ಗುರಿ**: ಈಗಿರುವ Container App ನಿಯೋಜನೆಗೆ ನಿರ್ವಹಿತ ಗುರುತನ್ನು ಸೇರಿಸಿ

**ಸಂದರ್ಭ**: ನಿಮ್ಮಲ್ಲಿ ಸಂಪರ್ಕ ಸ್ಟ್ರಿಂಗ್‌ಗಳನ್ನು ಬಳಸುವ Container App ಇದೆ. ಅದನ್ನು ನಿರ್ವಹಿತ ಗುರುತಿಗೆ ಪರಿವರ್ತಿಸಿ.

**ಆರಂಭಿಕ ಸ್ಥಿತಿ**: ಈ ಸಂರಚನೆಯಿರುವ Container App:

```bicep
// ❌ Current: Using connection string
env: [
  {
    name: 'STORAGE_CONNECTION_STRING'
    secretRef: 'storage-connection'
  }
]
```

**ಹಂತಗಳು**:

1. **Bicep ನಲ್ಲಿ ನಿರ್ವಹಿತ ಗುರುತನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ:**

```bicep
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'myapp'
  identity: {
    type: 'SystemAssigned'  // Add this
  }
  // ... rest of configuration
}
```

2. **Storage ಪ್ರವೇಶ ನೀಡಿ:**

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

3. **ಅಪ್ಲಿಕೇಶನ್ ಕೋಡ್ ನವೀಕರಿಸಿ:**

**ಮೊದಲು (ಸಂಪರ್ಕ ಸ್ಟ್ರಿಂಗ್):**
```javascript
const { BlobServiceClient } = require('@azure/storage-blob');

const blobServiceClient = BlobServiceClient.fromConnectionString(
  process.env.STORAGE_CONNECTION_STRING
);
```

**ನಂತರ (ನಿರ್ವಹಿತ ಗುರುತು):**
```javascript
const { DefaultAzureCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');

const credential = new DefaultAzureCredential();
const blobServiceClient = new BlobServiceClient(
  `https://${process.env.STORAGE_ACCOUNT_NAME}.blob.core.windows.net`,
  credential
);
```

4. **ಪರಿಸರ ಚರಗಳನ್ನು ನವೀಕರಿಸಿ:**

```bicep
env: [
  {
    name: 'STORAGE_ACCOUNT_NAME'
    value: storageAccountName  // Just the name, no secrets!
  }
  // Remove STORAGE_CONNECTION_STRING
]
```

5. **ನಿಯೋಜಿಸಿ ಮತ್ತು ಪರೀಕ್ಷಿಸಿ:**

```bash
# Redeploy
azd up

# Test that it still works
APP_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail -X POST "$APP_URL/upload"
```

**✅ ಯಶಸ್ಸಿನ ಮಾನದಂಡಗಳು:**
- ✅ ಅಪ್ಲಿಕೇಶನ್ ದೋಷಗಳಿಲ್ಲದೆ ನಿಯೋಜನೆಯಾಗುತ್ತದೆ
- ✅ Storage ಕಾರ್ಯಾಚರಣೆಗಳು ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ (ಅಪ್‌ಲೋಡ್, ಪಟ್ಟಿ, ಡೌನ್‌ಲೋಡ್)
- ✅ ಪರಿಸರ ಚರಗಳಲ್ಲಿ ಸಂಪರ್ಕ ಸ್ಟ್ರಿಂಗ್‌ಗಳಿಲ್ಲ
- ✅ Azure Portal ನ "Identity" ಫಲಕದಲ್ಲಿ ಗುರುತು ಕಾಣಿಸುತ್ತದೆ

**ಪರಿಶೀಲನೆ:**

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

**ಸಮಯ**: 20–30 ನಿಮಿಷಗಳು

---

### ಅಭ್ಯಾಸ 2: ಬಳಕೆದಾರ-ನಿಯೋಜಿತ ಗುರುತಿನೊಂದಿಗೆ ಹಲವು ಸೇವೆಗಳಿಗೆ ಪ್ರವೇಶ ⭐⭐⭐ (ಮುಂದುವರಿದ)

**ಗುರಿ**: ಹಲವು Container Apps ಹಂಚಿಕೊಳ್ಳುವ ಬಳಕೆದಾರ-ನಿಯೋಜಿತ ಗುರುತನ್ನು ರಚಿಸಿ

**ಸಂದರ್ಭ**: ಒಂದೇ Storage ಖಾತೆ ಮತ್ತು Key Vault ಗೆ ಪ್ರವೇಶ ಅಗತ್ಯವಿರುವ 3 ಮೈಕ್ರೋಸೇವೆಗಳು ನಿಮ್ಮಲ್ಲಿವೆ.

**ಹಂತಗಳು**:

1. **ಬಳಕೆದಾರ-ನಿಯೋಜಿತ ಗುರುತನ್ನು ರಚಿಸಿ:**

**ಫೈಲ್: `infra/core/identity.bicep`**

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

2. **ಬಳಕೆದಾರ-ನಿಯೋಜಿತ ಗುರುತಿಗೆ ಪಾತ್ರಗಳನ್ನು ನಿಯೋಜಿಸಿ:**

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

3. **ಬಹು Container Apps‌ಗಳಿಗೆ ಗುರುತನ್ನು ನಿಯೋಜಿಸಿ:**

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

4. **ಅಪ್ಲಿಕೇಶನ್ ಕೋಡ್ (ಎಲ್ಲಾ ಸೇವೆಗಳೂ ಒಂದೇ ಮಾದರಿಯನ್ನು ಬಳಸುತ್ತವೆ):**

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

ಪ್ರತಿ Container App‌ನ ರನ್‌ಟೈಮ್ ಅನ್ನು ಹೊಂದಿಸಿ `AZURE_CLIENT_ID` ಗೆ `userIdentity.outputs.clientId` ಮತ್ತು `STORAGE_ACCOUNT_NAME` Bicep‌ನಲ್ಲಿ ನಿಮ್ಮ ಸ್ಟೋರೇಜ್ ಹೆಸರಿಗೆ ಹೊಂದಿಸಿ. ಗುರುತನ್ನು ನಿಯೋಜಿಸುವುದರಿಂದ ಅಥವಾ `azd env set` ಅನ್ನು ಚಲಾಯಿಸುವುದರಿಂದ ಮಾತ್ರ ಈ ರನ್‌ಟೈಮ್ ಮೌಲ್ಯಗಳು ಕಾನ್ಫಿಗರ್ ಆಗುವುದಿಲ್ಲ.

5. **ನಿಯೋಜಿಸಿ ಮತ್ತು ಪರಿಶೀಲಿಸಿ:**

```bash
azd up

# Test all services can access storage
# Replace with the actual ingress URLs reported for your three services
curl --fail -X POST "$API_GATEWAY_URL/upload"
curl --fail -X POST "$PRODUCT_SERVICE_URL/upload"
curl --fail -X POST "$ORDER_SERVICE_URL/upload"
```

**✅ ಯಶಸ್ಸಿನ ಮಾನದಂಡಗಳು:**
- ✅ 3 ಸೇವೆಗಳಲ್ಲಿ ಒಂದೇ ಗುರುತನ್ನು ಹಂಚಿಕೊಳ್ಳಲಾಗಿದೆ
- ✅ ಎಲ್ಲಾ ಸೇವೆಗಳಿಗೂ Storage ಮತ್ತು Key Vault ಪ್ರವೇಶಿಸಬಹುದು
- ✅ ಒಂದು ಸೇವೆಯನ್ನು ಅಳಿಸಿದರೂ ಗುರುತು ಉಳಿಯುತ್ತದೆ
- ✅ ಅನುಮತಿಗಳ ಕೇಂದ್ರೀಕೃತ ನಿರ್ವಹಣೆ

**ಬಳಕೆದಾರ-ನಿಯೋಜಿತ ಗುರುತಿನ ಪ್ರಯೋಜನಗಳು:**
- ನಿರ್ವಹಿಸಲು ಒಂದೇ ಗುರುತು
- ಸೇವೆಗಳಾದ್ಯಂತ ಒಂದೇ ರೀತಿಯ ಅನುಮತಿಗಳು
- ಸೇವೆಯನ್ನು ಅಳಿಸಿದರೂ ಉಳಿಯುತ್ತದೆ
- ಸಂಕೀರ್ಣ ಆರ್ಕಿಟೆಕ್ಚರ್‌ಗಳಿಗೆ ಹೆಚ್ಚು ಸೂಕ್ತ

**ಸಮಯ**: 30-40 ನಿಮಿಷಗಳು

---

### ಅಭ್ಯಾಸ 3: Key Vault ರಹಸ್ಯಗಳ ತಿರುಗಿಸುವಿಕೆಯನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸಿ ⭐⭐⭐ (ಮುಂದುವರಿದ)

**ಗುರಿ**: ಮೂರನೇ ವ್ಯಕ್ತಿಯ API ಕೀಗಳನ್ನು Key Vault‌ನಲ್ಲಿ ಸಂಗ್ರಹಿಸಿ, ನಿರ್ವಹಿತ ಗುರುತನ್ನು ಬಳಸಿ ಅವುಗಳನ್ನು ಪ್ರವೇಶಿಸಿ

**ಸನ್ನಿವೇಶ**: ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಬಾಹ್ಯ API ಕರೆ ಮಾಡಬೇಕಾಗಿದೆ (OpenAI, Stripe, SendGrid) ಇವುಗಳಿಗೆ API ಕೀಗಳ ಅಗತ್ಯವಿದೆ.

**ಹಂತಗಳು**:

1. **RBAC ಬಳಸಿ Key Vault ರಚಿಸಿ:**

**ಫೈಲ್: `infra/core/keyvault.bicep`**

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

2. **Key Vault‌ನಲ್ಲಿ ರಹಸ್ಯಗಳನ್ನು ಸಂಗ್ರಹಿಸಿ:**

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

3. **ರಹಸ್ಯಗಳನ್ನು ಪಡೆಯಲು ಅಪ್ಲಿಕೇಶನ್ ಕೋಡ್:**

**ಫೈಲ್: `src/config.js`**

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

4. **ಅಪ್ಲಿಕೇಶನ್‌ನಲ್ಲಿ ರಹಸ್ಯಗಳನ್ನು ಬಳಸಿ:**

**ಫೈಲ್: `src/app.js`**

ಈ **ಬದಲಿ ಅಪ್ಲಿಕೇಶನ್ ತುಣುಕು** ಅಗತ್ಯವಿದೆ `npm install openai`— ನಿಜವಾದ ಮೂರನೇ ವ್ಯಕ್ತಿಯ ಕೀ, ಪ್ರವೇಶಿಸಬಹುದಾದ ಮಾದರಿ ಮತ್ತು ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಿರುವ ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್‌ನ ಮೂಲಸೌಕರ್ಯ. ಇದು Azure OpenAI deployment‌ಗೆ ಅಲ್ಲ, ನೇರವಾಗಿ OpenAI‌ಗೆ ಕರೆ ಮಾಡುತ್ತದೆ. ಕೆಳಗಿನ ಪ್ಲೇಸ್‌ಹೋಲ್ಡರ್ ಕೀಗಳಿಂದ ವಿನಂತಿಗೆ ಅನುಮತಿ ಸಿಗುವುದಿಲ್ಲ.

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

5. **ನಿಯೋಜಿಸಿ ಮತ್ತು ಪರೀಕ್ಷಿಸಿ:**

```bash
azd up

# Test that API keys work
curl -X POST https://myapp.azurecontainerapps.io/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello AI"}'
```

**✅ ಯಶಸ್ಸಿನ ಮಾನದಂಡಗಳು:**
- ✅ ಕೋಡ್ ಅಥವಾ ಪರಿಸರ ಚರಗಳಲ್ಲಿ API ಕೀಗಳಿಲ್ಲ
- ✅ ಅಪ್ಲಿಕೇಶನ್ Key Vault‌ನಿಂದ ಕೀಗಳನ್ನು ಪಡೆಯುತ್ತದೆ
- ✅ ಮೂರನೇ ವ್ಯಕ್ತಿಯ APIಗಳು ಸರಿಯಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ
- ✅ ಕೋಡ್ ಬದಲಾವಣೆಗಳಿಲ್ಲದೆ ಕೀಗಳನ್ನು ತಿರುಗಿಸಬಹುದು

**ರಹಸ್ಯವನ್ನು ತಿರುಗಿಸಿ:**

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

**ಸಮಯ**: 25-35 ನಿಮಿಷಗಳು

---

## ಜ್ಞಾನ ಪರಿಶೀಲನೆ

### 1. ದೃಢೀಕರಣ ಮಾದರಿಗಳು ✓

ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರೀಕ್ಷಿಸಿ:

- [ ] **ಪ್ರಶ್ನೆ 1**: ಮೂರು ಮುಖ್ಯ ದೃಢೀಕರಣ ಮಾದರಿಗಳು ಯಾವುವು? 
  - **ಉತ್ತರ**: ಸಂಪರ್ಕ ಸ್ಟ್ರಿಂಗ್‌ಗಳು (ಪಾರಂಪರಿಕ), Key Vault ಉಲ್ಲೇಖಗಳು (ಪರಿವರ್ತನೆಯ ಹಂತ), ನಿರ್ವಹಿತ ಗುರುತು (ಅತ್ಯುತ್ತಮ)

- [ ] **ಪ್ರಶ್ನೆ 2**: ಸಂಪರ್ಕ ಸ್ಟ್ರಿಂಗ್‌ಗಳಿಗಿಂತ ನಿರ್ವಹಿತ ಗುರುತು ಏಕೆ ಉತ್ತಮ?
  - **ಉತ್ತರ**: ಕೋಡ್‌ನಲ್ಲಿ ರಹಸ್ಯಗಳಿಲ್ಲ, ಸ್ವಯಂಚಾಲಿತ ತಿರುಗಿಸುವಿಕೆ, ಸಂಪೂರ್ಣ ಆಡಿಟ್ ದಾಖಲೆ, RBAC ಅನುಮತಿಗಳು

- [ ] **ಪ್ರಶ್ನೆ 3**: ಸಿಸ್ಟಮ್-ನಿಯೋಜಿತ ಗುರುತಿನ ಬದಲು ಬಳಕೆದಾರ-ನಿಯೋಜಿತ ಗುರುತನ್ನು ಯಾವಾಗ ಬಳಸುತ್ತೀರಿ?
  - **ಉತ್ತರ**: ಬಹು ಸಂಪನ್ಮೂಲಗಳಲ್ಲಿ ಗುರುತನ್ನು ಹಂಚಿಕೊಳ್ಳಬೇಕಾದಾಗ ಅಥವಾ ಗುರುತಿನ ಜೀವನಚಕ್ರವು ಸಂಪನ್ಮೂಲದ ಜೀವನಚಕ್ರದಿಂದ ಸ್ವತಂತ್ರವಾಗಿರುವಾಗ

**ಪ್ರಾಯೋಗಿಕ ಪರಿಶೀಲನೆ:**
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

### 2. RBAC ಮತ್ತು ಅನುಮತಿಗಳು ✓

ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರೀಕ್ಷಿಸಿ:

- [ ] **ಪ್ರಶ್ನೆ 1**: “Storage Blob Data Contributor” ಪಾತ್ರದ ID ಯಾವುದು?
  - **ಉತ್ತರ**: `ba92f5b4-2d11-453d-a403-e96b0029c9fe`

- [ ] **ಪ್ರಶ್ನೆ 2**: “Key Vault Secrets User” ಯಾವ ಅನುಮತಿಗಳನ್ನು ನೀಡುತ್ತದೆ?
  - **ಉತ್ತರ**: ರಹಸ್ಯಗಳಿಗೆ ಓದಲು-ಮಾತ್ರ ಪ್ರವೇಶ (ರಚಿಸಲು, ನವೀಕರಿಸಲು ಅಥವಾ ಅಳಿಸಲು ಸಾಧ್ಯವಿಲ್ಲ)

- [ ] **ಪ್ರಶ್ನೆ 3**: Container App‌ಗೆ Azure SQL ಪ್ರವೇಶವನ್ನು ಹೇಗೆ ನೀಡುತ್ತೀರಿ?
  - **ಉತ್ತರ**: Microsoft Entra ದೃಢೀಕರಣವನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ, ಗುರುತನ್ನು ಡೇಟಾಬೇಸ್ ಬಳಕೆದಾರರಾಗಿ ರಚಿಸಿ ಮತ್ತು ಅಗತ್ಯವಿರುವ SQL ಅನುಮತಿಗಳನ್ನು ನೀಡಿ. “SQL DB Contributor” Azure ಸಂಪನ್ಮೂಲಗಳನ್ನು ಮಾತ್ರ ನಿರ್ವಹಿಸುತ್ತದೆ; ಅದು queryಗಳಿಗೆ ಅನುಮತಿ ನೀಡುವುದಿಲ್ಲ.

**ಪ್ರಾಯೋಗಿಕ ಪರಿಶೀಲನೆ:**
```bash
# Find specific role
az role definition list --name "Storage Blob Data Contributor"

# Check what roles are assigned to your identity
PRINCIPAL_ID=$(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv)
az role assignment list --assignee $PRINCIPAL_ID --output table
```

---

### 3. Key Vault ಏಕೀಕರಣ ✓

ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರೀಕ್ಷಿಸಿ:

- [ ] **ಪ್ರಶ್ನೆ 1**: ಪ್ರವೇಶ ನೀತಿಗಳ ಬದಲಿಗೆ Key Vault‌ಗಾಗಿ RBAC ಅನ್ನು ಹೇಗೆ ಸಕ್ರಿಯಗೊಳಿಸುತ್ತೀರಿ?
  - **ಉತ್ತರ**: ಹೊಂದಿಸಿ `enableRbacAuthorization: true` Bicep‌ನಲ್ಲಿ

- [ ] **ಪ್ರಶ್ನೆ 2**: ನಿರ್ವಹಿತ ಗುರುತು ದೃಢೀಕರಣವನ್ನು ಯಾವ Azure SDK ಲೈಬ್ರರಿ ನಿರ್ವಹಿಸುತ್ತದೆ?
  - **ಉತ್ತರ**: `@azure/identity` ಇದರೊಂದಿಗೆ `DefaultAzureCredential` ವರ್ಗ

- [ ] **ಪ್ರಶ್ನೆ 3**: Key Vault ರಹಸ್ಯಗಳು ಎಷ್ಟು ಕಾಲ ಕ್ಯಾಶ್‌ನಲ್ಲಿ ಇರುತ್ತವೆ?
  - **ಉತ್ತರ**: ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ಅವಲಂಬಿಸಿದೆ; ನಿಮ್ಮದೇ ಕ್ಯಾಶಿಂಗ್ ತಂತ್ರವನ್ನು ಜಾರಿಗೊಳಿಸಿ

**ಪ್ರಾಯೋಗಿಕ ಪರಿಶೀಲನೆ:**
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

## ಭದ್ರತೆಯ ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು

### ✅ ಮಾಡಬೇಕಾದವು:

1. **ಉತ್ಪಾದನೆಯಲ್ಲಿ ಯಾವಾಗಲೂ ನಿರ್ವಹಿತ ಗುರುತನ್ನು ಬಳಸಿ**
   ```bicep
   identity: {
     type: 'SystemAssigned'
   }
   ```

2. **ಕನಿಷ್ಠ-ಸವಲತ್ತು RBAC ಪಾತ್ರಗಳನ್ನು ಬಳಸಿ**
   - ಸಾಧ್ಯವಾದಾಗ “Reader” ಪಾತ್ರಗಳನ್ನು ಬಳಸಿ
   - ಅಗತ್ಯವಿಲ್ಲದಿದ್ದರೆ “Owner” ಅಥವಾ “Contributor” ಬಳಸಬೇಡಿ

3. **ಮೂರನೇ ವ್ಯಕ್ತಿಯ ಕೀಗಳನ್ನು Key Vault‌ನಲ್ಲಿ ಸಂಗ್ರಹಿಸಿ**
   ```javascript
   const apiKey = await secretClient.getSecret('ThirdPartyApiKey');
   ```

4. **ಆಡಿಟ್ ಲಾಗಿಂಗ್ ಸಕ್ರಿಯಗೊಳಿಸಿ** (ಭಾಗಶಃ ಸಂಪನ್ಮೂಲ ತುಣುಕು; ನಿಮ್ಮ vault ಮತ್ತು workspace ಘೋಷಣೆಗಳೊಂದಿಗೆ ವಿಲೀನಗೊಳಿಸಿ)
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

5. **dev‌ಗಾಗಿ ಬೇರೆ ಗುರುತುಗಳನ್ನು ಬಳಸಿ/staging/prod**
   ```bash
   azd env new dev
   azd env new staging
   azd env new prod
   ```

6. **ರಹಸ್ಯಗಳನ್ನು ನಿಯಮಿತವಾಗಿ ತಿರುಗಿಸಿ**
   - Key Vault ರಹಸ್ಯಗಳಿಗೆ ಮುಕ್ತಾಯ ದಿನಾಂಕಗಳನ್ನು ಹೊಂದಿಸಿ
   - Azure Functions ಬಳಸಿ ತಿರುಗಿಸುವಿಕೆಯನ್ನು ಸ್ವಯಂಚಾಲಿತಗೊಳಿಸಿ

### ❌ ಮಾಡಬಾರದವು:

1. **ರಹಸ್ಯಗಳನ್ನು ಎಂದಿಗೂ ಕೋಡ್‌ನಲ್ಲಿ ಹಾರ್ಡ್‌ಕೋಡ್ ಮಾಡಬೇಡಿ**
   ```javascript
   // ❌ BAD
   const apiKey = "sk-proj-xxxxxxxxxxxxx";
   ```

2. **ಉತ್ಪಾದನೆಯಲ್ಲಿ ಸಂಪರ್ಕ ಸ್ಟ್ರಿಂಗ್‌ಗಳನ್ನು ಬಳಸಬೇಡಿ**
   ```javascript
   // ❌ BAD
   BlobServiceClient.fromConnectionString(process.env.STORAGE_CONNECTION_STRING)
   ```

3. **ಅತಿಯಾದ ಅನುಮತಿಗಳನ್ನು ನೀಡಬೇಡಿ**
   ```bicep
   // ❌ BAD - too much access
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8e3af657-a8ff-443c-a75c-2fe8c4bcb635')
   
   // ✅ GOOD - least privilege
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '2a2b9908-6ea1-4ae2-8e65-a410df84e7d1')
   ```

4. **ರಹಸ್ಯಗಳನ್ನು ಲಾಗ್ ಮಾಡಬೇಡಿ**
   ```javascript
   // ❌ BAD
   console.log('API Key:', apiKey);
   
   // ✅ GOOD
   console.log('API Key retrieved successfully');
   ```

5. **ಪರಿಸರಗಳ ನಡುವೆ ಉತ್ಪಾದನಾ ಗುರುತುಗಳನ್ನು ಹಂಚಿಕೊಳ್ಳಬೇಡಿ**
   ```bicep
   // ❌ BAD - same identity for dev and prod
   // ✅ GOOD - separate identities per environment
   ```

---

## ದೋಷನಿವಾರಣೆ ಮಾರ್ಗದರ್ಶಿ

### ಸಮಸ್ಯೆ: Azure Storage ಪ್ರವೇಶಿಸುವಾಗ “Unauthorized”

**ಲಕ್ಷಣಗಳು:**
```
Error: Unauthorized (403)
AuthorizationPermissionMismatch: This request is not authorized to perform this operation
```

**ರೋಗನಿರ್ಣಯ:**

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

**ಪರಿಹಾರಗಳು:**

1. **ಸರಿಯಾದ RBAC ಪಾತ್ರವನ್ನು ನೀಡಿ:**
```bash
STORAGE_ID=$(az storage account show --name mystorageaccount --resource-group rg-myapp --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Storage Blob Data Contributor" \
  --scope $STORAGE_ID
```

2. **ಅನುಮತಿಗಳು ಜಾರಿಗೆ ಬರುವವರೆಗೆ ಕಾಯಿರಿ (5-10 ನಿಮಿಷಗಳು ತೆಗೆದುಕೊಳ್ಳಬಹುದು):**
```bash
# Check role assignment status
az role assignment list --assignee $PRINCIPAL_ID --scope $STORAGE_ID
```

3. **ಅಪ್ಲಿಕೇಶನ್ ಕೋಡ್ ಸರಿಯಾದ credential ಬಳಸುತ್ತಿದೆಯೇ ಪರಿಶೀಲಿಸಿ:**
```javascript
// Make sure you're using DefaultAzureCredential
const credential = new DefaultAzureCredential();
```

---

### ಸಮಸ್ಯೆ: Key Vault ಪ್ರವೇಶ ನಿರಾಕರಿಸಲಾಗಿದೆ

**ಲಕ್ಷಣಗಳು:**
```
Error: Forbidden (403)
The user, group or application does not have secrets get permission
```

**ರೋಗನಿರ್ಣಯ:**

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

**ಪರಿಹಾರಗಳು:**

1. **Key Vault‌ನಲ್ಲಿ RBAC ಸಕ್ರಿಯಗೊಳಿಸಿ:**
```bash
az keyvault update \
  --name $KV_NAME \
  --enable-rbac-authorization true
```

2. **Key Vault Secrets User ಪಾತ್ರವನ್ನು ನೀಡಿ:**
```bash
KV_ID=$(az keyvault show --name $KV_NAME --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Key Vault Secrets User" \
  --scope $KV_ID
```

---

### ಸಮಸ್ಯೆ: DefaultAzureCredential ಸ್ಥಳೀಯವಾಗಿ ವಿಫಲವಾಗುತ್ತದೆ

**ಲಕ್ಷಣಗಳು:**
```
Error: DefaultAzureCredential failed to retrieve a token
CredentialUnavailableError: No credential available
```

**ರೋಗನಿರ್ಣಯ:**

```bash
# Check if you're logged in
az account show

# Check Azure CLI authentication
az ad signed-in-user show
```

**ಪರಿಹಾರಗಳು:**

1. **Azure CLIಗೆ ಸೈನ್ ಇನ್ ಮಾಡಿ:**
```bash
az login
```

2. **Azure subscription ಹೊಂದಿಸಿ:**
```bash
az account set --subscription "Your Subscription Name"
```

3. **ಸ್ಥಳೀಯ ಅಭಿವೃದ್ಧಿಗಾಗಿ ಪರಿಸರ ಚರಗಳನ್ನು ಬಳಸಿ:**
```bash
export AZURE_TENANT_ID="your-tenant-id"
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
```

4. **ಅಥವಾ ಸ್ಥಳೀಯವಾಗಿ ಬೇರೆ credential ಬಳಸಿ:**
```javascript
const { DefaultAzureCredential, AzureCliCredential } = require('@azure/identity');

// Use AzureCliCredential for local dev
const credential = process.env.NODE_ENV === 'production' 
  ? new DefaultAzureCredential()
  : new AzureCliCredential();
```

---

### ಸಮಸ್ಯೆ: ಪಾತ್ರ ನಿಯೋಜನೆ ಜಾರಿಗೆ ಬರಲು ತುಂಬಾ ಸಮಯ ತೆಗೆದುಕೊಳ್ಳುತ್ತದೆ

**ಲಕ್ಷಣಗಳು:**
- ಪಾತ್ರವನ್ನು ಯಶಸ್ವಿಯಾಗಿ ನಿಯೋಜಿಸಲಾಗಿದೆ
- ಆದರೂ 403 ದೋಷಗಳು ಬರುತ್ತಿವೆ
- ಪ್ರವೇಶವು ಕೆಲವೊಮ್ಮೆ ಮಾತ್ರ ಲಭ್ಯ (ಕೆಲವೊಮ್ಮೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ, ಕೆಲವೊಮ್ಮೆ ಇಲ್ಲ)

**ವಿವರಣೆ:**
Azure RBAC ಬದಲಾವಣೆಗಳು ಜಾಗತಿಕವಾಗಿ ಜಾರಿಗೆ ಬರಲು 5-10 ನಿಮಿಷಗಳು ತೆಗೆದುಕೊಳ್ಳಬಹುದು.

**ಪರಿಹಾರ:**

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

## ವೆಚ್ಚದ ಪರಿಗಣನೆಗಳು

### ನಿರ್ವಹಿತ ಗುರುತಿನ ವೆಚ್ಚಗಳು

| ಸಂಪನ್ಮೂಲ | ವೆಚ್ಚ |
|----------|------|
| **ನಿರ್ವಹಿತ ಗುರುತು** | 🆓 **ಉಚಿತ** - ಯಾವುದೇ ಶುಲ್ಕವಿಲ್ಲ |
| **RBAC ಪಾತ್ರ ನಿಯೋಜನೆಗಳು** | 🆓 **ಉಚಿತ** - ಯಾವುದೇ ಶುಲ್ಕವಿಲ್ಲ |
| **Microsoft Entra ID ಟೋಕನ್ ವಿನಂತಿಗಳು** | 🆓 **ಉಚಿತ** - ಒಳಗೊಂಡಿದೆ |
| **Key Vault ಕಾರ್ಯಾಚರಣೆಗಳು** | $ಪ್ರತಿ 10,000 ಕಾರ್ಯಾಚರಣೆಗಳಿಗೆ 0.03 |
| **Key Vault ರಹಸ್ಯ ಸಂಗ್ರಹಣೆ** | ಪ್ರಸ್ತುತ ಬೆಲೆಯನ್ನು ಪರಿಶೀಲಿಸಿ; ಪ್ರತಿ ರಹಸ್ಯಕ್ಕೆ ಮಾಸಿಕ ಸಂಗ್ರಹಣಾ ಶುಲ್ಕವಿದೆ ಎಂದು ಊಹಿಸಬೇಡಿ |

**ನಿರ್ವಹಿತ ಗುರುತು ಹಣವನ್ನು ಉಳಿಸುತ್ತದೆ, ಏಕೆಂದರೆ ಅದು:**
- ✅ ಸೇವೆಯಿಂದ ಸೇವೆಗೆ ದೃಢೀಕರಣಕ್ಕಾಗಿ Key Vault ಕಾರ್ಯಾಚರಣೆಗಳನ್ನು ತೆಗೆದುಹಾಕುತ್ತದೆ
- ✅ ಭದ್ರತಾ ಘಟನೆಗಳನ್ನು ಕಡಿಮೆ ಮಾಡುತ್ತದೆ (ಸೋರಿಕೆಯಾದ ರುಜುವಾತುಗಳಿಲ್ಲ)
- ✅ ಕಾರ್ಯಾಚರಣೆಯ ಹೊರೆ ಕಡಿಮೆ ಮಾಡುತ್ತದೆ (ಹಸ್ತಚಾಲಿತ ತಿರುಗಿಸುವಿಕೆ ಇಲ್ಲ)

ಅಪ್ಲಿಕೇಶನ್ ವಿನಂತಿಗಳ ಸಂಖ್ಯೆಯು Key Vault ಕಾರ್ಯಾಚರಣೆಗಳ ಸಂಖ್ಯೆಗೆ ಸಮನಲ್ಲ: ಕ್ಯಾಶಿಂಗ್ ಮತ್ತು ತಿರುಗಿಸುವಿಕೆಯ ಮಾದರಿಗಳು ರಹಸ್ಯ ಓದುವಿಕೆಯ ವೆಚ್ಚವನ್ನು ನಿರ್ಧರಿಸುತ್ತವೆ. ಗುರುತಿನಿಂದ ಗಣಕ/ಮತ್ತು ಸಂಗ್ರಹಣಾ ಶುಲ್ಕಗಳು ರದ್ದಾಗುವುದಿಲ್ಲ. ಪರಿಶೀಲಿಸಿ [Key Vault ಬೆಲೆ ವಿವರಗಳು](https://azure.microsoft.com/pricing/details/key-vault/) ಮತ್ತು ವಿನಂತಿಗಳ ಸಂಖ್ಯೆಯನ್ನು ಮಾತ್ರ ಆಧರಿಸಿ ಮಾಸಿಕ ಉಳಿತಾಯವನ್ನು ಊಹಿಸುವ ಬದಲು ನಿಮ್ಮ ಪ್ರದೇಶದ Azure Pricing Calculator ಅನ್ನು ಬಳಸಿ.

---

## ಇನ್ನಷ್ಟು ತಿಳಿಯಿರಿ

### ಅಧಿಕೃತ ದಸ್ತಾವೇಜುಗಳು
- [Azure Managed Identity](https://learn.microsoft.com/entra/identity/managed-identities-azure-resources/overview)
- [Azure RBAC](https://learn.microsoft.com/azure/role-based-access-control/overview)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/overview)
- [DefaultAzureCredential](https://learn.microsoft.com/dotnet/api/azure.identity.defaultazurecredential)

### SDK ದಸ್ತಾವೇಜುಗಳು
- [@azure/identity (Node.js)](https://www.npmjs.com/package/@azure/identity)
- [Azure.Identity (C#)](https://www.nuget.org/packages/Azure.Identity/)
- [azure-identity (Python)](https://pypi.org/project/azure-identity/)

### ಈ ಕೋರ್ಸ್‌ನ ಮುಂದಿನ ಹಂತಗಳು
- ← ಹಿಂದಿನದು: [ಕಾನ್ಫಿಗರೇಶನ್ ನಿರ್ವಹಣೆ](configuration.md)
- → ಮುಂದಿನದು: [ಕೋಡ್ ಮೂಲಕ ಮೂಲಸೌಕರ್ಯ](../chapter-04-infrastructure/README.md)
- 🏠 [ಕೋರ್ಸ್ ಮುಖಪುಟ](../../README.md)

### ಸಂಬಂಧಿತ ಉದಾಹರಣೆಗಳು
- [Microsoft Foundry Models ಚಾಟ್ ಉದಾಹರಣೆ](../../../../examples/azure-openai-chat) - Microsoft Foundry Models‌ಗಾಗಿ ನಿರ್ವಹಿತ ಗುರುತನ್ನು ಬಳಸುತ್ತದೆ
- [ಮೈಕ್ರೋಸರ್ವೀಸ್‌ಗಳ ಉದಾಹರಣೆ](../../../../examples/microservices) - ಬಹು-ಸೇವಾ ದೃಢೀಕರಣ ಮಾದರಿಗಳು

---

## ಸಾರಾಂಶ

**ನೀವು ಕಲಿತಿರುವುದು:**
- ✅ ಮೂರು ದೃಢೀಕರಣ ಮಾದರಿಗಳು (ಸಂಪರ್ಕ ಸ್ಟ್ರಿಂಗ್‌ಗಳು, Key Vault, ನಿರ್ವಹಿತ ಗುರುತು)
- ✅ AZD‌ನಲ್ಲಿ ನಿರ್ವಹಿತ ಗುರುತನ್ನು ಸಕ್ರಿಯಗೊಳಿಸುವುದು ಮತ್ತು ಕಾನ್ಫಿಗರ್ ಮಾಡುವುದು ಹೇಗೆ
- ✅ Azure ಸೇವೆಗಳಿಗಾಗಿ RBAC ಪಾತ್ರ ನಿಯೋಜನೆಗಳು
- ✅ ಮೂರನೇ ವ್ಯಕ್ತಿಯ ರಹಸ್ಯಗಳಿಗಾಗಿ Key Vault ಏಕೀಕರಣ
- ✅ ಬಳಕೆದಾರ-ನಿಯೋಜಿತ ಮತ್ತು ಸಿಸ್ಟಮ್-ನಿಯೋಜಿತ ಗುರುತುಗಳು
- ✅ ಭದ್ರತೆಯ ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು ಮತ್ತು ದೋಷನಿವಾರಣೆ

**ಮುಖ್ಯ ಅಂಶಗಳು:**
1. **ಉತ್ಪಾದನೆಯಲ್ಲಿ ಯಾವಾಗಲೂ ನಿರ್ವಹಿತ ಗುರುತನ್ನು ಬಳಸಿ** - ರಹಸ್ಯಗಳಿಲ್ಲ, ಸ್ವಯಂಚಾಲಿತ ತಿರುಗಿಸುವಿಕೆ
2. **ಕನಿಷ್ಠ-ಸವಲತ್ತು RBAC ಪಾತ್ರಗಳನ್ನು ಬಳಸಿ** - ಅಗತ್ಯವಿರುವ ಅನುಮತಿಗಳನ್ನು ಮಾತ್ರ ನೀಡಿ
3. **ಮೂರನೇ ವ್ಯಕ್ತಿಯ ಕೀಗಳನ್ನು Key Vault‌ನಲ್ಲಿ ಸಂಗ್ರಹಿಸಿ** - ರಹಸ್ಯಗಳ ಕೇಂದ್ರೀಕೃತ ನಿರ್ವಹಣೆ
4. **ಪ್ರತಿ ಪರಿಸರಕ್ಕೂ ಪ್ರತ್ಯೇಕ ಗುರುತುಗಳನ್ನು ಬಳಸಿ** - Dev, staging, prod ಪ್ರತ್ಯೇಕತೆ
5. **ಆಡಿಟ್ ಲಾಗಿಂಗ್ ಸಕ್ರಿಯಗೊಳಿಸಿ** - ಯಾರು ಯಾವುದನ್ನು ಪ್ರವೇಶಿಸಿದರು ಎಂಬುದನ್ನು ಪತ್ತೆಹಚ್ಚಿ

**ಮುಂದಿನ ಹಂತಗಳು:**
1. ಮೇಲಿನ ಪ್ರಾಯೋಗಿಕ ಅಭ್ಯಾಸಗಳನ್ನು ಪೂರ್ಣಗೊಳಿಸಿ
2. ಇರುವ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ಸಂಪರ್ಕ ಸ್ಟ್ರಿಂಗ್‌ಗಳಿಂದ ನಿರ್ವಹಿತ ಗುರುತಿಗೆ ವರ್ಗಾಯಿಸಿ
3. ಆರಂಭಿಕರ ನಿಯೋಜನಾ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಮತ್ತೊಮ್ಮೆ ನೋಡಿ: [ಮೊದಲ ಪ್ರಾಜೆಕ್ಟ್](../chapter-01-foundation/first-project.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->