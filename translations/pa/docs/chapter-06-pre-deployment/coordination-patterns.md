# ਮਲਟੀ-ਏਜੰਟ ਤਾਲਮੇਲ ਪੈਟਰਨ

⏱️ **ਅਨੁਮਾਨਿਤ ਸਮਾਂ**: ਪੜ੍ਹਨ ਲਈ 60-75 ਮਿੰਟ; ਲਾਗੂ ਕਰਨ ਲਈ ਕਈ ਘੰਟੇ | 💰 **ਅਨੁਮਾਨਿਤ ਲਾਗਤ**: ਵਰਕਲੋਡ 'ਤੇ ਨਿਰਭਰ | ⭐ **ਜਟਿਲਤਾ**: ਉੱਨਤ

**📚 ਸਿੱਖਣ ਦਾ ਮਾਰਗ:**
- ← ਪਿਛਲਾ: [ਸਮਰੱਥਾ ਯੋਜਨਾਬੰਦੀ](capacity-planning.md) - ਸਰੋਤਾਂ ਦਾ ਆਕਾਰ ਨਿਰਧਾਰਤ ਕਰਨ ਅਤੇ ਸਕੇਲ ਕਰਨ ਦੀਆਂ ਰਣਨੀਤੀਆਂ
- 🎯 **ਤੁਸੀਂ ਇੱਥੇ ਹੋ**: ਮਲਟੀ-ਏਜੰਟ ਤਾਲਮੇਲ ਪੈਟਰਨ (ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ, ਸੰਚਾਰ, ਸਥਿਤੀ ਪ੍ਰਬੰਧਨ)
- → ਅਗਲਾ: [SKU ਚੋਣ](sku-selection.md) - ਸਹੀ Azure ਸੇਵਾਵਾਂ ਦੀ ਚੋਣ
- 🏠 [ਕੋਰਸ ਮੁੱਖ ਪੰਨਾ](../../README.md)

---

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

ਇਹ ਪਾਠ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ:
- ਸਮਝੋਗੇ **ਮਲਟੀ-ਏਜੰਟ ਆਰਕੀਟੈਕਚਰ** ਦੇ ਪੈਟਰਨ ਅਤੇ ਇਹ ਕਦੋਂ ਵਰਤਣੇ ਹਨ
- ਲਾਗੂ ਕਰੋਗੇ **ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਪੈਟਰਨ** (ਕੇਂਦਰੀਕ੍ਰਿਤ, ਵਿਕੇਂਦਰੀਕ੍ਰਿਤ, ਪਦਾਨੁਕ੍ਰਮਿਕ)
- ਤਿਆਰ ਕਰੋਗੇ **ਏਜੰਟ ਸੰਚਾਰ** ਰਣਨੀਤੀਆਂ (ਸਿੰਕ੍ਰੋਨਸ, ਅਸਿੰਕ੍ਰੋਨਸ, ਇਵੈਂਟ-ਚਲਿਤ)
- ਪ੍ਰਬੰਧਿਤ ਕਰੋਗੇ **ਸਾਂਝੀ ਸਥਿਤੀ** ਵੰਡੇ ਹੋਏ ਏਜੰਟਾਂ ਵਿੱਚ
- ਤੈਨਾਤ ਕਰੋਗੇ **ਮਲਟੀ-ਏਜੰਟ ਸਿਸਟਮ** Azure 'ਤੇ AZD ਨਾਲ
- ਲਾਗੂ ਕਰੋਗੇ **ਤਾਲਮੇਲ ਪੈਟਰਨ** ਅਸਲ-ਦੁਨੀਆ ਦੇ AI ਦ੍ਰਿਸ਼ਾਂ ਲਈ
- ਵੰਡੇ ਹੋਏ ਏਜੰਟ ਸਿਸਟਮਾਂ ਦੀ ਨਿਗਰਾਨੀ ਅਤੇ ਡੀਬੱਗਿੰਗ ਕਰੋ

## ਮਲਟੀ-ਏਜੰਟ ਤਾਲਮੇਲ ਕਿਉਂ ਮਹੱਤਵਪੂਰਨ ਹੈ

### ਵਿਕਾਸ: ਇਕੱਲੇ ਏਜੰਟ ਤੋਂ ਮਲਟੀ-ਏਜੰਟ ਤੱਕ

**ਇਕੱਲਾ ਏਜੰਟ (ਸਰਲ):**
```
User → Agent → Response
```
- ✅ ਸਮਝਣਾ ਅਤੇ ਲਾਗੂ ਕਰਨਾ ਆਸਾਨ
- ✅ ਸਰਲ ਕਾਰਜਾਂ ਲਈ ਤੇਜ਼
- ❌ ਇਕੱਲੇ ਮਾਡਲ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਨਾਲ ਸੀਮਿਤ
- ❌ ਜਟਿਲ ਕਾਰਜਾਂ ਨੂੰ ਸਮਾਂਤਰ ਨਹੀਂ ਚਲਾ ਸਕਦਾ
- ❌ ਕੋਈ ਵਿਸ਼ੇਸ਼ੀਕਰਨ ਨਹੀਂ

**ਮਲਟੀ-ਏਜੰਟ ਸਿਸਟਮ (ਉੱਨਤ):**
```mermaid
graph TD
    Orchestrator[Orchestrator] --> Agent1[Agent1<br/>Plan]
    Orchestrator --> Agent2[Agent2<br/>Code]
    Orchestrator --> Agent3[Agent3<br/>Review]
```
- ✅ ਖਾਸ ਕਾਰਜਾਂ ਲਈ ਵਿਸ਼ੇਸ਼ੀਕ੍ਰਿਤ ਏਜੰਟ
- ✅ ਤੇਜ਼ੀ ਲਈ ਸਮਾਂਤਰ ਕਾਰਜ-ਨਿਰਵਾਹ
- ✅ ਮੋਡੀਊਲਰ ਅਤੇ ਸੰਭਾਲਣ ਵਿੱਚ ਆਸਾਨ
- ✅ ਜਟਿਲ ਵਰਕਫ਼ਲੋ ਲਈ ਬਿਹਤਰ
- ⚠️ ਤਾਲਮੇਲ ਤਰਕ ਦੀ ਲੋੜ

**ਉਦਾਹਰਨ**: ਇਕੱਲਾ ਏਜੰਟ ਉਸ ਵਿਅਕਤੀ ਵਰਗਾ ਹੈ ਜੋ ਸਾਰੇ ਕੰਮ ਕਰਦਾ ਹੈ। ਮਲਟੀ-ਏਜੰਟ ਇੱਕ ਅਜਿਹੀ ਟੀਮ ਵਰਗਾ ਹੈ ਜਿਸ ਦੇ ਹਰ ਮੈਂਬਰ ਕੋਲ ਖਾਸ ਹੁਨਰ ਹਨ (ਖੋਜਕਰਤਾ, ਕੋਡਰ, ਸਮੀਖਿਅਕ, ਲੇਖਕ) ਇਕੱਠੇ ਕੰਮ ਕਰਦੇ ਹੋਏ।

---

## ਮੁੱਖ ਤਾਲਮੇਲ ਪੈਟਰਨ

### ਪੈਟਰਨ 1: ਕ੍ਰਮਵਾਰ ਤਾਲਮੇਲ (ਜ਼ਿੰਮੇਵਾਰੀ ਦੀ ਲੜੀ)

**ਕਦੋਂ ਵਰਤਣਾ ਹੈ**: ਜਦੋਂ ਕਾਰਜਾਂ ਨੂੰ ਇੱਕ ਖਾਸ ਕ੍ਰਮ ਵਿੱਚ ਪੂਰਾ ਕਰਨਾ ਹੋਵੇ ਅਤੇ ਹਰ ਏਜੰਟ ਪਿਛਲੇ ਨਤੀਜੇ 'ਤੇ ਅੱਗੇ ਕੰਮ ਕਰੇ।

```mermaid
sequenceDiagram
    participant User
    participant Orchestrator
    participant Agent1 as Research Agent
    participant Agent2 as Writer Agent
    participant Agent3 as Editor Agent
    
    User->>Orchestrator: "Write article about AI"
    Orchestrator->>Agent1: Research topic
    Agent1-->>Orchestrator: Research results
    Orchestrator->>Agent2: Write draft (using research)
    Agent2-->>Orchestrator: Draft article
    Orchestrator->>Agent3: Edit and improve
    Agent3-->>Orchestrator: Final article
    Orchestrator-->>User: Polished article
    
    Note over User,Agent3: Sequential: Each step waits for previous
```

**ਫ਼ਾਇਦੇ:**
- ✅ ਡਾਟਾ ਦਾ ਸਪਸ਼ਟ ਪ੍ਰਵਾਹ
- ✅ ਡੀਬੱਗ ਕਰਨਾ ਆਸਾਨ
- ✅ ਕਾਰਜ-ਨਿਰਵਾਹ ਦਾ ਅਨੁਮਾਨਯੋਗ ਕ੍ਰਮ

**ਸੀਮਾਵਾਂ:**
- ❌ ਹੋਰ ਹੌਲੀ (ਸਮਾਂਤਰਤਾ ਨਹੀਂ)
- ❌ ਇੱਕ ਅਸਫਲਤਾ ਪੂਰੀ ਲੜੀ ਨੂੰ ਰੋਕ ਦਿੰਦੀ ਹੈ
- ❌ ਆਪਸੀ ਨਿਰਭਰਤਾ ਵਾਲੇ ਕਾਰਜ ਨਹੀਂ ਸੰਭਾਲ ਸਕਦਾ

**ਉਦਾਹਰਨਾਂ ਵਜੋਂ ਵਰਤੋਂ ਦੇ ਮਾਮਲੇ:**
- ਸਮੱਗਰੀ ਬਣਾਉਣ ਦੀ ਪਾਈਪਲਾਈਨ (ਖੋਜ → ਲਿਖਣਾ → ਸੰਪਾਦਨ → ਪ੍ਰਕਾਸ਼ਨ)
- ਕੋਡ ਬਣਾਉਣਾ (ਯੋਜਨਾ → ਲਾਗੂ ਕਰਨਾ → ਜਾਂਚ → ਤੈਨਾਤੀ)
- ਰਿਪੋਰਟ ਬਣਾਉਣਾ (ਡਾਟਾ ਇਕੱਠਾ ਕਰਨਾ → ਵਿਸ਼ਲੇਸ਼ਣ → ਦ੍ਰਿਸ਼ੀਕਰਨ → ਸਾਰ)

---

### ਪੈਟਰਨ 2: ਸਮਾਂਤਰ ਤਾਲਮੇਲ (ਫੈਨ-ਆਉਟ/ਫੈਨ-ਇਨ)

**ਕਦੋਂ ਵਰਤਣਾ ਹੈ**: ਸੁਤੰਤਰ ਕਾਰਜ ਇੱਕੋ ਸਮੇਂ ਚੱਲ ਸਕਦੇ ਹਨ ਅਤੇ ਅੰਤ ਵਿੱਚ ਨਤੀਜਿਆਂ ਨੂੰ ਜੋੜਿਆ ਜਾਂਦਾ ਹੈ।

```mermaid
graph TB
    User[User Request]
    Orchestrator[Orchestrator]
    Agent1[Analysis Agent]
    Agent2[Research Agent]
    Agent3[Data Agent]
    Aggregator[Result Aggregator]
    Response[Combined Response]
    
    User --> Orchestrator
    Orchestrator --> Agent1
    Orchestrator --> Agent2
    Orchestrator --> Agent3
    Agent1 --> Aggregator
    Agent2 --> Aggregator
    Agent3 --> Aggregator
    Aggregator --> Response
    
    style Orchestrator fill:#2196F3,stroke:#1976D2,stroke-width:3px,color:#fff
    style Aggregator fill:#4CAF50,stroke:#388E3C,stroke-width:3px,color:#fff
```

**ਫ਼ਾਇਦੇ:**
- ✅ ਤੇਜ਼ (ਸਮਾਂਤਰ ਕਾਰਜ-ਨਿਰਵਾਹ)
- ✅ ਨੁਕਸ-ਸਹਿਣਸ਼ੀਲ (ਅਧੂਰੇ ਨਤੀਜੇ ਸਵੀਕਾਰਯੋਗ)
- ✅ ਹਰੀਜ਼ਾਂਟਲ ਤੌਰ 'ਤੇ ਸਕੇਲ ਹੁੰਦਾ ਹੈ

