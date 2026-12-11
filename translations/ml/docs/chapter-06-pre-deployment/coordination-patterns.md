# മൾട്ടി-ഏജന്റ് ഏകോപന മാതൃകകൾ

⏱️ **കണക്കാക്കിയ സമയം**: വായിക്കാൻ 60–75 മിനിറ്റ്; നടപ്പിലാക്കാൻ നിരവധി മണിക്കൂറുകൾ | 💰 **കണക്കാക്കിയ ചെലവ്**: വർക്ക്‌ലോഡിനെ ആശ്രയിച്ചിരിക്കുന്നു | ⭐ **സങ്കീർണ്ണത**: ഉന്നതം

**📚 പഠന പാത:**
- ← മുമ്പത്തേത്: [ശേഷി ആസൂത്രണം](capacity-planning.md) - റിസോഴ്‌സ് വലുപ്പനിർണ്ണയവും സ്കെയിലിംഗ് തന്ത്രങ്ങളും
- 🎯 **നിങ്ങൾ ഇവിടെയാണ്**: മൾട്ടി-ഏജന്റ് ഏകോപന മാതൃകകൾ (ഓർക്കസ്ട്രേഷൻ, ആശയവിനിമയം, സ്റ്റേറ്റ് മാനേജ്മെന്റ്)
- → അടുത്തത്: [SKU തിരഞ്ഞെടുക്കൽ](sku-selection.md) - ശരിയായ Azure സേവനങ്ങൾ തിരഞ്ഞെടുക്കൽ
- 🏠 [കോഴ്‌സ് ഹോം](../../README.md)

---

## നിങ്ങൾ എന്താണ് പഠിക്കുക

ഈ പാഠം പൂർത്തിയാക്കുമ്പോൾ, നിങ്ങൾക്ക് ഇവ ചെയ്യാനാകും:
- മനസ്സിലാക്കുക **മൾട്ടി-ഏജന്റ് ആർക്കിടെക്ചർ** മാതൃകകളും അവ എപ്പോൾ ഉപയോഗിക്കണമെന്നതും
- നടപ്പിലാക്കുക **ഓർക്കസ്ട്രേഷൻ മാതൃകകൾ** (കേന്ദ്രീകൃതം, വികേന്ദ്രീകൃതം, ശ്രേണീബദ്ധം)
- രൂപകൽപ്പന ചെയ്യുക **ഏജന്റ് ആശയവിനിമയ** തന്ത്രങ്ങൾ (സിൻക്രണസ്, അസിങ്ക്രണസ്, ഇവന്റ്-ഡ്രിവൺ)
- കൈകാര്യം ചെയ്യുക **പങ്കിട്ട സ്റ്റേറ്റ്** വിതരണം ചെയ്ത ഏജന്റുകൾക്കിടയിൽ
- വിന്യസിക്കുക **മൾട്ടി-ഏജന്റ് സിസ്റ്റങ്ങൾ** AZD ഉപയോഗിച്ച് Azure-ൽ
- പ്രയോഗിക്കുക **ഏകോപന മാതൃകകൾ** യഥാർത്ഥ ലോകത്തിലെ AI സാഹചര്യങ്ങൾക്കായി
- വിതരണം ചെയ്ത ഏജന്റ് സിസ്റ്റങ്ങൾ നിരീക്ഷിക്കുകയും ഡീബഗ് ചെയ്യുകയും ചെയ്യുക

## മൾട്ടി-ഏജന്റ് ഏകോപനം പ്രധാനമാകുന്നത് എന്തുകൊണ്ട്

### പരിണാമം: സിംഗിൾ ഏജന്റിൽ നിന്ന് മൾട്ടി-ഏജന്റിലേക്ക്

**സിംഗിൾ ഏജന്റ് (ലളിതം):**
```
User → Agent → Response
```
- ✅ മനസ്സിലാക്കാനും നടപ്പിലാക്കാനും എളുപ്പം
- ✅ ലളിതമായ ജോലികൾക്ക് വേഗം
- ❌ ഒരൊറ്റ മോഡലിന്റെ കഴിവുകളാൽ പരിമിതപ്പെടുന്നു
- ❌ സങ്കീർണ്ണമായ ജോലികൾ സമാന്തരമായി നടത്താനാവില്ല
- ❌ പ്രത്യേക വൈദഗ്ധ്യമില്ല

**മൾട്ടി-ഏജന്റ് സിസ്റ്റം (ഉന്നതം):**
```mermaid
graph TD
    Orchestrator[Orchestrator] --> Agent1[Agent1<br/>Plan]
    Orchestrator --> Agent2[Agent2<br/>Code]
    Orchestrator --> Agent3[Agent3<br/>Review]
```
- ✅ നിർദിഷ്ട ജോലികൾക്കായി പ്രത്യേക ഏജന്റുകൾ
- ✅ വേഗത്തിനായി സമാന്തര നിർവഹണം
- ✅ മോഡുലാർ, പരിപാലിക്കാൻ എളുപ്പം
- ✅ സങ്കീർണ്ണമായ വർക്ക്‌ഫ്ലോകൾക്ക് കൂടുതൽ അനുയോജ്യം
- ⚠️ ഏകോപന ലോജിക് ആവശ്യമാണ്

**ഉപമ**: സിംഗിൾ ഏജന്റ് എല്ലാ ജോലികളും ചെയ്യുന്ന ഒരാളെപ്പോലെയാണ്. മൾട്ടി-ഏജന്റ്, ഓരോ അംഗത്തിനും പ്രത്യേക കഴിവുകളുള്ള ഒരു ടീമിനെപ്പോലെയാണ് (ഗവേഷകൻ, കോഡർ, നിരൂപകൻ, എഴുത്തുകാരൻ) ഒരുമിച്ച് പ്രവർത്തിക്കുന്നു.

---

## പ്രധാന ഏകോപന മാതൃകകൾ

### മാതൃക 1: ക്രമാനുസൃത ഏകോപനം (ഉത്തരവാദിത്ത ശൃംഖല)

**എപ്പോൾ ഉപയോഗിക്കണം**: ജോലികൾ നിർദിഷ്ട ക്രമത്തിൽ പൂർത്തിയാക്കണം; ഓരോ ഏജന്റും മുമ്പത്തെ ഔട്ട്പുട്ടിനെ അടിസ്ഥാനമാക്കി പ്രവർത്തിക്കുന്നു.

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

**പ്രയോജനങ്ങൾ:**
- ✅ വ്യക്തമായ ഡാറ്റാ പ്രവാഹം
- ✅ ഡീബഗ് ചെയ്യാൻ എളുപ്പം
- ✅ പ്രവചിക്കാവുന്ന നിർവഹണക്രമം

