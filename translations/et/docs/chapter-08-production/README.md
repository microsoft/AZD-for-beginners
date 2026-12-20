# Peatükk 8: Tootmis- ja ettevõttemustrid

**📚 Kursus**: [AZD For Beginners](../../README.md) | **⏱Kestus**: 2–3 tundi | **⭐ Keerukus**: Edasijõudnud

---

## Ülevaade

Selles peatükis käsitletakse ettevõttekeskkonnaks valmis juurutusmustreid, turbe tugevdamist, seiret ja tootmiskeskkonna tehisintellekti töökoormuste kulude optimeerimist.

See on arhitektuuriline viitematerjal, mitte täielik juurutatav tootmismall. Näidetest on välja jäetud integratsiooni üksikasjad, mille peate oma rakenduses lisama ja testima; kontroll-loendi lugemine ei tõenda tootmiskeskkonna valmisolekut.

> **Foundry üldkättesaadavuse uuendus (2026-11-09):** Kasutage `azd >= 1.37.0` ja üldkättesaadavat `microsoft.foundry` 1.0 komplekti Foundry töövoo jaoks; hindamised installitakse eraldi. Vaadake [väljalaske ulatust ja migratsiooni](production-ai-practices.md#recent-release-changes-and-fixes) ning [autenditud konveieri näidet](production-ai-practices.md#cicd-pipeline-configuration). See on dokumentatsiooni ülevaatus, mitte juurutuse reaalajas valideerimine ega kõigi valikuliste eelvaatefunktsioonide üldkättesaadavuse kinnitus.

> **Näidistõendid (2026-12-10):** Vaadake [azd 1.40.2 valideerimiskirjet](../../examples/VALIDATION.md)
> konkreetsete rakenduse reaalajas kontrollide ja allesjäänud puudujääkide kohta. Need kontrollid ei
> tõenda tootmiskeskkonna valmisolekut, vastupidavust ega siin kirjeldatud mustrite juurutamist.

## Õpieesmärgid

Selle peatüki läbimise järel oskate:
- Juurutada mitme piirkonna vastupidavaid rakendusi
- Rakendada ettevõtte turbemustreid
- Seadistada põhjalikku seiret
- Optimeerida kulusid suures mahus
- Seadistada AZD-ga CI/CD-konveiereid

---

## 📚 Õppetunnid

| # | Õppetund | Kirjeldus | Aeg |
|---|--------|-------------|------|
| 1 | [Tehisintellekti tootmistavad](production-ai-practices.md) | Ettevõtte juurutusmustrid | 90 min |

---

## 🚀 Tootmiskeskkonna kontroll-loend

- [ ] Mitme piirkonna juurutus vastupidavuse tagamiseks
- [ ] Hallatav identiteet autentimiseks (võtmeid pole vaja)
- [ ] Application Insights seireks
- [ ] Kulueelarved ja teavitused on seadistatud
- [ ] Turbe skannimine on lubatud
- [ ] CI/CD-konveieri integreerimine
- [ ] Taastamisplaan katastroofi puhuks

---

## 🏗️ Arhitektuurimustrid

### Muster 1: tehisintellekt mikroteenustena

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### Muster 2: sündmustepõhine tehisintellekt

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Turbe parimad tavad

```bicep
// Illustrative properties from different resources, NOT a standalone Bicep file.
// Attach identity to the application host:
identity: {
  type: 'SystemAssigned'
}

// AI account properties (also require private endpoints, DNS and app connectivity):
properties: {
  publicNetworkAccess: 'Disabled'
  networkAcls: {
    defaultAction: 'Deny'
  }
}
```

---

## 💰 Kulude optimeerimine

| Strateegia | Peamine piirang |
|----------|---------|
| Nullini skaleerimine (Container Apps) | Vajab sobivat päästikut; teised teenused tekitavad endiselt kulusid |
| Kasutage arenduseks tarbimistasemeid | Võrrelge valitud teenuste hindu ja töökoormust |
| Ajastatud skaleerimine | Skaleerimine toetatud taristu kaudu/automatiseerimine |
| Reserveeringud/eelnevalt eraldatud võimsus | Ainult toetuse korral; siduvad lepingud võivad suurendada jõudeoleku kulusid |

Kasutage [täielikku eelarveressursi mustrit](production-ai-practices.md#2-cost-monitoring-and-budgets) koos kehtiva alguskuupäeva, arveldusulatuse, saajate ja õigustega. Eelarve saadab teavitusi, kuid ei piira kulutusi. Sääst sõltub mõõdetud ressursikasutusest ja kindlaid protsendimäärasid ei saa garanteerida.

---

## 📊 Seire seadistamine

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Navigeerimine

| Suund | Peatükk |
|-----------|---------|
| **Eelmine** | [Peatükk 7: Tõrkeotsing](../chapter-07-troubleshooting/README.md) |
| **Kursus läbitud** | [Kursuse avaleht](../../README.md) |

---

## 📖 Seotud ressursid

- [Tehisintellekti agentide juhend](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Mitme agendiga lahendused](../chapter-05-multi-agent/README.md)
- [Mikroteenuste näide](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->