**ਸੀਮਾਵਾਂ:**
- ⚠️ ਨਤੀਜੇ ਗ਼ੈਰ-ਕ੍ਰਮ ਵਿੱਚ ਆ ਸਕਦੇ ਹਨ
- ⚠️ ਇਕੱਠੇ ਕਰਨ ਲਈ ਤਰਕ ਦੀ ਲੋੜ
- ⚠️ ਜਟਿਲ ਸਥਿਤੀ ਪ੍ਰਬੰਧਨ

**ਉਦਾਹਰਨਾਂ ਵਜੋਂ ਵਰਤੋਂ ਦੇ ਮਾਮਲੇ:**
- ਕਈ ਸਰੋਤਾਂ ਤੋਂ ਡਾਟਾ ਇਕੱਠਾ ਕਰਨਾ (APIs + ਡਾਟਾਬੇਸ + ਵੈੱਬ ਸਕ੍ਰੇਪਿੰਗ)
- ਮੁਕਾਬਲੇਬਾਜ਼ੀ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ (ਕਈ ਮਾਡਲ ਹੱਲ ਬਣਾਉਂਦੇ ਹਨ, ਸਭ ਤੋਂ ਵਧੀਆ ਚੁਣਿਆ ਜਾਂਦਾ ਹੈ)
- ਅਨੁਵਾਦ ਸੇਵਾਵਾਂ (ਇੱਕੋ ਸਮੇਂ ਕਈ ਭਾਸ਼ਾਵਾਂ ਵਿੱਚ ਅਨੁਵਾਦ)

---

### ਪੈਟਰਨ 3: ਪਦਾਨੁਕ੍ਰਮਿਕ ਤਾਲਮੇਲ (ਪ੍ਰਬੰਧਕ-ਕਰਮਚਾਰੀ)

**ਕਦੋਂ ਵਰਤਣਾ ਹੈ**: ਉਪ-ਕਾਰਜਾਂ ਵਾਲੇ ਜਟਿਲ ਵਰਕਫ਼ਲੋ, ਜਿੱਥੇ ਕੰਮ ਸੌਂਪਣ ਦੀ ਲੋੜ ਹੋਵੇ।

```mermaid
graph TB
    Master[Master Orchestrator]
    Manager1[Research Manager]
    Manager2[Content Manager]
    W1[Web Scraper]
    W2[Paper Analyzer]
    W3[Writer]
    W4[Editor]
    
    Master --> Manager1
    Master --> Manager2
    Manager1 --> W1
    Manager1 --> W2
    Manager2 --> W3
    Manager2 --> W4
    
    style Master fill:#FF9800,stroke:#F57C00,stroke-width:3px,color:#fff
    style Manager1 fill:#2196F3,stroke:#1976D2,stroke-width:2px,color:#fff
    style Manager2 fill:#2196F3,stroke:#1976D2,stroke-width:2px,color:#fff
```

**ਫ਼ਾਇਦੇ:**
- ✅ ਜਟਿਲ ਵਰਕਫ਼ਲੋ ਸੰਭਾਲਦਾ ਹੈ
- ✅ ਮੋਡੀਊਲਰ ਅਤੇ ਸੰਭਾਲਣ ਵਿੱਚ ਆਸਾਨ
- ✅ ਜ਼ਿੰਮੇਵਾਰੀਆਂ ਦੀਆਂ ਹੱਦਾਂ ਸਪਸ਼ਟ

**ਸੀਮਾਵਾਂ:**
- ⚠️ ਵਧੇਰੇ ਜਟਿਲ ਆਰਕੀਟੈਕਚਰ
- ⚠️ ਵੱਧ ਲੈਟੈਂਸੀ (ਤਾਲਮੇਲ ਦੀਆਂ ਕਈ ਪਰਤਾਂ)
- ⚠️ ਸੁਧਰੇ ਹੋਏ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਦੀ ਲੋੜ

**ਉਦਾਹਰਨਾਂ ਵਜੋਂ ਵਰਤੋਂ ਦੇ ਮਾਮਲੇ:**
- ਐਂਟਰਪ੍ਰਾਈਜ਼ ਦਸਤਾਵੇਜ਼ ਪ੍ਰੋਸੈਸਿੰਗ (ਵਰਗੀਕਰਨ → ਰੂਟ ਕਰਨਾ → ਪ੍ਰੋਸੈਸ ਕਰਨਾ → ਪੁਰਾਲੇਖ ਵਿੱਚ ਰੱਖਣਾ)
- ਬਹੁ-ਪੜਾਅ ਡਾਟਾ ਪਾਈਪਲਾਈਨਾਂ (ਇੰਜੈਸਟ → ਸਾਫ਼ ਕਰਨਾ → ਰੂਪਾਂਤਰਿਤ ਕਰਨਾ → ਵਿਸ਼ਲੇਸ਼ਣ → ਰਿਪੋਰਟ)
- ਜਟਿਲ ਆਟੋਮੇਸ਼ਨ ਵਰਕਫ਼ਲੋ (ਯੋਜਨਾਬੰਦੀ → ਸਰੋਤਾਂ ਦੀ ਵੰਡ → ਕਾਰਜ-ਨਿਰਵਾਹ → ਨਿਗਰਾਨੀ)

---

### ਪੈਟਰਨ 4: ਇਵੈਂਟ-ਚਲਿਤ ਤਾਲਮੇਲ (ਪਬਲਿਸ਼-ਸਬਸਕ੍ਰਾਈਬ)

**ਕਦੋਂ ਵਰਤਣਾ ਹੈ**: ਜਦੋਂ ਏਜੰਟਾਂ ਨੂੰ ਇਵੈਂਟਾਂ 'ਤੇ ਪ੍ਰਤੀਕਿਰਿਆ ਦੇਣੀ ਹੋਵੇ ਅਤੇ ਢਿੱਲਾ ਜੋੜ ਚਾਹੀਦਾ ਹੋਵੇ।

```mermaid
sequenceDiagram
    participant Agent1 as Data Collector
    participant EventBus as Azure Service Bus
    participant Agent2 as Analyzer
    participant Agent3 as Notifier
    participant Agent4 as Archiver
    
    Agent1->>EventBus: Publish "DataReceived" event
    EventBus->>Agent2: Subscribe: Analyze data
    EventBus->>Agent3: Subscribe: Send notification
    EventBus->>Agent4: Subscribe: Archive data
    
    Note over Agent1,Agent4: All subscribers process independently
    
    Agent2->>EventBus: Publish "AnalysisComplete" event
    EventBus->>Agent3: Subscribe: Send analysis report
```

**ਫ਼ਾਇਦੇ:**
- ✅ ਏਜੰਟਾਂ ਵਿਚਕਾਰ ਢਿੱਲਾ ਜੋੜ
- ✅ ਨਵੇਂ ਏਜੰਟ ਜੋੜਨਾ ਆਸਾਨ (ਸਿਰਫ਼ ਸਬਸਕ੍ਰਾਈਬ ਕਰੋ)
- ✅ ਅਸਿੰਕ੍ਰੋਨਸ ਪ੍ਰੋਸੈਸਿੰਗ
- ✅ ਲਚਕੀਲਾ (ਸੁਨੇਹਿਆਂ ਦੀ ਸਥਿਰਤਾ)

**ਸੀਮਾਵਾਂ:**
- ⚠️ ਆਖ਼ਿਰਕਾਰ ਇਕਸਾਰਤਾ
- ⚠️ ਜਟਿਲ ਡੀਬੱਗਿੰਗ
- ⚠️ ਸੁਨੇਹਿਆਂ ਦੇ ਕ੍ਰਮ ਦੀਆਂ ਚੁਣੌਤੀਆਂ

**ਉਦਾਹਰਨਾਂ ਵਜੋਂ ਵਰਤੋਂ ਦੇ ਮਾਮਲੇ:**
- ਰੀਅਲ-ਟਾਈਮ ਨਿਗਰਾਨੀ ਸਿਸਟਮ (ਚੇਤਾਵਨੀਆਂ, ਡੈਸ਼ਬੋਰਡ, ਲੌਗ)
- ਬਹੁ-ਚੈਨਲ ਸੂਚਨਾਵਾਂ (ਈਮੇਲ, SMS, ਪੁਸ਼, Slack)
- ਡਾਟਾ ਪ੍ਰੋਸੈਸਿੰਗ ਪਾਈਪਲਾਈਨਾਂ (ਇੱਕੋ ਡਾਟਾ ਦੇ ਕਈ ਖਪਤਕਾਰ)

---

### ਪੈਟਰਨ 5: ਸਹਿਮਤੀ-ਅਧਾਰਿਤ ਤਾਲਮੇਲ (ਵੋਟਿੰਗ/ਕੋਰਮ)

**ਕਦੋਂ ਵਰਤਣਾ ਹੈ**: ਅੱਗੇ ਵਧਣ ਤੋਂ ਪਹਿਲਾਂ ਕਈ ਏਜੰਟਾਂ ਦੀ ਸਹਿਮਤੀ ਲੋੜੀਂਦੀ ਹੋਵੇ।

```mermaid
graph TB
    Input[Input Task]
    Agent1[Agent 1: gpt-4.1]
    Agent2[Agent 2: Claude]
    Agent3[Agent 3: Gemini]
    Voter[Consensus Voter]
    Output[Agreed Output]
    
    Input --> Agent1
    Input --> Agent2
    Input --> Agent3
    Agent1 --> Voter
    Agent2 --> Voter
    Agent3 --> Voter
    Voter --> Output
    
    style Voter fill:#9C27B0,stroke:#7B1FA2,stroke-width:3px,color:#fff
```

**ਫ਼ਾਇਦੇ:**
- ✅ ਵਧੇਰੇ ਸ਼ੁੱਧਤਾ (ਕਈ ਰਾਏ)
- ✅ ਨੁਕਸ-ਸਹਿਣਸ਼ੀਲ (ਘੱਟ ਗਿਣਤੀ ਦੀਆਂ ਅਸਫਲਤਾਵਾਂ ਸਵੀਕਾਰਯੋਗ)
- ✅ ਗੁਣਵੱਤਾ ਭਰੋਸਾ ਅੰਦਰੂਨੀ ਤੌਰ 'ਤੇ ਸ਼ਾਮਲ

**ਸੀਮਾਵਾਂ:**
- ❌ ਮਹਿੰਗਾ (ਕਈ ਮਾਡਲ ਕਾਲਾਂ)
- ❌ ਹੋਰ ਹੌਲੀ (ਸਾਰੇ ਏਜੰਟਾਂ ਦੀ ਉਡੀਕ)
- ⚠️ ਟਕਰਾਅ ਹੱਲ ਕਰਨ ਦੀ ਲੋੜ

**ਉਦਾਹਰਨਾਂ ਵਜੋਂ ਵਰਤੋਂ ਦੇ ਮਾਮਲੇ:**
- ਸਮੱਗਰੀ ਸੰਚਾਲਨ (ਕਈ ਮਾਡਲ ਸਮੱਗਰੀ ਦੀ ਸਮੀਖਿਆ ਕਰਦੇ ਹਨ)
- ਕੋਡ ਸਮੀਖਿਆ (ਕਈ ਲਿੰਟਰ/ਵਿਸ਼ਲੇਸ਼ਕ)
- ਡਾਕਟਰੀ ਨਿਦਾਨ (ਕਈ AI ਮਾਡਲ, ਮਾਹਰ ਵੱਲੋਂ ਪ੍ਰਮਾਣਿਕਤਾ)

---

## ਆਰਕੀਟੈਕਚਰ ਦੀ ਝਲਕ

### Azure 'ਤੇ ਪੂਰਾ ਮਲਟੀ-ਏਜੰਟ ਸਿਸਟਮ