**പരിമിതികൾ:**
- ❌ കൂടുതൽ മന്ദഗതിയിലാണ് (സമാന്തര നിർവഹണമില്ല)
- ❌ ഒരു പരാജയം മുഴുവൻ ശൃംഖലയെയും തടയും
- ❌ പരസ്പരാശ്രിത ജോലികൾ കൈകാര്യം ചെയ്യാനാവില്ല

**ഉദാഹരണ ഉപയോഗ സാഹചര്യങ്ങൾ:**
- ഉള്ളടക്ക സൃഷ്ടി പൈപ്പ്‌ലൈൻ (ഗവേഷണം → എഴുത്ത് → എഡിറ്റിംഗ് → പ്രസിദ്ധീകരണം)
- കോഡ് ജനറേഷൻ (ആസൂത്രണം → നടപ്പിലാക്കൽ → പരിശോധന → വിന്യസിക്കൽ)
- റിപ്പോർട്ട് ജനറേഷൻ (ഡാറ്റ ശേഖരണം → വിശകലനം → ദൃശ്യവൽക്കരണം → സംഗ്രഹം)

---

### മാതൃക 2: സമാന്തര ഏകോപനം (ഫാൻ-ഔട്ട്/ഫാൻ-ഇൻ)

**എപ്പോൾ ഉപയോഗിക്കണം**: സ്വതന്ത്ര ജോലികൾ ഒരേസമയം പ്രവർത്തിപ്പിച്ച്, അവസാനം ഫലങ്ങൾ കൂട്ടിച്ചേർക്കാം.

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

**പ്രയോജനങ്ങൾ:**
- ✅ വേഗം (സമാന്തര നിർവഹണം)
- ✅ തകരാറുകളെ അതിജീവിക്കാൻ കഴിവുള്ളത് (ഭാഗിക ഫലങ്ങൾ സ്വീകാര്യമാണ്)
- ✅ തിരശ്ചീനമായി സ്കെയിൽ ചെയ്യാം

**പരിമിതികൾ:**
- ⚠️ ഫലങ്ങൾ ക്രമം തെറ്റി എത്താം
- ⚠️ സമാഹരണ ലോജിക് ആവശ്യമാണ്
- ⚠️ സങ്കീർണ്ണമായ സ്റ്റേറ്റ് മാനേജ്മെന്റ്

**ഉദാഹരണ ഉപയോഗ സാഹചര്യങ്ങൾ:**
- ഒന്നിലധികം ഉറവിടങ്ങളിൽ നിന്നുള്ള ഡാറ്റ ശേഖരണം (APIs + ഡാറ്റാബേസുകൾ + വെബ് സ്ക്രാപ്പിംഗ്)
- മത്സര വിശകലനം (ഒന്നിലധികം മോഡലുകൾ പരിഹാരങ്ങൾ സൃഷ്ടിക്കുന്നു; മികച്ചത് തിരഞ്ഞെടുക്കുന്നു)
- വിവർത്തന സേവനങ്ങൾ (ഒന്നിലധികം ഭാഷകളിലേക്ക് ഒരേസമയം വിവർത്തനം ചെയ്യുക)

---

### മാതൃക 3: ശ്രേണീബദ്ധ ഏകോപനം (മാനേജർ-വർക്കർ)

**എപ്പോൾ ഉപയോഗിക്കണം**: സബ്-ടാസ്‌ക്കുകളുള്ള സങ്കീർണ്ണ വർക്ക്‌ഫ്ലോകൾ; ചുമതലകൾ ഏൽപ്പിക്കേണ്ട സാഹചര്യം.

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

**പ്രയോജനങ്ങൾ:**
- ✅ സങ്കീർണ്ണമായ വർക്ക്‌ഫ്ലോകൾ കൈകാര്യം ചെയ്യുന്നു
- ✅ മോഡുലാർ, പരിപാലിക്കാൻ എളുപ്പം
- ✅ ഉത്തരവാദിത്തങ്ങളുടെ അതിരുകൾ വ്യക്തം

**പരിമിതികൾ:**
- ⚠️ കൂടുതൽ സങ്കീർണ്ണമായ ആർക്കിടെക്ചർ
- ⚠️ കൂടുതൽ ലേറ്റൻസി (ഒന്നിലധികം ഏകോപന പാളികൾ)
- ⚠️ അത്യാധുനിക ഓർക്കസ്ട്രേഷൻ ആവശ്യമാണ്

**ഉദാഹരണ ഉപയോഗ സാഹചര്യങ്ങൾ:**
- എന്റർപ്രൈസ് ഡോക്യുമെന്റ് പ്രോസസ്സിംഗ് (വർഗ്ഗീകരിക്കുക → റൂട്ട് ചെയ്യുക → പ്രോസസ്സ് ചെയ്യുക → ആർക്കൈവ് ചെയ്യുക)
- മൾട്ടി-സ്റ്റേജ് ഡാറ്റാ പൈപ്പ്‌ലൈനുകൾ (ഉൾക്കൊള്ളുക → വൃത്തിയാക്കുക → രൂപാന്തരപ്പെടുത്തുക → വിശകലനം ചെയ്യുക → റിപ്പോർട്ട് ചെയ്യുക)
- സങ്കീർണ്ണ ഓട്ടോമേഷൻ വർക്ക്‌ഫ്ലോകൾ (ആസൂത്രണം → റിസോഴ്‌സ് വിനിയോഗം → നിർവഹണം → നിരീക്ഷണം)

---

### മാതൃക 4: ഇവന്റ്-ഡ്രിവൺ ഏകോപനം (പബ്ലിഷ്-സബ്‌സ്‌ക്രൈബ്)

**എപ്പോൾ ഉപയോഗിക്കണം**: ഏജന്റുകൾക്ക് ഇവന്റുകളോട് പ്രതികരിക്കണം, കൂടാതെ അയഞ്ഞ ബന്ധിപ്പിക്കൽ ആവശ്യമാണ്.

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

**പ്രയോജനങ്ങൾ:**
- ✅ ഏജന്റുകൾ തമ്മിൽ അയഞ്ഞ ബന്ധിപ്പിക്കൽ
- ✅ പുതിയ ഏജന്റുകളെ ചേർക്കാൻ എളുപ്പം (സബ്‌സ്‌ക്രൈബ് ചെയ്താൽ മതി)
- ✅ അസിങ്ക്രണസ് പ്രോസസ്സിംഗ്
- ✅ പ്രതിരോധശേഷിയുള്ളത് (സന്ദേശ സ്ഥിരത)

**പരിമിതികൾ:**
- ⚠️ ഒടുവിൽ സുസ്ഥിരമാകുന്ന പൊരുത്തം
- ⚠️ ഡീബഗ് ചെയ്യാൻ സങ്കീർണ്ണം
- ⚠️ സന്ദേശങ്ങളുടെ ക്രമം സംബന്ധിച്ച വെല്ലുവിളികൾ

