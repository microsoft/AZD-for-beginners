# Kapittel 4: Infrastruktur som kode og distribusjon

**📚 Kurs**: [AZD For Beginners](../../README.md) | **⏱️ Varighet**: 2–3 timers lesing; sett av ekstra tid til distribusjonsøvelser | **⭐ Kompleksitet**: Middels

---

## Oversikt

Dette kapittelet tar for seg infrastruktur som kode (IaC) -mønstre med Bicep-maler, klargjøring av ressurser og distribusjonsstrategier ved hjelp av Azure Developer CLI.

> **Gjennomgangens omfang:** Kommandoene i kapittelet ble gjennomgått mot `azd 1.37.2` i november.
> Den separate [valideringen av eksemplene i desember](../../examples/VALIDATION.md) bruker
> `azd 1.40.2` og omfatter utvalgte direkte Azure-kontroller, ikke alle leksjonsfragmentene.

## Læringsmål

Når du har fullført dette kapittelet, vil du kunne:
- Forstå strukturen og syntaksen i Bicep-maler
- Klargjøre Azure-ressurser med `azd provision`
- Distribuere applikasjoner med `azd deploy`
- Implementere blågrønne distribusjonsstrategier og rullerende distribusjonsstrategier

---

## 📚 Leksjoner

| # | Leksjon | Beskrivelse | Tid |
|---|--------|-------------|------|
| 1 | [Klargjøring av ressurser](provisioning.md) | Administrasjon av Azure-ressurser med AZD | 45 min |
| 2 | [Distribusjonsveiledning](deployment-guide.md) | Strategier for applikasjonsdistribusjon | 45 min |
| 3 | [Skrive din egen mal](custom-templates.md) | Bygg og publiser gjenbrukbare azd-maler | 30 min |

---

## 🚀 Hurtigstart

Fra rotmappen i repositoriet bruker du det vedlikeholdte Flask-eksempelet med Docker kjørende.
Forhåndsvis først, og klargjør og distribuer deretter bare i læringsmiljøet du har valgt.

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

Alternativt `azd up` kombinerer klargjøring og distribusjon; ikke kjør den som et
ekstra obligatorisk trinn. Etter verifisering bør du gjennomgå `azd down` og bekrefte
fjerningen av ressursene i det valgte miljøet.

---

## 📁 AZD-prosjektstruktur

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

## 🔧 Viktige kommandoer

| Kommando | Beskrivelse |
|---------|-------------|
| `azd init` | Initialiser prosjektet |
| `azd provision` | Opprett Azure-ressurser |
| `azd deploy` | Distribuer applikasjonskode |
| `azd up` | klargjøring + distribusjon |
| `azd down` | Gjennomgå og slett de administrerte ressursene i det valgte miljøet |

---

## 🔗 Navigasjon

| Retning | Kapittel |
|-----------|---------|
| **Forrige** | [Kapittel 3: Konfigurasjon](../chapter-03-configuration/README.md) |
| **Neste** | [Kapittel 5: Løsninger med flere agenter](../chapter-05-multi-agent/README.md) |

---

## 📖 Relaterte ressurser

- [Kontroller før distribusjon](../chapter-06-pre-deployment/README.md)
- [Eksempler på Container Apps](../../examples/container-app/README.md)
- [Eksempel på databaseapp](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->