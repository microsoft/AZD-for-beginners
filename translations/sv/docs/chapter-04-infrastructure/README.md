# Kapitel 4: Infrastruktur som kod och driftsättning

**📚 Kurs**: [AZD For Beginners](../../README.md) | **⏱️ Varaktighet**: 2–3 timmars läsning; avsätt extra tid för driftsättningsövningar | **⭐ Komplexitet**: Medelsvår

---

## Översikt

Det här kapitlet tar upp infrastruktur som kod (IaC) -mönster med Bicep-mallar, etablering av resurser och driftsättningsstrategier med Azure Developer CLI.

> **Granskningsomfattning:** Kapitlets kommandon granskades mot `azd 1.37.2` i november.
> Den separata [valideringen av exempel i december](../../examples/VALIDATION.md) använder
> `azd 1.40.2` och omfattar utvalda kontroller i Azure i realtid, inte varje lektionsfragment.

## Lärandemål

När du har slutfört det här kapitlet kommer du att kunna:
- Förstå Bicep-mallars struktur och syntax
- Etablera Azure-resurser med `azd provision`
- Distribuera program med `azd deploy`
- Implementera strategier för blue-green-driftsättning och löpande driftsättning

---

## 📚 Lektioner

| # | Lektion | Beskrivning | Tid |
|---|--------|-------------|------|
| 1 | [Etablera resurser](provisioning.md) | Hantera Azure-resurser med AZD | 45 min |
| 2 | [Driftsättningsguide](deployment-guide.md) | Strategier för programdriftsättning | 45 min |
| 3 | [Skapa en egen mall](custom-templates.md) | Skapa och publicera återanvändbara azd-mallar | 30 min |

---

## 🚀 Snabbstart

Från lagringsplatsens rot använder du det underhållna Flask-exemplet med Docker igång.
Förhandsgranska först och etablera och distribuera sedan endast i den inlärningsmiljö du har valt.

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new infrastructure-practice

# Preview what will be created
azd provision --preview

# Provision infrastructure only
azd provision

# Deploy code only
azd deploy

# Verify the application, not just provisioning
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Alternativt `azd up` kombinerar etablering och driftsättning; kör det inte som
ett ytterligare obligatoriskt steg. Granska efter verifieringen `azd down` och bekräfta
borttagningen av resurserna i den valda miljön.

---

## 📁 AZD-projektstruktur

```
my-project/
├── azure.yaml            # ← Project definition
├── infra/                # ← Infrastructure as Code
│   ├── main.bicep        # Entry point
│   ├── main.parameters.json
│   └── modules/          # Reusable components
│       ├── web.bicep
│       └── database.bicep
└── src/                  # Application code
    └── api/
```

---

## 🔧 Viktiga kommandon

| Kommando | Beskrivning |
|---------|-------------|
| `azd init` | Initiera projekt |
| `azd provision` | Skapa Azure-resurser |
| `azd deploy` | Distribuera programkod |
| `azd up` | etablera + distribuera |
| `azd down` | Granska och ta bort de hanterade resurserna i den valda miljön |

---

## 🔗 Navigering

| Riktning | Kapitel |
|-----------|---------|
| **Föregående** | [Kapitel 3: Konfiguration](../chapter-03-configuration/README.md) |
| **Nästa** | [Kapitel 5: Lösningar med flera agenter](../chapter-05-multi-agent/README.md) |

---

## 📖 Relaterade resurser

- [Kontroller före driftsättning](../chapter-06-pre-deployment/README.md)
- [Exempel på Container Apps](../../examples/container-app/README.md)
- [Exempel på databasprogram](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->