**ഉദാഹരണ ഉപയോഗ സാഹചര്യങ്ങൾ:**
- തത്സമയ നിരീക്ഷണ സംവിധാനങ്ങൾ (അലേർട്ടുകൾ, ഡാഷ്‌ബോർഡുകൾ, ലോഗുകൾ)
- മൾട്ടി-ചാനൽ അറിയിപ്പുകൾ (ഇമെയിൽ, SMS, പുഷ്, Slack)
- ഡാറ്റാ പ്രോസസ്സിംഗ് പൈപ്പ്‌ലൈനുകൾ (ഒരേ ഡാറ്റയുടെ ഒന്നിലധികം ഉപഭോക്താക്കൾ)

---

### മാതൃക 5: സമവായാധിഷ്ഠിത ഏകോപനം (വോട്ടെടുപ്പ്/ക്വോറം)

**എപ്പോൾ ഉപയോഗിക്കണം**: തുടരുന്നതിന് മുമ്പ് ഒന്നിലധികം ഏജന്റുകളിൽ നിന്ന് സമ്മതം ആവശ്യമാണ്.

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

**പ്രയോജനങ്ങൾ:**
- ✅ ഉയർന്ന കൃത്യത (ഒന്നിലധികം അഭിപ്രായങ്ങൾ)
- ✅ തകരാറുകളെ അതിജീവിക്കാൻ കഴിവുള്ളത് (ന്യൂനപക്ഷ പരാജയങ്ങൾ സ്വീകാര്യമാണ്)
- ✅ ഗുണനിലവാര ഉറപ്പ് അന്തർനിർമ്മിതം

**പരിമിതികൾ:**
- ❌ ചെലവേറിയത് (ഒന്നിലധികം മോഡൽ കോളുകൾ)
- ❌ കൂടുതൽ മന്ദഗതിയിലാണ് (എല്ലാ ഏജന്റുകളെയും കാത്തിരിക്കുന്നു)
- ⚠️ തർക്ക പരിഹാരം ആവശ്യമാണ്

**ഉദാഹരണ ഉപയോഗ സാഹചര്യങ്ങൾ:**
- ഉള്ളടക്ക മോഡറേഷൻ (ഒന്നിലധികം മോഡലുകൾ ഉള്ളടക്കം അവലോകനം ചെയ്യുന്നു)
- കോഡ് അവലോകനം (ഒന്നിലധികം ലിന്ററുകൾ/അനലൈസറുകൾ)
- മെഡിക്കൽ രോഗനിർണയം (ഒന്നിലധികം AI മോഡലുകൾ, വിദഗ്ധരുടെ സാധൂകരണം)

---

## ആർക്കിടെക്ചർ അവലോകനം

### Azure-ലെ സമ്പൂർണ്ണ മൾട്ടി-ഏജന്റ് സിസ്റ്റം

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

**പ്രധാന ഘടകങ്ങൾ:**

| ഘടകം | ഉദ്ദേശ്യം | Azure സേവനം |
|-----------|---------|---------------|
| **API ഗേറ്റ്‌വേ** | പ്രവേശനകേന്ദ്രം, നിരക്ക് നിയന്ത്രണം, പ്രാമാണീകരണം | API Management |
| **ഓർക്കസ്ട്രേറ്റർ** | ഏജന്റ് വർക്ക്‌ഫ്ലോകൾ ഏകോപിപ്പിക്കുന്നു | Container Apps |
| **മെസേജ് ക്യൂ** | അസിങ്ക്രണസ് ആശയവിനിമയം | Service Bus / Event Hubs |
| **ഏജന്റുകൾ** | പ്രത്യേക AI വർക്കർമാർ | Container Apps / Functions |
| **സ്റ്റേറ്റ് സ്റ്റോർ** | പങ്കിട്ട സ്റ്റേറ്റ്, ടാസ്‌ക് ട്രാക്കിംഗ് | Cosmos DB |
| **ആർട്ടിഫാക്റ്റ് സ്റ്റോറേജ്** | ഡോക്യുമെന്റുകൾ, ഫലങ്ങൾ, ലോഗുകൾ | Blob Storage |
| **നിരീക്ഷണം** | വിതരണം ചെയ്ത ട്രേസിംഗ്, ലോഗുകൾ | Application Insights |

Service Bus ക്യൂകൾ/ടോപ്പിക്കുകളും Event Hubs-ഉം വ്യത്യസ്ത ഡെലിവറി/ഉപഭോഗ മാതൃകകളുള്ള വ്യത്യസ്ത സേവനങ്ങളാണ്; താഴെയുള്ള Service Bus വർക്കർ കോഡിന് പകരമായി Event Hubs നേരിട്ട് ഉപയോഗിക്കാനാവില്ല. സമാന്തരത, സ്ഥിരമായി സൂക്ഷിച്ച സന്ദേശങ്ങൾ, മോഡൽ വോട്ടെടുപ്പ് എന്നിവ മാത്രം തകരാർ സഹിഷ്ണുതയോ ഉയർന്ന കൃത്യതയോ ഉറപ്പാക്കുന്നില്ല.

---

## മുൻവ്യവസ്ഥകൾ

### ആവശ്യമായ ഉപകരണങ്ങൾ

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

### Azure ആവശ്യകതകൾ

- സജീവ Azure സബ്‌സ്‌ക്രിപ്ഷൻ
- ഇവ സൃഷ്ടിക്കാനുള്ള അനുമതികൾ:
  - Container Apps
  - Service Bus നെയിംസ്‌പേസുകൾ
  - Cosmos DB അക്കൗണ്ടുകൾ
  - സ്റ്റോറേജ് അക്കൗണ്ടുകൾ
  - Application Insights

### മുൻകൂർ അറിവ്

നിങ്ങൾ ഇവ പൂർത്തിയാക്കിയിരിക്കണം:
- [കോൺഫിഗറേഷൻ മാനേജ്മെന്റ്](../chapter-03-configuration/configuration.md)
- [പ്രാമാണീകരണവും സുരക്ഷയും](../chapter-03-configuration/authsecurity.md)
- [മൈക്രോസർവീസസ് ഉദാഹരണം](../../../../examples/microservices)

---

## നടപ്പിലാക്കൽ മാർഗ്ഗനിർദ്ദേശം