```mermaid
graph TB
    User[User/API Client]
    APIM[Azure API Management]
    Orchestrator[Orchestrator Service<br/>Container App]
    ServiceBus[Azure Service Bus<br/>Queues / Topics]
    
    Agent1[Research Agent<br/>Container App]
    Agent2[Writer Agent<br/>Container App]
    Agent3[Analyst Agent<br/>Container App]
    Agent4[Reviewer Agent<br/>Container App]
    
    CosmosDB[(Cosmos DB<br/>Shared State)]
    Storage[Azure Storage<br/>Artifacts]
    AppInsights[Application Insights<br/>Monitoring]
    
    User --> APIM
    APIM --> Orchestrator
    
    Orchestrator --> ServiceBus
    ServiceBus --> Agent1
    ServiceBus --> Agent2
    ServiceBus --> Agent3
    ServiceBus --> Agent4
    
    Agent1 --> CosmosDB
    Agent2 --> CosmosDB
    Agent3 --> CosmosDB
    Agent4 --> CosmosDB
    
    Agent1 --> Storage
    Agent2 --> Storage
    Agent3 --> Storage
    Agent4 --> Storage
    
    Orchestrator -.-> AppInsights
    Agent1 -.-> AppInsights
    Agent2 -.-> AppInsights
    Agent3 -.-> AppInsights
    Agent4 -.-> AppInsights
    
    style Orchestrator fill:#FF9800,stroke:#F57C00,stroke-width:3px,color:#fff
    style ServiceBus fill:#9C27B0,stroke:#7B1FA2,stroke-width:3px,color:#fff
    style CosmosDB fill:#4CAF50,stroke:#388E3C,stroke-width:3px,color:#fff
```

**ਮੁੱਖ ਭਾਗ:**

| ਭਾਗ | ਮਕਸਦ | Azure ਸੇਵਾ |
|-----------|---------|---------------|
| **API ਗੇਟਵੇ** | ਦਾਖ਼ਲਾ ਬਿੰਦੂ, ਦਰ ਸੀਮਾ ਨਿਰਧਾਰਨ, ਪ੍ਰਮਾਣੀਕਰਨ | API Management |
| **ਆਰਕੈਸਟ੍ਰੇਟਰ** | ਏਜੰਟ ਵਰਕਫ਼ਲੋ ਦਾ ਤਾਲਮੇਲ ਕਰਦਾ ਹੈ | Container Apps |
| **ਸੁਨੇਹਾ ਕਤਾਰ** | ਅਸਿੰਕ੍ਰੋਨਸ ਸੰਚਾਰ | Service Bus / Event Hubs |
| **ਏਜੰਟ** | ਵਿਸ਼ੇਸ਼ੀਕ੍ਰਿਤ AI ਵਰਕਰ | Container Apps / Functions |
| **ਸਥਿਤੀ ਸਟੋਰ** | ਸਾਂਝੀ ਸਥਿਤੀ, ਕਾਰਜ ਟਰੈਕਿੰਗ | Cosmos DB |
| **ਆਰਟੀਫੈਕਟ ਸਟੋਰੇਜ** | ਦਸਤਾਵੇਜ਼, ਨਤੀਜੇ, ਲੌਗ | Blob Storage |
| **ਨਿਗਰਾਨੀ** | ਵੰਡਿਆ ਟ੍ਰੇਸਿੰਗ, ਲੌਗ | Application Insights |

Service Bus ਕਤਾਰਾਂ/ਟੌਪਿਕ ਅਤੇ Event Hubs ਵੱਖ-ਵੱਖ ਡਿਲਿਵਰੀ/ਅਤੇ ਖਪਤ ਮਾਡਲਾਂ ਵਾਲੀਆਂ ਵੱਖਰੀਆਂ ਸੇਵਾਵਾਂ ਹਨ; Event Hubs ਹੇਠਾਂ ਦਿੱਤੇ Service Bus ਵਰਕਰ ਕੋਡ ਦਾ ਸਿੱਧਾ ਬਦਲ ਨਹੀਂ ਹੈ। ਸਿਰਫ਼ ਸਮਾਂਤਰਤਾ, ਸਥਿਰ ਸੁਨੇਹੇ ਅਤੇ ਮਾਡਲ ਵੋਟਿੰਗ ਨਾਲ ਨੁਕਸ-ਸਹਿਣਸ਼ੀਲਤਾ ਜਾਂ ਵਧੇਰੇ ਸ਼ੁੱਧਤਾ ਦੀ ਗਾਰੰਟੀ ਨਹੀਂ ਮਿਲਦੀ।

---

## ਪੂਰਵ-ਲੋੜਾਂ

### ਲੋੜੀਂਦੇ ਟੂਲ

```bash
# Verify Azure Developer CLI
azd version
# Command reference baseline: azd 1.37.2

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher

# Verify Docker (for local testing)
docker --version
# ✅ Expected: Docker version 20.10 or higher
```

### Azure ਲੋੜਾਂ

- ਕਿਰਿਆਸ਼ੀਲ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ
- ਇਹ ਬਣਾਉਣ ਦੀਆਂ ਇਜਾਜ਼ਤਾਂ:
  - Container Apps
  - Service Bus ਨੇਮਸਪੇਸ
  - Cosmos DB ਖਾਤੇ
  - ਸਟੋਰੇਜ ਖਾਤੇ
  - Application Insights

### ਪੂਰਵ-ਲੋੜੀਂਦਾ ਗਿਆਨ

ਤੁਹਾਨੂੰ ਇਹ ਪੂਰਾ ਕਰ ਲੈਣਾ ਚਾਹੀਦਾ ਹੈ:
- [ਸੰਰਚਨਾ ਪ੍ਰਬੰਧਨ](../chapter-03-configuration/configuration.md)
- [ਪ੍ਰਮਾਣੀਕਰਨ ਅਤੇ ਸੁਰੱਖਿਆ](../chapter-03-configuration/authsecurity.md)
- [ਮਾਈਕ੍ਰੋਸਰਵਿਸਜ਼ ਉਦਾਹਰਨ](../../../../examples/microservices)

---

## ਲਾਗੂ ਕਰਨ ਦੀ ਗਾਈਡ

> **ਡਿਜ਼ਾਈਨ ਦੇ ਟੁਕੜੇ, ਤੈਨਾਤੀ-ਯੋਗ ਲੈਬ ਨਹੀਂ:** ਪ੍ਰੋਜੈਕਟ ਟ੍ਰੀ ਅਤੇ `File:` ਹੇਠਾਂ ਦਿੱਤੇ ਲੇਬਲ ਤੁਹਾਡੇ ਆਪਣੇ ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਬਣਾਈਆਂ ਜਾਣ ਵਾਲੀਆਂ ਫ਼ਾਈਲਾਂ ਬਾਰੇ ਹਨ; ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਪੂਰੀ `multi-agent-system` ਐਪਲੀਕੇਸ਼ਨ ਨਹੀਂ ਹੈ। ਗੁੰਮ ਭਾਗਾਂ ਵਿੱਚ main/ਪੈਰਾਮੀਟਰ ਟੈਮਪਲੇਟ, Container Apps ਵਾਤਾਵਰਨ/ਰਜਿਸਟਰੀ, Dockerfiles ਅਤੇ ਡਿਪੈਂਡੈਂਸੀ ਲੌਕ, Cosmos ਡਾਟਾਬੇਸ/ਕੰਟੇਨਰ ਸੈੱਟਅੱਪ, ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ, ਆਈਡੈਂਟਿਟੀ/ਰੋਲ ਸੰਰਚਨਾ, ਸਕੇਲਿੰਗ ਨਿਯਮ ਅਤੇ ਸਮਾਂਤਰ ਵਰਕਰ/ਕਤਾਰਾਂ ਸ਼ਾਮਲ ਹਨ। ਇਹ ਉਮੀਦ ਨਾ ਕਰੋ ਕਿ `azd init` ਇਹ ਫ਼ਾਈਲਾਂ ਬਣਾਉਣ ਜਾਂ `azd up` ਇਨ੍ਹਾਂ ਸਨਿੱਪਟਾਂ ਨੂੰ ਬਿਨਾਂ ਬਦਲਾਅ ਤੈਨਾਤ ਕਰਨ ਲਈ। ਚੱਲਣਯੋਗ ਸ਼ੁਰੂਆਤੀ ਬਿੰਦੂ ਵਾਸਤੇ, ਪੂਰਾ ਕਰੋ [ਮਲਟੀ-ਏਜੰਟ ਦੇ ਮੂਲ ਸਿਧਾਂਤ](../chapter-05-multi-agent/multi-agent-basics.md).

**ਰਨਟਾਈਮ ਦੀਆਂ ਧਾਰਣਾਵਾਂ:** Python 3.10+, `azure-servicebus`, `azure-cosmos`, `openai`, Flask, ਅਤੇ (ਨਿਗਰਾਨੀ ਲਈ) `azure-monitor-opentelemetry`; ਹਰੇਕ ਸੇਵਾ ਇਮੇਜ ਵਿੱਚ Python ਇੰਪੋਰਟ ਪਾਥ ਵਿੱਚ ਰੱਖੋ। Cosmos `shared` ਕੰਟੇਨਰ ਪਹਿਲਾਂ ਹੀ ਮੌਜੂਦ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ, ਜਿਸ ਦੀ ਪਾਰਟੀਸ਼ਨ ਕੁੰਜੀ `agent-state/tasks` ਹੋਵੇ। ਕੁੰਜੀ-ਅਧਾਰਿਤ ਕਨੈਕਸ਼ਨ ਇਹਨਾਂ ਟੁਕੜਿਆਂ ਨੂੰ ਸਰਲ ਬਣਾਉਂਦੇ ਹਨ, ਪਰ ਇਹ ਉਤਪਾਦਨ ਲਈ ਸਿਫ਼ਾਰਸ਼ ਨਹੀਂ: ਸੀਮਿਤ-ਸਕੋਪ ਵਾਲੀਆਂ Service Bus `/id`Cosmos/OpenAI ਡਾਟਾ-ਪਲੇਨ ਰੋਲਾਂ ਨਾਲ ਮੈਨੇਜਡ ਆਈਡੈਂਟਿਟੀ ਨੂੰ ਤਰਜੀਹ ਦਿਓ। ਆਉਟਪੁੱਟ ਜਾਂ ਲੌਗ ਵਿੱਚ ਕੁੰਜੀਆਂ ਨਾ ਵਿਖਾਓ।/Service Bus ਡਿਲਿਵਰੀ ਘੱਟੋ-ਘੱਟ ਇੱਕ ਵਾਰ ਹੁੰਦੀ ਹੈ

ਘੱਟੋ-ਘੱਟ ਇੱਕ ਵਾਰ **ਹਰ ਕਾਰਜ ਲਈ ਇਡੈਂਪੋਟੈਂਸੀ ਸਥਾਈ ਤੌਰ 'ਤੇ ਸੰਭਾਲੋ**. ਅਤੇ ਪੜਾਅ **ਆਸ਼ਾਵਾਦੀ ਸਮਕਾਲੀਕਰਨ ਵਰਤੋ**, ETags (ਪੜ੍ਹਨ) ਸੋਧਣ/ਲਿਖਣ ਦੀ ਸਥਿਤੀ ਲਈ, ਅਤੇ ਲੰਮੀ ਪ੍ਰੋਸੈਸਿੰਗ ਦੌਰਾਨ ਸੁਨੇਹਾ ਲੌਕ ਨਵੀਨੀਕਰਣ ਕਰੋ। ਹੇਠਾਂ ਦਿੱਤਾ ਸਧਾਰਨ ਸਥਿਤੀ ਪ੍ਰਬੰਧਕ ਸਿਰਫ਼ ਕ੍ਰਮਵਾਰ ਹੈ ਅਤੇ ਇਹ ਉਤਪਾਦਨ-ਪੱਧਰੀ ਗਾਰੰਟੀਆਂ ਲਾਗੂ ਨਹੀਂ ਕਰਦਾ।/ਲਿਖਣ ਦੀ ਸਥਿਤੀ ਲਈ, ਅਤੇ ਲੰਮੀ ਪ੍ਰੋਸੈਸਿੰਗ ਦੌਰਾਨ ਸੁਨੇਹਾ ਲੌਕ ਨਵੀਨੀਕਰਣ ਕਰੋ। ਹੇਠਾਂ ਦਿੱਤਾ ਸਧਾਰਨ ਸਥਿਤੀ ਪ੍ਰਬੰਧਕ ਸਿਰਫ਼ ਕ੍ਰਮਵਾਰ ਹੈ ਅਤੇ ਇਹ ਉਤਪਾਦਨ-ਪੱਧਰੀ ਗਾਰੰਟੀਆਂ ਲਾਗੂ ਨਹੀਂ ਕਰਦਾ।

