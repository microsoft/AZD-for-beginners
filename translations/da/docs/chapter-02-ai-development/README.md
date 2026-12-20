# Kapitel 2: AI-først-udvikling

**📚 Kursus**: [AZD for begyndere](../../README.md) | **⏱️ Varighed**: 4-5 timer inklusive workshoppen | **⭐ Kompleksitet**: Mellemniveau

---

## Oversigt

Dette kapitel fokuserer på udrulning af AI-drevne applikationer ved hjælp af Azure Developer CLI og Microsoft Foundry-tjenester. Fra enkle AI-chatapps til intelligente agenter med værktøjer.

> **Foundry GA-opdatering (2026-11-09):** Den `microsoft.foundry` 1.0-pakke er [generelt tilgængelig](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Brug `azd >= 1.37.0`; evalueringer kræver fortsat en separat installation. Den [gennemgang af hostede agenter](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) omfatter test med Agent Inspector lokalt og ekstern udrulning af kode. Dette er en dokumentationsgennemgang, ikke en validering af en aktiv udrulning; valgfrie preview-funktioner beholder deres egen status.

> **Eksempel på dokumentation (2026-12-10):** Den [valideringsregistrering for azd 1.40.2](../../examples/VALIDATION.md)
> omfatter lokal, adgangskodefri inferens med chat-CLI'en. Det validerer ikke
> gennemgangen af hostede agenter, evalueringer eller komplette eksterne RAG/agentapplikationer.

## Læringsmål

Når du har gennemført dette kapitel, kan du:
- Udrulle AI-applikationer ved hjælp af AZD-skabeloner, der er klar til brug
- Forstå integrationen mellem Microsoft Foundry og AZD
- Installere GA-pakken og teste en hostet agent lokalt, før dens kildekode udrulles til Foundry
- Gennemgå `azure.yaml`, evalueringsressourcer og oprydning for nye kontra genbrugte projekter
- Konfigurere og tilpasse AI-agenter med værktøjer
- Udrulle RAG- ((generering med hentning af supplerende indhold)) applikationer

---

## 📚 Lektioner

| # | Lektion | Beskrivelse | Tid |
|---|--------|-------------|------|
| 1 | [Microsoft Foundry-integration](microsoft-foundry-integration.md) | GA-pakke, arbejdsgang fra lokal udvikling til skyen for hostede agenter samt evalueringer | 60 min. |
| 2 | [Guide til AI-agenter](agents.md) | Udrul intelligente agenter med værktøjer | 45 min. |
| 3 | [Udrulning af AI-modeller](ai-model-deployment.md) | Udrul og konfigurer AI-modeller | 30 min. |
| 4 | [Praktisk AI-workshop](ai-workshop-lab.md) | Praktisk øvelse: Udforsk en skabelon, og planlæg konverteringen | 2-3 timer |

---

## 🚀 Hurtig start

Vælg én mulighed i en ny, tom mappe. Den efterfølgende `.` initialiserer den aktuelle mappe; ellers kan AZD oprette en undermappe uden at ændre shellens arbejdsmappe.

For **GA-forløbet til kodeudrulning af hostede agenter**, skal du begynde med den [trinvise vejledning](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Den kræver AZD 1.37.0+, en aktuel version af uv, Python 3.13+, Foundry-tilladelser og modelkvote. De komplette applikationsskabeloner nedenfor er alternativer, ikke forudsætninger for denne gennemgang.

```bash
# Option 1: RAG Chat Application
azd init --template azure-search-openai-demo .
azd up

# Option 2: AI Agents
azd init --template get-started-with-ai-agents .
azd up

# Option 3: Quick Chat App
azd init --template openai-chat-app-quickstart .
azd up
```

---

## 🤖 Udvalgte AI-skabeloner

| Skabelon | Beskrivelse | Tjenester |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG-chat med kildehenvisninger | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | AI-agent med værktøjer | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Grundlæggende AI-chat | OpenAI + Container Apps |

---

## 💰 Omkostninger

Dette er vejledende intervaller, ikke tilbud eller øvre grænser; trafik fra modeller, Search-/beregnings-SKU'er, region og valgfrie funktioner kan medføre højere omkostninger. Gennemgå den aktuelle prisvejledning for det valgte eksempel, før du klargør ressourcer.

| Miljø | Anslåede månedlige omkostninger |
|-------------|----------------------|
| Udvikling | $80-150 |
| Iscenesættelse | $150-300 |
| Produktion | $300-3,500+ |

**Oprydning:** Gennemgå `azd down` før du bekræfter: For et nyoprettet Foundry-projekt slettes ressourcegruppen og alt i den. Hvis du genbruger et Foundry-projekt, efterlades projektet og agentressourcerne; følg [vejledningen til oprydning i gennemgangen](microsoft-foundry-integration.md#7-clean-up-deliberately) for at fjerne uønskede ressourcer separat.

---

## 🔗 Navigation

| Retning | Kapitel |
|-----------|---------|
| **Forrige** | [Kapitel 1: Grundlag](../chapter-01-foundation/README.md) |
| **Næste** | [Kapitel 3: Konfiguration](../chapter-03-configuration/README.md) |
| **Gå til** | [Kapitel 8: Produktionsmønstre](../chapter-08-production/README.md) |

---

## 📖 Relaterede ressourcer

- [Fejlfinding af AI](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [AI-praksis til produktion](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->