> **വിന്യസിക്കാവുന്ന ലാബല്ല, ഡിസൈൻ ഭാഗങ്ങൾ:** പ്രോജക്റ്റ് ട്രീയും `File:` താഴെയുള്ള ലേബലുകളും നിങ്ങളുടെ സ്വന്തം പ്രോജക്റ്റിൽ സൃഷ്ടിക്കേണ്ട ഫയലുകളെ വിവരിക്കുന്നു; ഈ റിപ്പോസിറ്ററിയിൽ സമ്പൂർണ്ണ `multi-agent-system` ആപ്ലിക്കേഷൻ ഇല്ല. നഷ്ടമായ ഭാഗങ്ങളിൽ main/പാരാമീറ്റർ ടെംപ്ലേറ്റുകൾ, Container Apps പരിസ്ഥിതി/രജിസ്ട്രി, Dockerfiles, ഡിപെൻഡൻസി ലോക്കുകൾ, Cosmos ഡാറ്റാബേസ്/കണ്ടെയ്‌നർ സജ്ജീകരണം, മോഡൽ വിന്യാസങ്ങൾ, ഐഡന്റിറ്റി/റോൾ കോൺഫിഗറേഷൻ, സ്കെയിലിംഗ് നിയമങ്ങൾ, സമാന്തര വർക്കർമാർ/ക്യൂകൾ എന്നിവ ഉൾപ്പെടുന്നു. ഇവ `azd init` ഫയലുകൾ സൃഷ്ടിക്കുമെന്ന് പ്രതീക്ഷിക്കരുത്, അല്ലെങ്കിൽ `azd up` സ്നിപ്പെറ്റുകൾ മാറ്റമില്ലാതെ വിന്യസിക്കാമെന്നും കരുതരുത്. പ്രവർത്തിപ്പിക്കാവുന്ന തുടക്കത്തിനായി, പൂർത്തിയാക്കുക [മൾട്ടി-ഏജന്റ് അടിസ്ഥാനങ്ങൾ](../chapter-05-multi-agent/multi-agent-basics.md).

**റൺടൈം മുൻധാരണകൾ:** Python 3.10+, `azure-servicebus`, `azure-cosmos`, `openai`, Flask, കൂടാതെ (നിരീക്ഷണത്തിനായി) `azure-monitor-opentelemetry`; ഓരോ സേവന ഇമേജിലും Python import path-ൽ ചേർക്കുക. Cosmos `shared` ഇത് Python import path-ൽ ഉണ്ടായിരിക്കണം `agent-state/tasks` കണ്ടെയ്‌നർ ഇതിനകം തന്നെ partition key സഹിതം ഉണ്ടായിരിക്കണം `/id`കീ-അധിഷ്ഠിത കണക്ഷനുകൾ ഈ ഭാഗങ്ങൾ ലളിതമാക്കുന്നതാണ്; പ്രൊഡക്ഷൻ മാർഗ്ഗനിർദ്ദേശമല്ല: സ്കോപ്പ് ചെയ്ത Service Bus ഉപയോഗിച്ച് മാനേജ്ഡ് ഐഡന്റിറ്റികൾക്ക് മുൻഗണന നൽകുക/Cosmos/OpenAI ഡാറ്റാ-പ്ലെയിൻ റോളുകൾ. ഔട്ട്പുട്ടുകളിലോ ലോഗുകളിലോ കീകൾ വെളിപ്പെടുത്തരുത്.

Service Bus ഡെലിവറി **കുറഞ്ഞത് ഒരിക്കലെങ്കിലും**. ഓരോ ടാസ്‌ക്കിനും ഐഡംപൊട്ടൻസി നിലനിലനിർത്തുക **ഓരോ ഘട്ടത്തിനും**, ഓപ്റ്റിമിസ്റ്റിക് കൺകറൻസി ഉപയോഗിക്കുക (ETags) വായിക്കുക/മാറ്റുക/എഴുതുക എന്ന സ്റ്റേറ്റ് പ്രവർത്തനത്തിനായി, ദീർഘമായ പ്രോസസ്സിംഗിനിടെ സന്ദേശ ലോക്കുകൾ പുതുക്കുക. താഴെയുള്ള ലളിതമായ സ്റ്റേറ്റ് മാനേജർ ക്രമാനുസൃത നിർവഹണത്തിനുള്ളതാണ്; ഈ പ്രൊഡക്ഷൻ ഉറപ്പുകൾ ഇതിൽ നടപ്പാക്കിയിട്ടില്ല.

### പ്രോജക്റ്റ് ഘടന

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

## പാഠം 1: ക്രമാനുസൃത ഏകോപന മാതൃക

### നടപ്പിലാക്കൽ: ഉള്ളടക്ക സൃഷ്ടി പൈപ്പ്‌ലൈൻ

ഒരു ക്രമാനുസൃത പൈപ്പ്‌ലൈൻ രൂപകൽപ്പന ചെയ്യാം: ഗവേഷണം → എഴുത്ത് → എഡിറ്റിംഗ്. പ്രസിദ്ധീകരണം ഈ ഉദാഹരണത്തിന്റെ ഭാഗമല്ല.

### 1. AZD കോൺഫിഗറേഷൻ

**ഫയൽ: `azure.yaml`**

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

### 2. ഇൻഫ്രാസ്ട്രക്ചർ: ഏകോപനത്തിനുള്ള Service Bus

**ഫയൽ: `infra/core/servicebus.bicep`**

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

### 3. പങ്കിട്ട സ്റ്റേറ്റ് മാനേജർ

**ഫയൽ: `src/shared/state_manager.py`**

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

### 4. ഓർക്കസ്ട്രേറ്റർ സേവനം

**ഫയൽ: `src/orchestrator/app.py`**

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

### 5. ഗവേഷണ ഏജന്റ്

**ഫയൽ: `src/agents/research/app.py`**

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

### 6. എഴുത്ത് ഏജന്റ്

**ഫയൽ: `src/agents/writer/app.py`**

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

### 7. എഡിറ്റർ ഏജന്റ്

**ഫയൽ: `src/agents/editor/app.py`**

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

### 8. വിന്യസിക്കുകയും പരിശോധിക്കുകയും ചെയ്യുക

ഈ കമാൻഡുകൾ പ്രയോഗിക്കാനാവുക **നഷ്ടമായ പ്രോജക്റ്റ് ഫയലുകൾ നിങ്ങൾ നടപ്പിലാക്കിയതിന് ശേഷം മാത്രമാണ്**. ഇന്ററാക്ടീവ് Foundry ഏജന്റ് ഇനീഷ്യലൈസേഷൻ ഒരു പ്രത്യേക വർക്ക്‌ഫ്ലോയാണ്; ഇത് ഈ Service Bus ഡിസൈൻ സൃഷ്ടിക്കുന്നില്ല.