### ਪ੍ਰੋਜੈਕਟ ਬਣਤਰ

```
multi-agent-system/
├── azure.yaml                    # AZD configuration
├── infra/
│   ├── main.bicep               # Main infrastructure
│   ├── core/
│   │   ├── servicebus.bicep     # Message queue
│   │   ├── cosmos.bicep         # State store
│   │   ├── storage.bicep        # Artifact storage
│   │   └── monitoring.bicep     # Application Insights
│   └── app/
│       ├── orchestrator.bicep   # Orchestrator service
│       └── agent.bicep          # Agent template
└── src/
    ├── orchestrator/            # Orchestration logic
    │   ├── app.py
    │   ├── workflows.py
    │   └── Dockerfile
    ├── agents/
    │   ├── research/            # Research agent
    │   ├── writer/              # Writer agent
    │   ├── analyst/             # Analyst agent
    │   └── reviewer/            # Reviewer agent
    └── shared/
        ├── state_manager.py     # Shared state logic
        └── message_handler.py   # Message handling
```

---

## ਪਾਠ 1: ਕ੍ਰਮਵਾਰ ਤਾਲਮੇਲ ਪੈਟਰਨ

### ਲਾਗੂਕਰਨ: ਸਮੱਗਰੀ ਬਣਾਉਣ ਦੀ ਪਾਈਪਲਾਈਨ

ਆਓ ਕ੍ਰਮਵਾਰ ਪਾਈਪਲਾਈਨ ਬਣਾਈਏ: ਖੋਜ → ਲਿਖਣਾ → ਸੰਪਾਦਨ। ਪ੍ਰਕਾਸ਼ਨ ਇਸ ਉਦਾਹਰਨ ਤੋਂ ਬਾਹਰ ਹੈ।

### 1. AZD ਸੰਰਚਨਾ

**ਫ਼ਾਈਲ: `azure.yaml`**

```yaml
name: content-pipeline
metadata:
  template: multi-agent-sequential@1.0.0

services:
  orchestrator:
    project: ./src/orchestrator
    language: python
    host: containerapp
  
  research-agent:
    project: ./src/agents/research
    language: python
    host: containerapp
  
  writer-agent:
    project: ./src/agents/writer
    language: python
    host: containerapp
  
  editor-agent:
    project: ./src/agents/editor
    language: python
    host: containerapp
```

### 2. ਬੁਨਿਆਦੀ ਢਾਂਚਾ: ਤਾਲਮੇਲ ਲਈ Service Bus

**ਫ਼ਾਈਲ: `infra/core/servicebus.bicep`**

```bicep
param name string
param location string
param tags object = {}

resource serviceBusNamespace 'Microsoft.ServiceBus/namespaces@2022-10-01-preview' = {
  name: name
  location: location
  tags: tags
  sku: {
    name: 'Standard'
    tier: 'Standard'
  }
  properties: {
    minimumTlsVersion: '1.2'
  }
}

// Queue for orchestrator → research agent
resource researchQueue 'Microsoft.ServiceBus/namespaces/queues@2022-10-01-preview' = {
  parent: serviceBusNamespace
  name: 'research-tasks'
  properties: {
    maxDeliveryCount: 3
    lockDuration: 'PT5M'
    deadLetteringOnMessageExpiration: true
  }
}

// Queue for research agent → writer agent
resource writerQueue 'Microsoft.ServiceBus/namespaces/queues@2022-10-01-preview' = {
  parent: serviceBusNamespace
  name: 'writer-tasks'
  properties: {
    maxDeliveryCount: 3
    lockDuration: 'PT5M'
  }
}

// Queue for writer agent → editor agent
resource editorQueue 'Microsoft.ServiceBus/namespaces/queues@2022-10-01-preview' = {
  parent: serviceBusNamespace
  name: 'editor-tasks'
  properties: {
    maxDeliveryCount: 3
    lockDuration: 'PT5M'
  }
}

output namespace string = serviceBusNamespace.name
// Do not output RootManageSharedAccessKey. Resolve scoped credentials
// securely or use managed identity in the application and scale rules.
```

### 3. ਸਾਂਝਾ ਸਥਿਤੀ ਪ੍ਰਬੰਧਕ

**ਫ਼ਾਈਲ: `src/shared/state_manager.py`**

```python
from azure.cosmos import CosmosClient, PartitionKey
from datetime import datetime, timezone
import os

class StateManager:
    """Manages shared state across agents using Cosmos DB"""
    
    def __init__(self):
        endpoint = os.environ['COSMOS_ENDPOINT']
        key = os.environ['COSMOS_KEY']
        
        self.client = CosmosClient(endpoint, key)
        self.database = self.client.get_database_client('agent-state')
        self.container = self.database.get_container_client('tasks')
    
    def create_task(self, task_id: str, task_type: str, input_data: dict):
        """Create a new task"""
        task = {
            'id': task_id,
            'type': task_type,
            'status': 'pending',
            'input': input_data,
            'created_at': datetime.now(timezone.utc).isoformat(),
            'steps': []
        }
        self.container.create_item(task)
        return task
    
    def update_task_step(self, task_id: str, step_name: str, result: dict):
        """Update task with completed step"""
        task = self.container.read_item(task_id, partition_key=task_id)
        
        task['steps'].append({
            'name': step_name,
            'completed_at': datetime.now(timezone.utc).isoformat(),
            'result': result
        })
        
        self.container.replace_item(task_id, task)
        return task
    
    def complete_task(self, task_id: str, final_result: dict):
        """Mark task as complete"""
        task = self.container.read_item(task_id, partition_key=task_id)
        task['status'] = 'completed'
        task['result'] = final_result
        task['completed_at'] = datetime.now(timezone.utc).isoformat()
        self.container.replace_item(task_id, task)
        return task
    
    def get_task(self, task_id: str):
        """Retrieve task state"""
        return self.container.read_item(task_id, partition_key=task_id)
```

### 4. ਆਰਕੈਸਟ੍ਰੇਟਰ ਸੇਵਾ

**ਫ਼ਾਈਲ: `src/orchestrator/app.py`**

```python
from flask import Flask, request, jsonify
from azure.servicebus import ServiceBusClient, ServiceBusMessage
import json
import uuid
import os
from shared.state_manager import StateManager

app = Flask(__name__)
state_manager = StateManager()

# Service Bus connection
servicebus_connection_str = os.environ['SERVICEBUS_CONNECTION_STRING']
servicebus_client = ServiceBusClient.from_connection_string(servicebus_connection_str)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy', 'service': 'orchestrator'})

@app.route('/create-content', methods=['POST'])
def create_content():
    """
    Sequential workflow: Research → Write → Edit (returns a draft; no publishing)
    """
    data = request.get_json(silent=True) or {}
    topic = data.get('topic')
    
    if not topic:
        return jsonify({'error': 'Topic required'}), 400
    
    # Create task in state store
    task_id = str(uuid.uuid4())
    task = state_manager.create_task(
        task_id=task_id,
        task_type='content_creation',
        input_data={'topic': topic}
    )
    
    # Send message to research agent (first step)
    sender = servicebus_client.get_queue_sender('research-tasks')
    message = ServiceBusMessage(
        body=json.dumps({
            'task_id': task_id,
            'topic': topic,
            'next_queue': 'writer-tasks'  # Where to send results
        }),
        content_type='application/json'
    )
    
    with sender:
        sender.send_messages(message)
    
    return jsonify({
        'task_id': task_id,
        'status': 'started',
        'workflow': 'sequential',
        'steps': ['research', 'write', 'edit'],
        'message': 'Content creation pipeline initiated'
    }), 202

@app.route('/task/<task_id>', methods=['GET'])
def get_task_status(task_id):
    """Check task status"""
    try:
        task = state_manager.get_task(task_id)
        return jsonify(task)
    except Exception as e:
        return jsonify({'error': str(e)}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
```

### 5. ਖੋਜ ਏਜੰਟ

**ਫ਼ਾਈਲ: `src/agents/research/app.py`**

```python
from azure.servicebus import ServiceBusClient, ServiceBusMessage
from openai import AzureOpenAI
import json
import os
import time
from shared.state_manager import StateManager

# Initialize clients
state_manager = StateManager()
servicebus_client = ServiceBusClient.from_connection_string(
    os.environ['SERVICEBUS_CONNECTION_STRING']
)

openai_client = AzureOpenAI(
    api_key=os.environ['AZURE_OPENAI_API_KEY'],
    api_version="2024-10-21",
    azure_endpoint=os.environ['AZURE_OPENAI_ENDPOINT']
)

def process_research_task(message_data):
    """Process research request and pass to writer"""
    task_id = message_data['task_id']
    topic = message_data['topic']
    next_queue = message_data['next_queue']
    
    print(f"🔬 Researching: {topic}")
    
    # Call Microsoft Foundry Models for research
    response = openai_client.chat.completions.create(
        model=os.environ['AZURE_OPENAI_DEPLOYMENT'],
        messages=[
            {"role": "system", "content": "You are a research assistant. Provide comprehensive research on the given topic."},
            {"role": "user", "content": f"Research this topic thoroughly: {topic}"}
        ],
        max_tokens=1500
    )
    
    research_results = response.choices[0].message.content
    
    # Update state
    state_manager.update_task_step(
        task_id=task_id,
        step_name='research',
        result={'research': research_results}
    )
    
    # Send to next agent (writer)
    sender = servicebus_client.get_queue_sender(next_queue)
    message = ServiceBusMessage(
        body=json.dumps({
            'task_id': task_id,
            'topic': topic,
            'research': research_results,
            'next_queue': 'editor-tasks'
        }),
        content_type='application/json'
    )
    
    with sender:
        sender.send_messages(message)
    
    print(f"✅ Research complete for task {task_id}")

def main():
    """Listen to research queue"""
    receiver = servicebus_client.get_queue_receiver('research-tasks')
    
    print("🔬 Research Agent started, listening for tasks...")
    
    with receiver:
        while True:
            messages = receiver.receive_messages(max_wait_time=5)
            for message in messages:
                try:
                    message_data = json.loads(str(message))
                    process_research_task(message_data)
                    receiver.complete_message(message)
                except Exception as e:
                    print(f"❌ Error processing message: {e}")
                    receiver.abandon_message(message)

if __name__ == '__main__':
    main()
```

### 6. ਲੇਖਕ ਏਜੰਟ

**ਫ਼ਾਈਲ: `src/agents/writer/app.py`**

```python
from azure.servicebus import ServiceBusClient, ServiceBusMessage
from openai import AzureOpenAI
import json
import os
from shared.state_manager import StateManager

state_manager = StateManager()
servicebus_client = ServiceBusClient.from_connection_string(
    os.environ['SERVICEBUS_CONNECTION_STRING']
)

openai_client = AzureOpenAI(
    api_key=os.environ['AZURE_OPENAI_API_KEY'],
    api_version="2024-10-21",
    azure_endpoint=os.environ['AZURE_OPENAI_ENDPOINT']
)

def process_writing_task(message_data):
    """Write article based on research"""
    task_id = message_data['task_id']
    topic = message_data['topic']
    research = message_data['research']
    next_queue = message_data['next_queue']
    
    print(f"✍️ Writing article: {topic}")
    
    # Call Microsoft Foundry Models to write article
    response = openai_client.chat.completions.create(
        model=os.environ['AZURE_OPENAI_DEPLOYMENT'],
        messages=[
            {"role": "system", "content": "You are a professional writer. Write engaging, well-structured articles."},
            {"role": "user", "content": f"Based on this research:\n\n{research}\n\nWrite a comprehensive article about: {topic}"}
        ],
        max_tokens=2000
    )
    
    article_draft = response.choices[0].message.content
    
    # Update state
    state_manager.update_task_step(
        task_id=task_id,
        step_name='writing',
        result={'draft': article_draft}
    )
    
    # Send to editor
    sender = servicebus_client.get_queue_sender(next_queue)
    message = ServiceBusMessage(
        body=json.dumps({
            'task_id': task_id,
            'topic': topic,
            'draft': article_draft
        }),
        content_type='application/json'
    )
    
    with sender:
        sender.send_messages(message)
    
    print(f"✅ Article draft complete for task {task_id}")

def main():
    """Listen to writer queue"""
    receiver = servicebus_client.get_queue_receiver('writer-tasks')
    
    print("✍️ Writer Agent started, listening for tasks...")
    
    with receiver:
        while True:
            messages = receiver.receive_messages(max_wait_time=5)
            for message in messages:
                try:
                    message_data = json.loads(str(message))
                    process_writing_task(message_data)
                    receiver.complete_message(message)
                except Exception as e:
                    print(f"❌ Error: {e}")
                    receiver.abandon_message(message)

if __name__ == '__main__':
    main()
```