```bash
# In your completed custom project
azd up

# Alternative in a SEPARATE empty folder (GA bundle workflow requires azd >= 1.37.0)
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> കാണുക [AZD AI CLI കമാൻഡുകൾ](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) എല്ലാ `azd ai` ഫ്ലാഗുകളും ഓപ്ഷനുകളും.

```bash
# Get orchestrator URL
ORCHESTRATOR_URL=$(azd env get-values | grep ORCHESTRATOR_URL | cut -d '=' -f2 | tr -d '"')

# Create content
curl -X POST $ORCHESTRATOR_URL/create-content \
  -H "Content-Type: application/json" \
  -d '{"topic": "The Future of AI in Healthcare"}'
```

**✅ പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ട്:**
```json
{
  "task_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "status": "started",
  "workflow": "sequential",
  "steps": ["research", "write", "edit"],
  "message": "Content creation pipeline initiated"
}
```

**ടാസ്‌ക് പുരോഗതി പരിശോധിക്കുക:**
```bash
TASK_ID="a1b2c3d4-e5f6-7890-abcd-ef1234567890"
curl $ORCHESTRATOR_URL/task/$TASK_ID
```

**✅ പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ട് (പൂർത്തിയായി):**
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

## പാഠം 2: സമാന്തര ഏകോപന മാതൃക

### നടപ്പിലാക്കൽ: ഒന്നിലധികം ഉറവിടങ്ങളിൽ നിന്നുള്ള ഗവേഷണ സമാഹാരകൻ

ഒന്നിലധികം ഉറവിടങ്ങളിൽ നിന്ന് ഒരേസമയം വിവരങ്ങൾ ശേഖരിക്കുന്ന ഒരു സമാന്തര സംവിധാനം നിർമ്മിക്കാം.

### സമാന്തര ഓർക്കസ്ട്രേറ്റർ

**ഫയൽ: `src/orchestrator/parallel_workflow.py`**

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

### സമാഹരണ ലോജിക്

**ഫയൽ: `src/agents/aggregator/app.py`**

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

**സമാന്തര മാതൃകയുടെ പ്രയോജനങ്ങൾ:**
- ⚡ **സാധ്യതയുള്ള കുറഞ്ഞ ലേറ്റൻസി** (ഏറ്റവും മന്ദഗതിയിലുള്ള വർക്കറിന്റെ സമയവും ഏകോപന ഓവർഹെഡും ചേർന്നതിനെ ആശ്രയിച്ചിരിക്കുന്നു)
- 🔄 **ഭാഗിക ഫലങ്ങൾ പിന്തുണയ്ക്കാനാകും** വ്യക്തമായ സമയപരിധിയും പരാജയ നയവും ഉപയോഗിച്ച് (അടിസ്ഥാന സമാഹാരകനിൽ ഇത് നടപ്പാക്കിയിട്ടില്ല)
- 📈 **സ്കെയിൽ ചെയ്യാവുന്നത്** (കൂടുതൽ ഏജന്റുകളെ എളുപ്പത്തിൽ ചേർക്കാം)

---

## പ്രായോഗിക അഭ്യാസങ്ങൾ

### അഭ്യാസം 1: ടൈംഔട്ട് കൈകാര്യം ചെയ്യൽ ചേർക്കുക ⭐⭐ (ഇടത്തരം)

**ലക്ഷ്യം**: മന്ദഗതിയിലുള്ള ഏജന്റുകൾക്കായി സമാഹാരകൻ അനന്തമായി കാത്തിരിക്കാതിരിക്കാൻ ടൈംഔട്ട് ലോജിക് നടപ്പിലാക്കുക.

**തുടക്ക സ്ഥിതി:** ക്യൂ വർക്കറുമായി സംയോജിപ്പിക്കുന്നതിന് മുമ്പ് ഈ ലോക്കൽ ഡെഡ്‌ലൈൻ സിമുലേഷൻ പ്രവർത്തിപ്പിക്കുക. മറ്റൊരു സന്ദേശം എത്തുമ്പോൾ മാത്രം പരിശോധിക്കുന്ന ടൈംഔട്ട്, പ്രതികരിക്കാത്ത വർക്കർ ഒന്നും അയച്ചില്ലെങ്കിൽ ഒരിക്കലും പ്രവർത്തിക്കില്ല.

**ഘട്ടങ്ങൾ**:

1. **സമാഹാരകനിൽ ടൈംഔട്ട് ട്രാക്കിംഗ് ചേർക്കുക:**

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

2. **പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ട്:**

```text
{'completed_agents': 3, 'timed_out': True}
```

3. **ക്യൂ സിസ്റ്റം സംയോജനം (ഡിസൈൻ ചുമതല):** ടാസ്‌ക് സൃഷ്ടിക്കുമ്പോൾ ഡിസ്‌പാച്ച് സമയപരിധിയും പ്രതീക്ഷിക്കുന്ന ഏജന്റുകളും സ്ഥിരമായി സൂക്ഷിക്കുക; ഇൻകമിംഗ് ഫലങ്ങളെ ആശ്രയിക്കാതെ ആനുകാലികമായി ഡെഡ്‌ലൈൻ പരിശോധിക്കുക; ഭാഗിക ഫലങ്ങൾ ആറ്റോമിക്കായി അന്തിമമാക്കുക; അന്തിമമാക്കിയ ടാസ്‌ക്കുകൾക്കുള്ള വൈകിയ/തനിപ്പകർപ്പ് സന്ദേശങ്ങൾ അവഗണിക്കുക. ലോക്കൽ ടൈംഔട്ട് റിമോട്ട് വർക്കർമാരെ റദ്ദാക്കുന്നില്ല.

നിങ്ങൾ നടപ്പിലാക്കിയ പ്രോജക്റ്റിന് മാത്രം:

```bash
azd deploy aggregator

# Submit task
curl -X POST $ORCHESTRATOR_URL/research-parallel \
  -H "Content-Type: application/json" \
  -d '{"query": "AI safety research"}'