### 7. ਸੰਪਾਦਕ ਏਜੰਟ

**ਫ਼ਾਈਲ: `src/agents/editor/app.py`**

```python
from azure.servicebus import ServiceBusClient
from openai import AzureOpenAI
import json
import os
from shared.state_manager import StateManager

state_manager = StateManager()
servicebus_client = ServiceBusClient.from_connection_string(
    os.environ['SERVICEBUS_CONNECTION_STRING']
)

openai_client = AzureOpenAI(
    api_key=os.environ['AZURE_OPENAI_API_KEY'],
    api_version="2024-10-21",
    azure_endpoint=os.environ['AZURE_OPENAI_ENDPOINT']
)

def process_editing_task(message_data):
    """Edit and finalize article"""
    task_id = message_data['task_id']
    topic = message_data['topic']
    draft = message_data['draft']
    
    print(f"📝 Editing article: {topic}")
    
    # Call Microsoft Foundry Models to edit
    response = openai_client.chat.completions.create(
        model=os.environ['AZURE_OPENAI_DEPLOYMENT'],
        messages=[
            {"role": "system", "content": "You are an expert editor. Improve grammar, clarity, and structure."},
            {"role": "user", "content": f"Edit and improve this article:\n\n{draft}"}
        ],
        max_tokens=2000
    )
    
    final_article = response.choices[0].message.content
    
    # Mark task as complete
    state_manager.complete_task(
        task_id=task_id,
        final_result={
            'topic': topic,
            'final_article': final_article,
            'word_count': len(final_article.split())
        }
    )
    
    print(f"✅ Article finalized for task {task_id}")

def main():
    """Listen to editor queue"""
    receiver = servicebus_client.get_queue_receiver('editor-tasks')
    
    print("📝 Editor Agent started, listening for tasks...")
    
    with receiver:
        while True:
            messages = receiver.receive_messages(max_wait_time=5)
            for message in messages:
                try:
                    message_data = json.loads(str(message))
                    process_editing_task(message_data)
                    receiver.complete_message(message)
                except Exception as e:
                    print(f"❌ Error: {e}")
                    receiver.abandon_message(message)

if __name__ == '__main__':
    main()
```

### 8. ਤੈਨਾਤ ਅਤੇ ਜਾਂਚ

ਇਹ ਕਮਾਂਡਾਂ ਲਾਗੂ ਹੁੰਦੀਆਂ ਹਨ **ਸਿਰਫ਼ ਤੁਹਾਡੇ ਵੱਲੋਂ ਗੁੰਮ ਪ੍ਰੋਜੈਕਟ ਫ਼ਾਈਲਾਂ ਲਾਗੂ ਕਰਨ ਤੋਂ ਬਾਅਦ**. Interactive Foundry ਏਜੰਟ ਸ਼ੁਰੂਆਤੀਕਰਨ ਇੱਕ ਵੱਖਰਾ ਵਰਕਫ਼ਲੋ ਹੈ; ਇਹ Service Bus ਡਿਜ਼ਾਈਨ ਨਹੀਂ ਬਣਾਉਂਦਾ।

```bash
# In your completed custom project
azd up

# Alternative in a SEPARATE empty folder (GA bundle workflow requires azd >= 1.37.0)
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> ਵੇਖੋ [AZD AI CLI ਕਮਾਂਡਾਂ](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) ਸਾਰੇ `azd ai` ਫ਼ਲੈਗ ਅਤੇ ਵਿਕਲਪਾਂ ਲਈ।

```bash
# Get orchestrator URL
ORCHESTRATOR_URL=$(azd env get-values | grep ORCHESTRATOR_URL | cut -d '=' -f2 | tr -d '"')

# Create content
curl -X POST $ORCHESTRATOR_URL/create-content \
  -H "Content-Type: application/json" \
  -d '{"topic": "The Future of AI in Healthcare"}'
```

**✅ ਉਮੀਦਿਤ ਆਉਟਪੁੱਟ:**
```json
{
  "task_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "status": "started",
  "workflow": "sequential",
  "steps": ["research", "write", "edit"],
  "message": "Content creation pipeline initiated"
}
```

**ਕਾਰਜ ਦੀ ਪ੍ਰਗਤੀ ਜਾਂਚੋ:**
```bash
TASK_ID="a1b2c3d4-e5f6-7890-abcd-ef1234567890"
curl $ORCHESTRATOR_URL/task/$TASK_ID
```

**✅ ਉਮੀਦਿਤ ਆਉਟਪੁੱਟ (ਪੂਰਾ ਹੋਇਆ):**
```json
{
  "id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "type": "content_creation",
  "status": "completed",
  "steps": [
    {
      "name": "research",
      "completed_at": "2025-11-19T10:30:00Z",
      "result": {"research": "..."}
    },
    {
      "name": "writing",
      "completed_at": "2025-11-19T10:32:00Z",
      "result": {"draft": "..."}
    }
  ],
  "result": {
    "topic": "The Future of AI in Healthcare",
    "final_article": "...",
    "word_count": 1500
  }
}
```

---

## ਪਾਠ 2: ਸਮਾਂਤਰ ਤਾਲਮੇਲ ਪੈਟਰਨ

### ਲਾਗੂਕਰਨ: ਬਹੁ-ਸਰੋਤ ਖੋਜ ਇਕੱਠਾਕਾਰ

ਆਓ ਇੱਕ ਸਮਾਂਤਰ ਸਿਸਟਮ ਬਣਾਈਏ ਜੋ ਇੱਕੋ ਸਮੇਂ ਕਈ ਸਰੋਤਾਂ ਤੋਂ ਜਾਣਕਾਰੀ ਇਕੱਠੀ ਕਰੇ।

### ਸਮਾਂਤਰ ਆਰਕੈਸਟ੍ਰੇਟਰ

**ਫ਼ਾਈਲ: `src/orchestrator/parallel_workflow.py`**

```python
from flask import Flask, request, jsonify
from azure.servicebus import ServiceBusClient, ServiceBusMessage
import json
import uuid
import os
from shared.state_manager import StateManager

app = Flask(__name__)
state_manager = StateManager()

servicebus_client = ServiceBusClient.from_connection_string(
    os.environ['SERVICEBUS_CONNECTION_STRING']
)

@app.route('/research-parallel', methods=['POST'])
def research_parallel():
    """
    Parallel workflow: Multiple agents work simultaneously
    """
    data = request.json
    query = data.get('query')
    
    task_id = str(uuid.uuid4())
    task = state_manager.create_task(
        task_id=task_id,
        task_type='parallel_research',
        input_data={
            'query': query,
            'agents': ['web', 'academic', 'news', 'social']
        }
    )
    
    # Fan-out: publish sequentially; workers may process concurrently.
    agents = [
        ('web-research-queue', 'web'),
        ('academic-research-queue', 'academic'),
        ('news-research-queue', 'news'),
        ('social-research-queue', 'social')
    ]
    
    for queue_name, agent_type in agents:
        sender = servicebus_client.get_queue_sender(queue_name)
        message = ServiceBusMessage(
            body=json.dumps({
                'task_id': task_id,
                'query': query,
                'agent_type': agent_type,
                'result_queue': 'aggregation-queue'
            }),
            content_type='application/json'
        )
        
        with sender:
            sender.send_messages(message)
    
    return jsonify({
        'task_id': task_id,
        'status': 'started',
        'workflow': 'parallel',
        'agents_dispatched': 4,
        'message': 'Parallel research initiated'
    }), 202

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
```

### ਇਕੱਠਾ ਕਰਨ ਦਾ ਤਰਕ

**ਫ਼ਾਈਲ: `src/agents/aggregator/app.py`**

```python
from azure.servicebus import ServiceBusClient
import json
import os
from collections import defaultdict
from shared.state_manager import StateManager

state_manager = StateManager()
servicebus_client = ServiceBusClient.from_connection_string(
    os.environ['SERVICEBUS_CONNECTION_STRING']
)

# Single-process demo only: not durable or shared across replicas.
# Production: use durable unique (task_id, agent_type) result records.
task_results = defaultdict(dict)
expected_agents = 4  # web, academic, news, social

def process_result(message_data):
    """Aggregate results from parallel agents"""
    task_id = message_data['task_id']
    agent_type = message_data['agent_type']
    result = message_data['result']
    
    # Store result
    task_results[task_id][agent_type] = {
        'agent': agent_type,
        'data': result
    }
    
    print(f"📊 Received result from {agent_type} agent ({len(task_results[task_id])}/{expected_agents})")
    
    # Check if all agents completed (fan-in)
    if len(task_results[task_id]) == expected_agents:
        print(f"✅ All agents completed for task {task_id}. Aggregating...")
        
        # Combine results
        aggregated = {
            'query': message_data['query'],
            'sources': list(task_results[task_id].values()),
            'summary': generate_summary(list(task_results[task_id].values()))
        }
        
        # Mark complete
        state_manager.complete_task(task_id, aggregated)
        
        # Clean up
        del task_results[task_id]
        
        print(f"✅ Aggregation complete for task {task_id}")

def generate_summary(results):
    """Generate summary from all sources"""
    summaries = [r['data'].get('summary', '') for r in results]
    return '\n\n'.join(summaries)

def main():
    """Listen to aggregation queue"""
    receiver = servicebus_client.get_queue_receiver('aggregation-queue')
    
    print("📊 Aggregator started, listening for results...")
    
    with receiver:
        while True:
            messages = receiver.receive_messages(max_wait_time=5)
            for message in messages:
                try:
                    message_data = json.loads(str(message))
                    process_result(message_data)
                    receiver.complete_message(message)
                except Exception as e:
                    print(f"❌ Error: {e}")
                    receiver.abandon_message(message)

if __name__ == '__main__':
    main()
```

**ਸਮਾਂਤਰ ਪੈਟਰਨ ਦੇ ਫ਼ਾਇਦੇ:**
- ⚡ **ਸੰਭਾਵੀ ਤੌਰ 'ਤੇ ਘੱਟ ਲੈਟੈਂਸੀ** (ਜੋ ਤਾਲਮੇਲ ਓਵਰਹੈੱਡ ਸਮੇਤ ਸਭ ਤੋਂ ਹੌਲੇ ਵਰਕਰ 'ਤੇ ਨਿਰਭਰ ਹੁੰਦੀ ਹੈ)
- 🔄 **ਅਧੂਰੇ ਨਤੀਜਿਆਂ ਦਾ ਸਮਰਥਨ ਕਰ ਸਕਦਾ ਹੈ** ਸਪਸ਼ਟ ਸਮਾਂ-ਸੀਮਾਵਾਂ ਅਤੇ ਅਸਫਲਤਾ ਨੀਤੀ ਨਾਲ (ਜੋ ਮੁੱਢਲੇ ਇਕੱਠਾਕਾਰ ਵਿੱਚ ਲਾਗੂ ਨਹੀਂ ਹੈ)
- 📈 **ਸਕੇਲਯੋਗ** (ਹੋਰ ਏਜੰਟ ਆਸਾਨੀ ਨਾਲ ਜੋੜੋ)

---

## ਅਮਲੀ ਅਭਿਆਸ

### ਅਭਿਆਸ 1: ਸਮਾਂ-ਮਿਆਦ ਹੈਂਡਲਿੰਗ ਜੋੜੋ ⭐⭐ (ਦਰਮਿਆਨਾ)

**ਟੀਚਾ**: ਸਮਾਂ-ਮਿਆਦ ਦਾ ਤਰਕ ਲਾਗੂ ਕਰੋ ਤਾਂ ਜੋ ਇਕੱਠਾਕਾਰ ਹੌਲੇ ਏਜੰਟਾਂ ਲਈ ਅਣਮਿੱਥੇ ਸਮੇਂ ਤੱਕ ਉਡੀਕ ਨਾ ਕਰੇ।

**ਸ਼ੁਰੂਆਤੀ ਬਿੰਦੂ:** ਕਤਾਰ ਵਰਕਰ ਨਾਲ ਜੋੜਨ ਤੋਂ ਪਹਿਲਾਂ ਇਹ ਸਥਾਨਕ ਡੈੱਡਲਾਈਨ ਸਿਮੂਲੇਸ਼ਨ ਚਲਾਓ। ਜੇ ਸਮਾਂ-ਮਿਆਦ ਦੀ ਜਾਂਚ ਸਿਰਫ਼ ਹੋਰ ਸੁਨੇਹਾ ਆਉਣ 'ਤੇ ਹੁੰਦੀ ਹੈ, ਤਾਂ ਗੁੰਮ ਵਰਕਰ ਵੱਲੋਂ ਕੁਝ ਨਾ ਭੇਜਣ ਦੀ ਸਥਿਤੀ ਵਿੱਚ ਇਹ ਕਦੇ ਨਹੀਂ ਚੱਲੇਗੀ।

**ਕਦਮ**:

1. **ਇਕੱਠਾਕਾਰ ਵਿੱਚ ਸਮਾਂ-ਮਿਆਦ ਟਰੈਕਿੰਗ ਜੋੜੋ:**

```python
import asyncio