# Check results after 30 seconds
curl $ORCHESTRATOR_URL/task/$TASK_ID
```

**✅ വിജയ മാനദണ്ഡങ്ങൾ:**
- ✅ ഏജന്റ് പൂർത്തിയാകാതിരുന്നാലും ലോക്കൽ പരിശോധന ഒരു സെക്കൻഡ് സമയപരിധിക്കുള്ളിൽ മടങ്ങുന്നു
- ✅ പ്രതികരണം ഭാഗിക ഫലങ്ങൾ സൂചിപ്പിക്കുന്നു (`"timed_out": true`)
- ✅ ലഭ്യമായ ഫലങ്ങൾ മടക്കിനൽകുന്നു (4 ഏജന്റുകളിൽ 3 എണ്ണം)

**സമയം**: 20–25 മിനിറ്റ്

---

### അഭ്യാസം 2: റിട്രൈ ലോജിക് നടപ്പിലാക്കുക ⭐⭐⭐ (ഉന്നതം)

**ലക്ഷ്യം**: പരാജയപ്പെട്ട ഏജന്റ് ടാസ്‌ക്കുകൾ ഉപേക്ഷിക്കുന്നതിന് മുമ്പ് സ്വയമേവ വീണ്ടും ശ്രമിക്കുക.

**ഘട്ടങ്ങൾ**:

1. **ഇഷ്ടാനുസൃത റിട്രൈ കൗണ്ടറുകൾ വീണ്ടും ക്യൂവിൽ ചേർക്കുന്നതിനുപകരം Service Bus ഡെലിവറി എണ്ണങ്ങൾ ഉപയോഗിക്കുക:**

```python
import json
import time
# Integration fragment: use a live peek-lock ServiceBusReceiver.
# Set queue maxDeliveryCount to 4 for one attempt + up to three retries.
```

2. **ഏജന്റുകളിൽ റിട്രൈ ഹാൻഡ്‌ലർ ചേർക്കുക:**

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

3. **ഡെഡ്-ലെറ്റർ ക്യൂ നിരീക്ഷിക്കുക:**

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

**✅ വിജയ മാനദണ്ഡങ്ങൾ:**
- ✅ പരാജയപ്പെട്ട ടാസ്‌ക്കുകൾ സ്വയമേവ വീണ്ടും ശ്രമിക്കുന്നു (പരമാവധി 3 തവണ വരെ)
- ✅ റിട്രൈകൾക്കിടയിൽ എക്സ്പോണൻഷ്യൽ ബാക്ക്ഓഫ് (5s, 10s, 20s), ആവശ്യമുള്ളിടത്ത് സന്ദേശ ലോക്ക് പുതുക്കലോടെ
- ✅ പരമാവധി റിട്രൈകൾക്ക് ശേഷം സന്ദേശങ്ങൾ ഡെഡ്-ലെറ്റർ ക്യൂവിലേക്ക് പോകുന്നു
- ✅ ഡെഡ്-ലെറ്റർ സന്ദേശങ്ങൾ പരിശോധിക്കാം; അവ വീണ്ടും പ്ലേ ചെയ്യാൻ പ്രത്യേകം ഐഡംപൊട്ടന്റ് വീണ്ടെടുക്കൽ വർക്ക്‌ഫ്ലോ ആവശ്യമാണ്

**സമയം**: 30–40 മിനിറ്റ്

---

### അഭ്യാസം 3: സർക്യൂട്ട് ബ്രേക്കർ നടപ്പിലാക്കുക ⭐⭐⭐ (ഉന്നതം)

**ലക്ഷ്യം**: പരാജയപ്പെടുന്ന ഏജന്റുകളിലേക്കുള്ള അഭ്യർത്ഥനകൾ നിർത്തി തുടർച്ചയായ പരാജയങ്ങൾ തടയുക.

**ഘട്ടങ്ങൾ**:

1. **സർക്യൂട്ട് ബ്രേക്കർ ക്ലാസ് സൃഷ്ടിക്കുക:**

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

2. **ഏജന്റ് കോളുകളിൽ പ്രയോഗിക്കുക:**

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

ഈ സർക്യൂട്ട് സംരക്ഷിക്കുന്നത് **അയയ്ക്കൽ പ്രവർത്തനത്തെയാണ്**, റിമോട്ട് വർക്കർ പൂർത്തിയാക്കുന്നതിനെ അല്ല: ഒരു സന്ദേശം വിജയകരമായി ക്യൂവിൽ ചേർത്തുവെന്നത് ഒരു ഏജന്റ് സജീവമാണെന്ന് അർത്ഥമാക്കുന്നില്ല. `send_message` നിങ്ങളുടെ ആപ്ലിക്കേഷന്റെ അയയ്ക്കൽ ഫംഗ്ഷനാണ്. എക്സിക്യൂഷൻ സർക്യൂട്ടുകൾക്കായി, നിരീക്ഷിച്ച ടാസ്‌ക് പരാജയങ്ങൾ/ടൈംഔട്ടുകൾ ഒരു സ്ഥിരതയുള്ള കോർഡിനേറ്ററിലേക്ക് കൈമാറുക. ഈ ഇൻ-മെമ്മറി ക്ലാസ് ഒരൊറ്റ മെഷീനിലെ പ്രദർശനം മാത്രമാണ്; വിതരണം ചെയ്ത സർക്യൂട്ട് ബ്രേക്കർ അല്ല.

3. **സർക്യൂട്ട് ബ്രേക്കർ പ്രാദേശികമായി പരീക്ഷിക്കുക:**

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

**✅ വിജയ മാനദണ്ഡങ്ങൾ:**
- ✅ 5 പരാജയങ്ങൾക്കുശേഷം സർക്യൂട്ട് തുറക്കുന്നു (അഭ്യർത്ഥനകൾ നിരസിക്കുന്നു)
- ✅ 60 സെക്കൻഡിനുശേഷം സർക്യൂട്ട് ഹാഫ്-ഓപ്പൺ ആകുന്നു (വീണ്ടെടുക്കൽ പരിശോധിക്കുന്നു)
- ✅ മറ്റ് ഏജന്റുകൾ സാധാരണപോലെ പ്രവർത്തിക്കുന്നത് തുടരുന്നു
- ✅ ഏജന്റ് വീണ്ടെടുക്കുമ്പോൾ സർക്യൂട്ട് സ്വയമേവ അടയുന്നു

**സമയം**: 40-50 മിനിറ്റ്

---

## നിരീക്ഷണവും ഡീബഗ്ഗിംഗും

### Application Insights ഉപയോഗിച്ചുള്ള വിതരണം ചെയ്ത ട്രേസിംഗ്

**ഫയൽ: `src/shared/tracing.py`**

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

### Application Insights ക്വെറികൾ

**മൾട്ടി-ഏജന്റ് വർക്ക്‌ഫ്ലോകൾ ട്രാക്ക് ചെയ്യുക:**

```kusto
// Trace complete workflow for a task
traces
| where customDimensions.task_id == "a1b2c3d4-..."
| project timestamp, message, customDimensions.agent, customDimensions.operation
| order by timestamp asc
```

**ഏജന്റുകളുടെ പ്രകടന താരതമ്യം:**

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

**പരാജയ വിശകലനം:**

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

## ചെലവ് വിശകലനം

### മൾട്ടി-ഏജന്റ് സിസ്റ്റത്തിന്റെ ചെലവുകൾ (പ്രതിമാസ കണക്കുകൾ)

ആസൂത്രണത്തിനായുള്ള ഏകദേശ കണക്കുകൾ മാത്രമാണിവ; ഉദ്ധരണികളല്ല: താഴെയുള്ള മൊത്തം **$240-565/മാസം**. നിലവിലെ പ്രാദേശിക നിരക്കുകൾ, സജീവമായ/നിഷ്‌ക്രിയ റെപ്ലിക്ക മണിക്കൂറുകൾ, ഇൻപുട്ട്/ഔട്ട്പുട്ട് ടോക്കണുകളുടെ മിശ്രണം, സംഭരണം, ടെലിമെട്രി എന്നിവ പരിശോധിക്കുക. സർവർലെസിന് പ്രൊവിഷൻ ചെയ്ത ത്രൂപുട്ടിന് കുറഞ്ഞ പരിധിയില്ലെങ്കിലും അഭ്യർത്ഥനകൾക്കും സംഭരണത്തിനും നിരക്ക് ഈടാക്കും.

| ഘടകം | കോൺഫിഗറേഷൻ | ചെലവ് |
|-----------|--------------|------|
| **ഓർക്കസ്ട്രേറ്റർ** | 1 Container App (1 vCPU, 2GB) | $30-50 |
| **4 ഏജന്റുകൾ** | 4 Container Apps (ഓരോന്നിനും 0.5 vCPU, 1GB) | $60-120 |
| **Service Bus** | Standard ടയർ, 10M സന്ദേശങ്ങൾ | $10-20 |
| **Cosmos DB** | Serverless, 5GB സംഭരണം, 1M RUs | $25-50 |
| **Blob Storage** | 10GB സംഭരണം, 100K പ്രവർത്തനങ്ങൾ | $5-10 |
| **Application Insights** | 5GB ഇൻജഷൻ | $10-15 |
| **Microsoft Foundry Models** | gpt-4.1, 10M ടോക്കണുകൾ | $100-300 |
| **ആകെ** | | **$240-565/മാസം** |

### ചെലവ് കുറയ്ക്കാനുള്ള തന്ത്രങ്ങൾ

1. **സാധ്യമാകുന്നിടത്ത് സർവർലെസ് ഉപയോഗിക്കുക:**
   ```bicep
   // Cosmos DB serverless (no minimum cost)
   properties: {
     databaseAccountOfferType: 'Standard'
     capabilities: [{ name: 'EnableServerless' }]
   }
   ```

2. **നിഷ്‌ക്രിയമായിരിക്കുമ്പോൾ ഏജന്റുകളുടെ എണ്ണം പൂജ്യമായി കുറയ്ക്കുക:**
   ```bicep
   scale: {
     minReplicas: 0  // Requires a Service Bus/KEDA scale rule to wake workers
     maxReplicas: 10
   }
   ```

3. **Service Bus-നായി ബാച്ചിംഗ് ഉപയോഗിക്കുക:**
   ```python
   # Send messages in batches (cheaper)
   sender.send_messages([message1, message2, message3])
   ```

4. **പതിവായി ഉപയോഗിക്കുന്ന ഫലങ്ങൾ കാഷെ ചെയ്യുക:**
   ```python
   # Use Azure Cache for Redis
   if cache.exists(query_hash):
       return cache.get(query_hash)
   ```

---

## മികച്ച രീതികൾ

### ✅ ചെയ്യേണ്ടത്:

1. **ഐഡംപൊട്ടന്റ് പ്രവർത്തനങ്ങൾ ഉപയോഗിക്കുക**
   ```python
   # Pseudocode: implement a durable, atomic per-step deduplication claim.
   def process_task(task_id):
       raise NotImplementedError("Claim (task_id, step) atomically, execute, persist outcome")
   ```

2. **സമഗ്രമായ ലോഗിംഗ് നടപ്പിലാക്കുക**
   ```python
   logger.info(f"Agent: {agent_name}, Task: {task_id}, Action: {action}")
   ```

3. **കോറിലേഷൻ ID-കൾ ഉപയോഗിക്കുക**
   ```python
   # Pass task_id through entire workflow
   message_data = {
       'task_id': task_id,  # Correlation ID
       'timestamp': datetime.utcnow().isoformat()
   }
   ```

4. **സന്ദേശത്തിന്റെ TTL സജ്ജമാക്കുക (ജീവിതകാലം)**
   ```bicep
   properties: {
     defaultMessageTimeToLive: 'PT1H'  // 1 hour max
   }
   ```

5. **ഡെഡ്-ലെറ്റർ ക്യൂകൾ നിരീക്ഷിക്കുക**
   ```python
   # Regular monitoring of failed messages
   monitor_dead_letters()
   ```

### ❌ ചെയ്യരുതാത്തത്:

1. **വൃത്താകൃതിയിലുള്ള ഡിപെൻഡൻസികൾ സൃഷ്ടിക്കരുത്**
   ```python
   # ❌ BAD: Agent A → Agent B → Agent A (infinite loop)
   # ✅ GOOD: Define clear directed acyclic graph (DAG)
   ```

2. **ഏജന്റ് ത്രെഡുകൾ തടയരുത്**
   ```python
   # ❌ BAD: Synchronous wait
   while not task_complete:
       time.sleep(1)
   
   # ✅ GOOD: Use message queue callbacks
   ```

3. **ഭാഗിക പരാജയങ്ങൾ അവഗണിക്കരുത്**
   ```python
   # ❌ BAD: Fail entire workflow if one agent fails
   # ✅ GOOD: Return partial results with error indicators
   ```

4. **പരിധിയില്ലാത്ത റിട്രൈകൾ ഉപയോഗിക്കരുത്**
   ```python
   # ❌ BAD: retry forever
   # ✅ GOOD: max_retries = 3, then dead letter
   ```

---

## പ്രശ്നപരിഹാര മാർഗ്ഗദർശി

### പ്രശ്നം: ക്യൂവിൽ സന്ദേശങ്ങൾ കുടുങ്ങിയിരിക്കുന്നു

**ലക്ഷണങ്ങൾ:**
- ക്യൂവിൽ സന്ദേശങ്ങൾ കുമിഞ്ഞുകൂടുന്നു
- ഏജന്റുകൾ പ്രോസസ്സ് ചെയ്യുന്നില്ല
- ടാസ്‌കിന്റെ നില "pending" എന്നതിൽ കുടുങ്ങിയിരിക്കുന്നു

**നിർണയം:**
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

**പരിഹാരങ്ങൾ:**

1. **ഏജന്റ് റെപ്ലിക്കകളുടെ എണ്ണം വർധിപ്പിക്കുക:**
   ```bash
   az containerapp update \
     --resource-group "$RG_NAME" \
     --name research-agent \
     --min-replicas 3 \
     --max-replicas 10
   ```

2. **ഡെഡ്-ലെറ്റർ ക്യൂ പരിശോധിക്കുക:**
   ```bash
   az servicebus queue show \
     --resource-group "$RG_NAME" \
     --namespace-name mybus \
     --name research-tasks \
     --query "countDetails.deadLetterMessageCount"
   ```

---

### പ്രശ്നം: ടാസ്‌ക് ടൈംഔട്ട്/ഒരിക്കലും പൂർത്തിയാകുന്നില്ല

**ലക്ഷണങ്ങൾ:**
- ടാസ്‌കിന്റെ നില "in_progress"
- ചില ഏജന്റുകൾ പൂർത്തിയാക്കുന്നു, മറ്റുള്ളവർ പൂർത്തിയാക്കുന്നില്ല
- പിശക് സന്ദേശങ്ങളൊന്നുമില്ല

**നിർണയം:**
```bash
# Check task state
curl $ORCHESTRATOR_URL/task/$TASK_ID