async def simulated_agent(name, delay):
    await asyncio.sleep(delay)
    return {'agent': name, 'result': 'done'}

async def main():
    tasks = [asyncio.create_task(simulated_agent(name, delay))
             for name, delay in [('web', 0.1), ('academic', 0.2),
                                 ('news', 0.3), ('social', 3)]]
    done, pending = await asyncio.wait(tasks, timeout=1)
    results = [task.result() for task in done]
    for task in pending:
        task.cancel()
    await asyncio.gather(*pending, return_exceptions=True)
    print({'completed_agents': len(results), 'timed_out': bool(pending)})
    assert len(results) == 3 and pending

asyncio.run(main())
```

2. **ਉਮੀਦਿਤ ਆਉਟਪੁੱਟ:**

```text
{'completed_agents': 3, 'timed_out': True}
```

3. **ਕਤਾਰ ਸਿਸਟਮ ਨਾਲ ਏਕੀਕਰਨ (ਡਿਜ਼ਾਈਨ ਕਾਰਜ):** ਕਾਰਜ ਬਣਾਉਂਦੇ ਸਮੇਂ ਡਿਸਪੈਚ ਦੀ ਡੈੱਡਲਾਈਨ ਅਤੇ ਉਮੀਦਿਤ ਏਜੰਟਾਂ ਨੂੰ ਸਥਾਈ ਤੌਰ 'ਤੇ ਸੰਭਾਲੋ, ਆਉਣ ਵਾਲੇ ਨਤੀਜਿਆਂ ਤੋਂ ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਨਿਯਮਤ ਡੈੱਡਲਾਈਨ ਜਾਂਚ ਚਲਾਓ, ਅਧੂਰੇ ਨਤੀਜਿਆਂ ਨੂੰ ਐਟਾਮਿਕ ਤੌਰ 'ਤੇ ਅੰਤਿਮ ਰੂਪ ਦਿਓ, ਅਤੇ ਅੰਤਿਮ ਕੀਤੇ ਕਾਰਜਾਂ ਲਈ ਦੇਰ ਨਾਲ ਆਉਣ ਵਾਲੇ/ਦੁਹਰਾਏ ਸੁਨੇਹਿਆਂ ਨੂੰ ਅਣਡਿੱਠਾ ਕਰੋ। ਸਥਾਨਕ ਸਮਾਂ-ਮਿਆਦ ਦੂਰਲੇ ਵਰਕਰਾਂ ਨੂੰ ਰੱਦ ਨਹੀਂ ਕਰਦੀ।

ਸਿਰਫ਼ ਤੁਹਾਡੇ ਲਾਗੂ ਕੀਤੇ ਪ੍ਰੋਜੈਕਟ ਲਈ:

```bash
azd deploy aggregator

# Submit task
curl -X POST $ORCHESTRATOR_URL/research-parallel \
  -H "Content-Type: application/json" \
  -d '{"query": "AI safety research"}'

# Check results after 30 seconds
curl $ORCHESTRATOR_URL/task/$TASK_ID
```

**✅ ਸਫਲਤਾ ਦੇ ਮਾਪਦੰਡ:**
- ✅ ਸਥਾਨਕ ਜਾਂਚ ਇੱਕ-ਸਕਿੰਟ ਦੀ ਡੈੱਡਲਾਈਨ ਤੋਂ ਬਾਅਦ ਵਾਪਸ ਆਉਂਦੀ ਹੈ, ਭਾਵੇਂ ਇੱਕ ਏਜੰਟ ਅਧੂਰਾ ਹੋਵੇ
- ✅ ਜਵਾਬ ਅਧੂਰੇ ਨਤੀਜੇ ਦਰਸਾਉਂਦਾ ਹੈ (`"timed_out": true`)
- ✅ ਉਪਲਬਧ ਨਤੀਜੇ ਵਾਪਸ ਕੀਤੇ ਜਾਂਦੇ ਹਨ (4 ਵਿੱਚੋਂ 3 ਏਜੰਟ)

**ਸਮਾਂ**: 20-25 ਮਿੰਟ

---

### ਅਭਿਆਸ 2: ਮੁੜ-ਕੋਸ਼ਿਸ਼ ਤਰਕ ਲਾਗੂ ਕਰੋ ⭐⭐⭐ (ਉੱਨਤ)

**ਟੀਚਾ**: ਹਾਰ ਮੰਨਣ ਤੋਂ ਪਹਿਲਾਂ ਅਸਫਲ ਏਜੰਟ ਕਾਰਜਾਂ ਦੀ ਆਪਣੇ-ਆਪ ਮੁੜ-ਕੋਸ਼ਿਸ਼ ਕਰੋ।

**ਕਦਮ**:

1. **ਕਸਟਮ ਮੁੜ-ਕੋਸ਼ਿਸ਼ ਕਾਊਂਟਰਾਂ ਨੂੰ ਮੁੜ ਕਤਾਰਬੱਧ ਕਰਨ ਦੀ ਬਜਾਏ Service Bus ਡਿਲਿਵਰੀ ਗਿਣਤੀਆਂ ਵਰਤੋ:**

```python
import json
import time
# Integration fragment: use a live peek-lock ServiceBusReceiver.
# Set queue maxDeliveryCount to 4 for one attempt + up to three retries.
```

2. **ਏਜੰਟਾਂ ਵਿੱਚ ਮੁੜ-ਕੋਸ਼ਿਸ਼ ਹੈਂਡਲਰ ਜੋੜੋ:**

```python
def process_with_retry(message, receiver, process_func):
    """Process message with automatic retry on failure"""
    try:
        message_data = json.loads(str(message))
        
        # Process the message
        process_func(message_data)
        
        # Success - complete
        receiver.complete_message(message)
        
    except Exception as e:
        if message.delivery_count < 4:
            # Bounded exponential delay: 5s, 10s, 20s.
            # Renew the lock if processing + waiting can exceed its duration.
            time.sleep(5 * 2 ** (message.delivery_count - 1))
            receiver.abandon_message(message)
        else:
            # Max retries exceeded - move to dead letter queue
            print(f"❌ Max attempts exceeded for message {message.message_id}")
            receiver.dead_letter_message(
                message,
                reason="MaxRetriesExceeded",
                error_description=str(e)
            )
```

3. **ਡੈੱਡ-ਲੈਟਰ ਕਤਾਰ ਦੀ ਨਿਗਰਾਨੀ ਕਰੋ:**

```python
def monitor_dead_letters():
    """Check dead letter queue for failed messages"""
    receiver = servicebus_client.get_queue_receiver(
        'research-tasks',
        sub_queue='deadletter'
    )
    
    with receiver:
        messages = receiver.receive_messages(max_wait_time=5)
        for message in messages:
            print(f"☠️ Dead letter: {message.message_id}")
            print(f"Reason: {message.dead_letter_reason}")
            print(f"Description: {message.dead_letter_error_description}")
```

**✅ ਸਫਲਤਾ ਦੇ ਮਾਪਦੰਡ:**
- ✅ ਅਸਫਲ ਕਾਰਜਾਂ ਦੀ ਆਪਣੇ-ਆਪ ਮੁੜ-ਕੋਸ਼ਿਸ਼ ਹੁੰਦੀ ਹੈ (3 ਵਾਰ ਤੱਕ)
- ✅ ਮੁੜ-ਕੋਸ਼ਿਸ਼ਾਂ ਵਿਚਕਾਰ ਐਕਸਪੋਨੈਂਸ਼ਲ ਬੈਕਆਫ਼ (5s, 10s, 20s), ਲੋੜ ਪੈਣ 'ਤੇ ਸੁਨੇਹਾ ਲੌਕ ਨਵੀਨੀਕਰਣ ਸਮੇਤ
- ✅ ਵੱਧ ਤੋਂ ਵੱਧ ਮੁੜ-ਕੋਸ਼ਿਸ਼ਾਂ ਤੋਂ ਬਾਅਦ, ਸੁਨੇਹੇ ਡੈੱਡ-ਲੈਟਰ ਕਤਾਰ ਵਿੱਚ ਜਾਂਦੇ ਹਨ
- ✅ ਡੈੱਡ-ਲੈਟਰ ਸੁਨੇਹਿਆਂ ਦੀ ਜਾਂਚ ਕੀਤੀ ਜਾ ਸਕਦੀ ਹੈ; ਮੁੜ ਚਲਾਉਣ ਲਈ ਵੱਖਰਾ ਇਡੈਂਪੋਟੈਂਟ ਰਿਕਵਰੀ ਵਰਕਫ਼ਲੋ ਲੋੜੀਂਦਾ ਹੈ

**ਸਮਾਂ**: 30-40 ਮਿੰਟ

---

### ਅਭਿਆਸ 3: ਸਰਕਟ ਬ੍ਰੇਕਰ ਲਾਗੂ ਕਰੋ ⭐⭐⭐ (ਉੱਨਤ)

**ਟੀਚਾ**: ਅਸਫਲ ਹੋ ਰਹੇ ਏਜੰਟਾਂ ਨੂੰ ਬੇਨਤੀਆਂ ਰੋਕ ਕੇ ਲੜੀਵਾਰ ਅਸਫਲਤਾਵਾਂ ਤੋਂ ਬਚਾਓ।

**ਕਦਮ**:

1. **ਸਰਕਟ ਬ੍ਰੇਕਰ ਕਲਾਸ ਬਣਾਓ:**

```python
from enum import Enum
from datetime import datetime, timedelta, timezone

class CircuitState(Enum):
    CLOSED = "closed"      # Normal operation
    OPEN = "open"          # Failing, reject requests
    HALF_OPEN = "half_open"  # Testing if recovered

class CircuitBreaker:
    def __init__(self, failure_threshold=5, timeout_seconds=60):
        self.failure_threshold = failure_threshold
        self.timeout_seconds = timeout_seconds
        self.failure_count = 0
        self.last_failure_time = None
        self.state = CircuitState.CLOSED
    
    def call(self, func):
        """Execute function with circuit breaker protection"""
        if self.state == CircuitState.OPEN:
            # Check if timeout expired
            if datetime.now(timezone.utc) - self.last_failure_time > timedelta(seconds=self.timeout_seconds):
                self.state = CircuitState.HALF_OPEN
                print("🔄 Circuit breaker: HALF_OPEN (testing)")
            else:
                raise Exception(f"Circuit breaker OPEN for agent. Try again in {self.timeout_seconds}s")
        
        try:
            result = func()
            
            # Success
            self.failure_count = 0 # Count consecutive failures only
            if self.state == CircuitState.HALF_OPEN:
                self.state = CircuitState.CLOSED
                self.failure_count = 0
                print("✅ Circuit breaker: CLOSED (recovered)")
            
            return result
            
        except Exception as e:
            self.failure_count += 1
            self.last_failure_time = datetime.now(timezone.utc)
            
            if self.failure_count >= self.failure_threshold:
                self.state = CircuitState.OPEN
                print(f"🔴 Circuit breaker: OPEN (too many failures)")
            
            raise
```

2. **ਏਜੰਟ ਕਾਲਾਂ 'ਤੇ ਲਾਗੂ ਕਰੋ:**

```python
# In orchestrator
agent_circuits = {
    'web': CircuitBreaker(failure_threshold=5, timeout_seconds=60),
    'academic': CircuitBreaker(failure_threshold=5, timeout_seconds=60),
    'news': CircuitBreaker(failure_threshold=5, timeout_seconds=60),
    'social': CircuitBreaker(failure_threshold=5, timeout_seconds=60)
}

def send_to_agent(agent_type, message_data):
    """Send with circuit breaker protection"""
    circuit = agent_circuits[agent_type]
    
    try:
        circuit.call(lambda: send_message(agent_type, message_data))
    except Exception as e:
        print(f"⚠️ Skipping {agent_type} agent: {e}")
        # Continue with other agents
```

ਇਹ ਸਰਕਿਟ **ਭੇਜਣ ਦੀ ਕਾਰਵਾਈ**, ਦੀ ਰੱਖਿਆ ਕਰਦਾ ਹੈ, ਨਾ ਕਿ ਰਿਮੋਟ ਵਰਕਰ ਵੱਲੋਂ ਕੰਮ ਪੂਰਾ ਕੀਤੇ ਜਾਣ ਦੀ: ਸੁਨੇਹਾ ਸਫਲਤਾਪੂਰਵਕ ਕਤਾਰ ਵਿੱਚ ਪਾ ਦੇਣਾ ਇਹ ਨਹੀਂ ਦੱਸਦਾ ਕਿ ਕੋਈ ਏਜੰਟ ਚੱਲ ਰਿਹਾ ਹੈ ਜਾਂ ਨਹੀਂ। `send_message` ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਦਾ ਭੇਜਣ ਵਾਲਾ ਫੰਕਸ਼ਨ ਹੈ। ਐਗਜ਼ੀਕਿਊਸ਼ਨ ਸਰਕਿਟਾਂ ਲਈ, ਦੇਖੀਆਂ ਗਈਆਂ ਟਾਸਕ ਅਸਫਲਤਾਵਾਂ/ਅਤੇ ਟਾਈਮਆਉਟ ਨੂੰ ਇੱਕ ਟਿਕਾਊ ਕੋਆਰਡੀਨੇਟਰ ਤੱਕ ਪਹੁੰਚਾਓ। ਇਹ ਇਨ-ਮੈਮੋਰੀ ਕਲਾਸ ਇੱਕੋ ਥ੍ਰੈੱਡ ਵਾਲਾ ਪ੍ਰਦਰਸ਼ਨ ਹੈ, ਵੰਡਿਆ ਹੋਇਆ ਸਰਕਿਟ ਬ੍ਰੇਕਰ ਨਹੀਂ।

3. **ਸਰਕਿਟ ਬ੍ਰੇਕਰ ਨੂੰ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਟੈਸਟ ਕਰੋ:**

```python
# Run after the class definition; no Azure changes required.
circuit = CircuitBreaker(failure_threshold=5, timeout_seconds=0)
def fail():
    raise RuntimeError("simulated failure")
for _ in range(5):
    try:
        circuit.call(fail)
    except RuntimeError:
        pass
assert circuit.state == CircuitState.OPEN
assert circuit.call(lambda: "recovered") == "recovered"
assert circuit.state == CircuitState.CLOSED
print("Circuit breaker recovery verified")
```

**✅ ਸਫਲਤਾ ਦੇ ਮਾਪਦੰਡ:**
- ✅ 5 ਅਸਫਲਤਾਵਾਂ ਤੋਂ ਬਾਅਦ, ਸਰਕਿਟ ਖੁੱਲ੍ਹ ਜਾਂਦਾ ਹੈ (ਬੇਨਤੀਆਂ ਰੱਦ ਕਰਦਾ ਹੈ)
- ✅ 60 ਸਕਿੰਟਾਂ ਬਾਅਦ, ਸਰਕਿਟ ਅੱਧ-ਖੁੱਲ੍ਹੀ ਸਥਿਤੀ ਵਿੱਚ ਆ ਜਾਂਦਾ ਹੈ (ਰਿਕਵਰੀ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ)
- ✅ ਹੋਰ ਏਜੰਟ ਆਮ ਤਰ੍ਹਾਂ ਕੰਮ ਕਰਦੇ ਰਹਿੰਦੇ ਹਨ
- ✅ ਏਜੰਟ ਦੇ ਮੁੜ ਠੀਕ ਹੋਣ 'ਤੇ ਸਰਕਿਟ ਆਪਣੇ ਆਪ ਬੰਦ ਹੋ ਜਾਂਦਾ ਹੈ

**ਸਮਾਂ**: 40-50 ਮਿੰਟ

---

## ਨਿਗਰਾਨੀ ਅਤੇ ਡੀਬੱਗਿੰਗ

### Application Insights ਨਾਲ ਵੰਡਿਆ ਹੋਇਆ ਟ੍ਰੇਸਿੰਗ

**ਫ਼ਾਈਲ: `src/shared/tracing.py`**

```python
from azure.monitor.opentelemetry import configure_azure_monitor
from opentelemetry import trace
from opentelemetry.trace import SpanKind
import logging
import os

connection_string = os.environ.get('APPLICATIONINSIGHTS_CONNECTION_STRING')

# Configure once per process. Message send/receive trace-context propagation
# and agent attributes on exceptions need explicit instrumentation.
if connection_string:
    configure_azure_monitor(connection_string=connection_string, logger_name=__name__)
tracer = trace.get_tracer(__name__)

# Configure logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

def trace_agent_call(agent_name, task_id, operation_name, operation):
    """Trace agent operations"""
    with tracer.start_as_current_span(f'agent.{agent_name}.{operation_name}', kind=SpanKind.CLIENT) as span:
        span.set_attribute('agent', agent_name)
        span.set_attribute('task_id', task_id)
        span.set_attribute('operation', operation_name)
        
        try:
            result = operation()
            span.set_attribute('status', 'success')
            logger.info('Agent operation completed', extra={
                'agent': agent_name, 'task_id': task_id, 'operation': operation_name
            })
            return result
        except Exception as e:
            span.set_attribute('status', 'error')
            logger.exception('Agent operation failed', extra={
                'agent': agent_name, 'task_id': task_id, 'operation': operation_name
            })
            raise
```

### Application Insights ਕਵੇਰੀਆਂ

**ਬਹੁ-ਏਜੰਟ ਵਰਕਫ਼ਲੋਆਂ ਦੀ ਨਿਗਰਾਨੀ ਕਰੋ:**

```kusto
// Trace complete workflow for a task
traces
| where customDimensions.task_id == "a1b2c3d4-..."
| project timestamp, message, customDimensions.agent, customDimensions.operation
| order by timestamp asc
```

**ਏਜੰਟਾਂ ਦੀ ਕਾਰਗੁਜ਼ਾਰੀ ਦੀ ਤੁਲਨਾ:**

```kusto
// Compare agent execution times
dependencies
| where name contains "agent"
| summarize 
    avg_duration = avg(duration),
    p95_duration = percentile(duration, 95),
    count = count()
  by agent = tostring(customDimensions.agent)
| order by avg_duration desc
```

**ਅਸਫਲਤਾ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ:**

```kusto
// Find which agents fail most
exceptions
| where customDimensions.agent != ""
| summarize 
    failure_count = count(),
    unique_errors = dcount(outerMessage)
  by agent = tostring(customDimensions.agent)
| order by failure_count desc
```

---

## ਲਾਗਤ ਵਿਸ਼ਲੇਸ਼ਣ

### ਬਹੁ-ਏਜੰਟ ਸਿਸਟਮਾਂ ਦੀਆਂ ਲਾਗਤਾਂ (ਮਹੀਨਾਵਾਰ ਅੰਦਾਜ਼ੇ)

ਇਹ ਸਿਰਫ਼ ਯੋਜਨਾ ਬਣਾਉਣ ਲਈ ਮਿਸਾਲੀ ਅੰਕੜੇ ਹਨ, ਹਵਾਲੇ ਨਹੀਂ: ਹੇਠਾਂ ਦਿੱਤੀ ਕੁੱਲ ਲਾਗਤ **$240-565/ਮਹੀਨਾ**. ਮੌਜੂਦਾ ਖੇਤਰੀ ਦਰਾਂ, ਸਰਗਰਮ/ਨਿਸ਼ਕਿਰਿਆ ਰੈਪਲਿਕਾ ਘੰਟਿਆਂ, ਇਨਪੁੱਟ/ਆਉਟਪੁੱਟ ਟੋਕਨਾਂ ਦੇ ਮਿਸ਼ਰਣ, ਸਟੋਰੇਜ ਅਤੇ ਟੈਲੀਮੈਟਰੀ ਦੀ ਜਾਂਚ ਕਰੋ। ਸਰਵਰਲੈੱਸ ਵਿੱਚ ਪ੍ਰੋਵੀਜ਼ਨ ਕੀਤੇ ਥਰੂਪੁੱਟ ਦੀ ਕੋਈ ਘੱਟੋ-ਘੱਟ ਲੋੜ ਨਹੀਂ, ਪਰ ਬੇਨਤੀਆਂ ਅਤੇ ਸਟੋਰੇਜ ਲਈ ਫਿਰ ਵੀ ਬਿਲ ਲੱਗਦਾ ਹੈ।

| ਘਟਕ | ਸੰਰਚਨਾ | ਲਾਗਤ |
|-----------|--------------|------|
| **ਆਰਕੇਸਟ੍ਰੇਟਰ** | 1 Container App (1 vCPU, 2GB) | $30-50 |
| **4 ਏਜੰਟ** | 4 Container Apps (ਹਰੇਕ ਲਈ 0.5 vCPU, 1GB) | $60-120 |
| **Service Bus** | Standard ਟੀਅਰ, 10M ਸੁਨੇਹੇ | $10-20 |
| **Cosmos DB** | ਸਰਵਰਲੈੱਸ, 5GB ਸਟੋਰੇਜ, 1M RUs | $25-50 |
| **Blob Storage** | 10GB ਸਟੋਰੇਜ, 100K ਓਪਰੇਸ਼ਨ | $5-10 |
| **Application Insights** | 5GB ਡਾਟਾ ਇੰਜੈਸ਼ਨ | $10-15 |
| **Microsoft Foundry Models** | gpt-4.1, 10M ਟੋਕਨ | $100-300 |
| **ਕੁੱਲ** | | **$240-565/ਮਹੀਨਾ** |

### ਲਾਗਤ ਘਟਾਉਣ ਦੀਆਂ ਰਣਨੀਤੀਆਂ

1. **ਜਿੱਥੇ ਸੰਭਵ ਹੋਵੇ, ਸਰਵਰਲੈੱਸ ਵਰਤੋ:**
   ```bicep
   // Cosmos DB serverless (no minimum cost)
   properties: {
     databaseAccountOfferType: 'Standard'
     capabilities: [{ name: 'EnableServerless' }]
   }
   ```

2. **ਨਿਸ਼ਕਿਰਿਆ ਹੋਣ 'ਤੇ ਏਜੰਟਾਂ ਨੂੰ ਜ਼ੀਰੋ ਤੱਕ ਸਕੇਲ ਕਰੋ:**
   ```bicep
   scale: {
     minReplicas: 0  // Requires a Service Bus/KEDA scale rule to wake workers
     maxReplicas: 10
   }
   ```

3. **Service Bus ਲਈ ਬੈਚਿੰਗ ਵਰਤੋ:**
   ```python
   # Send messages in batches (cheaper)
   sender.send_messages([message1, message2, message3])
   ```

4. **ਅਕਸਰ ਵਰਤੇ ਜਾਂਦੇ ਨਤੀਜਿਆਂ ਨੂੰ ਕੈਸ਼ ਕਰੋ:**
   ```python
   # Use Azure Cache for Redis
   if cache.exists(query_hash):
       return cache.get(query_hash)
   ```

---

## ਸਰਵੋਤਮ ਅਭਿਆਸ

### ✅ ਕਰੋ:

1. **ਆਈਡੈਂਪੋਟੈਂਟ ਓਪਰੇਸ਼ਨ ਵਰਤੋ**
   ```python
   # Pseudocode: implement a durable, atomic per-step deduplication claim.
   def process_task(task_id):
       raise NotImplementedError("Claim (task_id, step) atomically, execute, persist outcome")
   ```

2. **ਵਿਆਪਕ ਲੌਗਿੰਗ ਲਾਗੂ ਕਰੋ**
   ```python
   logger.info(f"Agent: {agent_name}, Task: {task_id}, Action: {action}")
   ```

3. **ਕੋਰੀਲੇਸ਼ਨ ID ਵਰਤੋ**
   ```python
   # Pass task_id through entire workflow
   message_data = {
       'task_id': task_id,  # Correlation ID
       'timestamp': datetime.utcnow().isoformat()
   }
   ```

4. **ਸੁਨੇਹੇ ਦਾ TTL ਸੈੱਟ ਕਰੋ (ਜੀਵਨ-ਕਾਲ)**
   ```bicep
   properties: {
     defaultMessageTimeToLive: 'PT1H'  // 1 hour max
   }
   ```

5. **ਡੈੱਡ-ਲੈਟਰ ਕਤਾਰਾਂ ਦੀ ਨਿਗਰਾਨੀ ਕਰੋ**
   ```python
   # Regular monitoring of failed messages
   monitor_dead_letters()
   ```

### ❌ ਨਾ ਕਰੋ:

1. **ਚੱਕਰੀ ਨਿਰਭਰਤਾਵਾਂ ਨਾ ਬਣਾਓ**
   ```python
   # ❌ BAD: Agent A → Agent B → Agent A (infinite loop)
   # ✅ GOOD: Define clear directed acyclic graph (DAG)
   ```

2. **ਏਜੰਟ ਥ੍ਰੈੱਡਾਂ ਨੂੰ ਬਲੌਕ ਨਾ ਕਰੋ**
   ```python
   # ❌ BAD: Synchronous wait
   while not task_complete:
       time.sleep(1)
   
   # ✅ GOOD: Use message queue callbacks
   ```

3. **ਅੰਸ਼ਕ ਅਸਫਲਤਾਵਾਂ ਨੂੰ ਨਜ਼ਰਅੰਦਾਜ਼ ਨਾ ਕਰੋ**
   ```python
   # ❌ BAD: Fail entire workflow if one agent fails
   # ✅ GOOD: Return partial results with error indicators
   ```

4. **ਬੇਅੰਤ ਮੁੜ-ਕੋਸ਼ਿਸ਼ਾਂ ਨਾ ਵਰਤੋ**
   ```python
   # ❌ BAD: retry forever
   # ✅ GOOD: max_retries = 3, then dead letter
   ```

---

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ ਗਾਈਡ

### ਸਮੱਸਿਆ: ਸੁਨੇਹੇ ਕਤਾਰ ਵਿੱਚ ਫਸੇ ਹੋਏ ਹਨ

**ਲੱਛਣ:**
- ਕਤਾਰ ਵਿੱਚ ਸੁਨੇਹੇ ਇਕੱਠੇ ਹੁੰਦੇ ਜਾਂਦੇ ਹਨ
- ਏਜੰਟ ਪ੍ਰੋਸੈਸ ਨਹੀਂ ਕਰ ਰਹੇ
- ਟਾਸਕ ਦੀ ਸਥਿਤੀ "pending" 'ਤੇ ਅਟਕੀ ਹੋਈ ਹੈ

**ਨਿਦਾਨ:**
```bash
# Check queue depth
az servicebus queue show \
  --resource-group "$RG_NAME" \
  --namespace-name mybus \
  --name research-tasks \
  --query "countDetails"