# Check Application Insights
# Run query: traces | where customDimensions.task_id == "..."
```

**പരിഹാരങ്ങൾ:**

1. **അഗ്രിഗേറ്ററിൽ ടൈംഔട്ട് നടപ്പിലാക്കുക (പരിശീലനം 1)**

2. **Azure Monitor ഉപയോഗിച്ച് ഏജന്റ് പരാജയങ്ങൾ പരിശോധിക്കുക:**
   ```bash
   # View logs via azd monitor
   azd monitor --logs
   
   # Or use Azure CLI to check specific container app logs
   az containerapp logs show --name <agent-name> --resource-group $RG_NAME --follow | grep "ERROR\|FAIL"
   ```

3. **എല്ലാ ഏജന്റുകളും പ്രവർത്തിക്കുന്നുണ്ടെന്ന് ഉറപ്പാക്കുക:**
   ```bash
   az containerapp list \
     --resource-group rg-agents \
     --query "[].{name:name, status:properties.runningStatus}"
   ```

---

## കൂടുതൽ അറിയുക

### ഔദ്യോഗിക ഡോക്യുമെന്റേഷൻ
- [Azure Service Bus](https://learn.microsoft.com/azure/service-bus-messaging/service-bus-messaging-overview)
- [Cosmos DB](https://learn.microsoft.com/azure/cosmos-db/introduction)
- [Container Apps DAPR](https://learn.microsoft.com/azure/container-apps/dapr-overview)
- [AI ഏജന്റ് ഓർക്കസ്ട്രേഷൻ മാതൃകകൾ](https://learn.microsoft.com/azure/architecture/ai-ml/guide/ai-agent-design-patterns)

### ഈ കോഴ്‌സിലെ അടുത്ത ഘട്ടങ്ങൾ
- ← മുമ്പത്തേത്: [ശേഷി ആസൂത്രണം](capacity-planning.md)
- → അടുത്തത്: [SKU തിരഞ്ഞെടുക്കൽ](sku-selection.md)
- 🏠 [കോഴ്‌സ് ഹോം](../../README.md)

### ബന്ധപ്പെട്ട ഉദാഹരണങ്ങൾ
- [മൈക്രോസർവീസുകളുടെ ഉദാഹരണം](../../../../examples/microservices) - സർവീസ് ആശയവിനിമയ മാതൃകകൾ
- [Microsoft Foundry Models-ന്റെ ഉദാഹരണം](../../../../examples/azure-openai-chat) - AI ഇന്റഗ്രേഷൻ

---

## സംഗ്രഹം

**നിങ്ങൾ പഠിച്ചത്:**
- ✅ അഞ്ച് കോർഡിനേഷൻ മാതൃകകൾ (ക്രമാനുസൃതം, സമാന്തരം, ഹൈറാർക്കിക്കൽ, ഇവന്റ്-ഡ്രിവൻ, കൺസെൻസസ്)
- ✅ Azure-ലെ മൾട്ടി-ഏജന്റ് ആർക്കിടെക്ചർ (Service Bus, Cosmos DB, Container Apps)
- ✅ വിതരണം ചെയ്ത ഏജന്റുകൾക്കിടയിലെ സ്റ്റേറ്റ് മാനേജ്മെന്റ്
- ✅ ടൈംഔട്ട് കൈകാര്യം ചെയ്യൽ, റിട്രൈകൾ, സർക്യൂട്ട് ബ്രേക്കറുകൾ
- ✅ വിതരണം ചെയ്ത സിസ്റ്റങ്ങളുടെ നിരീക്ഷണവും ഡീബഗ്ഗിംഗും
- ✅ ചെലവ് കുറയ്ക്കാനുള്ള തന്ത്രങ്ങൾ

**പ്രധാന കാര്യങ്ങൾ:**
1. **ശരിയായ മാതൃക തിരഞ്ഞെടുക്കുക** - ക്രമമുള്ള വർക്ക്‌ഫ്ലോകൾക്ക് ക്രമാനുസൃതം, വേഗതയ്ക്ക് സമാന്തരം, വഴക്കത്തിന് ഇവന്റ്-ഡ്രിവൻ
2. **സ്റ്റേറ്റ് സൂക്ഷ്മമായി കൈകാര്യം ചെയ്യുക** - പങ്കിട്ട സ്റ്റേറ്റിനായി Cosmos DB അല്ലെങ്കിൽ സമാന സംവിധാനം ഉപയോഗിക്കുക
3. **പരാജയങ്ങൾ ഫലപ്രദമായി കൈകാര്യം ചെയ്യുക** - ടൈംഔട്ടുകൾ, റിട്രൈകൾ, സർക്യൂട്ട് ബ്രേക്കറുകൾ, ഡെഡ്-ലെറ്റർ ക്യൂകൾ
4. **എല്ലാം നിരീക്ഷിക്കുക** - ഡീബഗ്ഗിംഗിന് വിതരണം ചെയ്ത ട്രേസിംഗ് അത്യാവശ്യമാണ്
5. **ചെലവുകൾ ഒപ്റ്റിമൈസ് ചെയ്യുക** - പൂജ്യത്തിലേക്ക് സ്കെയിൽ ചെയ്യുക, സർവർലെസ് ഉപയോഗിക്കുക, കാഷിംഗ് നടപ്പിലാക്കുക

**അടുത്ത ഘട്ടങ്ങൾ:**
1. പ്രായോഗിക പരിശീലനങ്ങൾ പൂർത്തിയാക്കുക
2. നിങ്ങളുടെ ഉപയോഗ സാഹചര്യത്തിനായി ഒരു മൾട്ടി-ഏജന്റ് സിസ്റ്റം നിർമ്മിക്കുക
3. പഠിക്കുക [SKU തിരഞ്ഞെടുക്കൽ](sku-selection.md) പ്രകടനവും ചെലവും ഒപ്റ്റിമൈസ് ചെയ്യാൻ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->