# Check agent logs using Azure CLI
az containerapp logs show --name research-agent --resource-group $RG_NAME --tail 50
```

**ਹੱਲ:**

1. **ਏਜੰਟ ਰੈਪਲਿਕਾ ਦੀ ਗਿਣਤੀ ਵਧਾਓ:**
   ```bash
   az containerapp update \
     --resource-group "$RG_NAME" \
     --name research-agent \
     --min-replicas 3 \
     --max-replicas 10
   ```

2. **ਡੈੱਡ-ਲੈਟਰ ਕਤਾਰ ਦੀ ਜਾਂਚ ਕਰੋ:**
   ```bash
   az servicebus queue show \
     --resource-group "$RG_NAME" \
     --namespace-name mybus \
     --name research-tasks \
     --query "countDetails.deadLetterMessageCount"
   ```

---

### ਸਮੱਸਿਆ: ਟਾਸਕ ਦਾ ਸਮਾਂ ਮੁੱਕ ਗਿਆ/ਕਦੇ ਪੂਰਾ ਨਹੀਂ ਹੁੰਦਾ

**ਲੱਛਣ:**
- ਟਾਸਕ ਦੀ ਸਥਿਤੀ ਰਹਿੰਦੀ ਹੈ "in_progress"
- ਕੁਝ ਏਜੰਟ ਕੰਮ ਪੂਰਾ ਕਰਦੇ ਹਨ, ਹੋਰ ਨਹੀਂ
- ਕੋਈ ਗਲਤੀ ਸੁਨੇਹੇ ਨਹੀਂ

**ਨਿਦਾਨ:**
```bash
# Check task state
curl $ORCHESTRATOR_URL/task/$TASK_ID

# Check Application Insights
# Run query: traces | where customDimensions.task_id == "..."
```

**ਹੱਲ:**

1. **ਐਗਰੀਗੇਟਰ ਵਿੱਚ ਟਾਈਮਆਉਟ ਲਾਗੂ ਕਰੋ (ਅਭਿਆਸ 1)**

2. **Azure Monitor ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਏਜੰਟ ਅਸਫਲਤਾਵਾਂ ਦੀ ਜਾਂਚ ਕਰੋ:**
   ```bash
   # View logs via azd monitor
   azd monitor --logs
   
   # Or use Azure CLI to check specific container app logs
   az containerapp logs show --name <agent-name> --resource-group $RG_NAME --follow | grep "ERROR\|FAIL"
   ```

3. **ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਸਾਰੇ ਏਜੰਟ ਚੱਲ ਰਹੇ ਹਨ:**
   ```bash
   az containerapp list \
     --resource-group rg-agents \
     --query "[].{name:name, status:properties.runningStatus}"
   ```

---

## ਹੋਰ ਜਾਣੋ

### ਅਧਿਕਾਰਤ ਦਸਤਾਵੇਜ਼
- [Azure Service Bus](https://learn.microsoft.com/azure/service-bus-messaging/service-bus-messaging-overview)
- [Cosmos DB](https://learn.microsoft.com/azure/cosmos-db/introduction)
- [Container Apps DAPR](https://learn.microsoft.com/azure/container-apps/dapr-overview)
- [AI ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਪੈਟਰਨ](https://learn.microsoft.com/azure/architecture/ai-ml/guide/ai-agent-design-patterns)

### ਇਸ ਕੋਰਸ ਵਿੱਚ ਅਗਲੇ ਕਦਮ
- ← ਪਿਛਲਾ: [ਸਮਰੱਥਾ ਯੋਜਨਾਬੰਦੀ](capacity-planning.md)
- → ਅਗਲਾ: [SKU ਦੀ ਚੋਣ](sku-selection.md)
- 🏠 [ਕੋਰਸ ਦਾ ਮੁੱਖ ਪੰਨਾ](../../README.md)

### ਸੰਬੰਧਿਤ ਉਦਾਹਰਨਾਂ
- [ਮਾਈਕ੍ਰੋਸਰਵਿਸਿਜ਼ ਦੀ ਉਦਾਹਰਨ](../../../../examples/microservices) - ਸੇਵਾ ਸੰਚਾਰ ਦੇ ਪੈਟਰਨ
- [Microsoft Foundry Models ਦੀ ਉਦਾਹਰਨ](../../../../examples/azure-openai-chat) - AI ਇੰਟੀਗ੍ਰੇਸ਼ਨ

---

## ਸਾਰ

**ਤੁਸੀਂ ਸਿੱਖਿਆ ਹੈ:**
- ✅ ਤਾਲਮੇਲ ਦੇ ਪੰਜ ਪੈਟਰਨ (ਕ੍ਰਮਵਾਰ, ਸਮਾਂਤਰ, ਪਦਅਨੁਕ੍ਰਮਿਕ, ਇਵੈਂਟ-ਅਧਾਰਿਤ, ਸਹਿਮਤੀ)
- ✅ Azure 'ਤੇ ਬਹੁ-ਏਜੰਟ ਆਰਕੀਟੈਕਚਰ (Service Bus, Cosmos DB, Container Apps)
- ✅ ਵੰਡੇ ਹੋਏ ਏਜੰਟਾਂ ਵਿੱਚ ਸਟੇਟ ਪ੍ਰਬੰਧਨ
- ✅ ਟਾਈਮਆਉਟ ਹੈਂਡਲਿੰਗ, ਮੁੜ-ਕੋਸ਼ਿਸ਼ਾਂ ਅਤੇ ਸਰਕਿਟ ਬ੍ਰੇਕਰ
- ✅ ਵੰਡੇ ਹੋਏ ਸਿਸਟਮਾਂ ਦੀ ਨਿਗਰਾਨੀ ਅਤੇ ਡੀਬੱਗਿੰਗ
- ✅ ਲਾਗਤ ਘਟਾਉਣ ਦੀਆਂ ਰਣਨੀਤੀਆਂ

**ਮੁੱਖ ਸਿੱਖਿਆਵਾਂ:**
1. **ਸਹੀ ਪੈਟਰਨ ਚੁਣੋ** - ਕ੍ਰਮਬੱਧ ਵਰਕਫ਼ਲੋਆਂ ਲਈ ਕ੍ਰਮਵਾਰ, ਤੇਜ਼ੀ ਲਈ ਸਮਾਂਤਰ, ਲਚਕਤਾ ਲਈ ਇਵੈਂਟ-ਅਧਾਰਿਤ
2. **ਸਟੇਟ ਦਾ ਧਿਆਨ ਨਾਲ ਪ੍ਰਬੰਧਨ ਕਰੋ** - ਸਾਂਝੇ ਸਟੇਟ ਲਈ Cosmos DB ਜਾਂ ਇਸ ਵਰਗਾ ਹੱਲ ਵਰਤੋ
3. **ਅਸਫਲਤਾਵਾਂ ਨੂੰ ਸੁਚੱਜੇ ਢੰਗ ਨਾਲ ਸੰਭਾਲੋ** - ਟਾਈਮਆਉਟ, ਮੁੜ-ਕੋਸ਼ਿਸ਼ਾਂ, ਸਰਕਿਟ ਬ੍ਰੇਕਰ, ਡੈੱਡ-ਲੈਟਰ ਕਤਾਰਾਂ
4. **ਹਰ ਚੀਜ਼ ਦੀ ਨਿਗਰਾਨੀ ਕਰੋ** - ਡੀਬੱਗਿੰਗ ਲਈ ਵੰਡਿਆ ਹੋਇਆ ਟ੍ਰੇਸਿੰਗ ਜ਼ਰੂਰੀ ਹੈ
5. **ਲਾਗਤਾਂ ਨੂੰ ਅਨੁਕੂਲ ਬਣਾਓ** - ਜ਼ੀਰੋ ਤੱਕ ਸਕੇਲ ਕਰੋ, ਸਰਵਰਲੈੱਸ ਵਰਤੋ, ਕੈਸ਼ਿੰਗ ਲਾਗੂ ਕਰੋ

**ਅਗਲੇ ਕਦਮ:**
1. ਵਿਹਾਰਕ ਅਭਿਆਸ ਪੂਰੇ ਕਰੋ
2. ਆਪਣੇ ਵਰਤੋਂ-ਮਾਮਲੇ ਲਈ ਬਹੁ-ਏਜੰਟ ਸਿਸਟਮ ਬਣਾਓ
3. ਦਾ ਅਧਿਐਨ ਕਰੋ [SKU ਦੀ ਚੋਣ](sku-selection.md) ਕਾਰਗੁਜ਼ਾਰੀ ਅਤੇ ਲਾਗਤ ਨੂੰ ਅਨੁਕੂਲ ਬਣਾਉਣ ਲਈ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->