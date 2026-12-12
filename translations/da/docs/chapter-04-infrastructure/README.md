# Kapitel 4: Infrastruktur som kode og udrulning

**📚 Kursus**: [AZD For Beginners](../../README.md) | **⏱️ Varighed**: 2-3 timers læsning; afsæt ekstra tid til udrulningsøvelser | **⭐ Sværhedsgrad**: Mellemniveau

---

## Oversigt

Dette kapitel dækker mønstre for infrastruktur som kode (IaC) med Bicep-skabeloner, klargøring af ressourcer og udrulningsstrategier ved hjælp af Azure Developer CLI.

> **Gennemgangens omfang:** Kapitlets kommandoer blev gennemgået i forhold til `azd 1.37.2` i november.
> Den separate [validering af decembereksemplet](../../examples/VALIDATION.md) bruger
> `azd 1.40.2` og omfatter udvalgte livekontroller i Azure, ikke alle lektionsfragmenter.

## Læringsmål

Når du har gennemført dette kapitel, kan du:
- Forstå Bicep-skabeloners struktur og syntaks
- Klargøre Azure-ressourcer med `azd provision`
- Udrulle applikationer med `azd deploy`
- Implementere blå-grønne udrulningsstrategier og udrulningsstrategier med løbende opdateringer

---

## 📚 Lektioner

| # | Lektion | Beskrivelse | Tid |
|---|--------|-------------|------|
| 1 | [Klargøring af ressourcer](provisioning.md) | Administration af Azure-ressourcer med AZD | 45 min. |
| 2 | [Udrulningsvejledning](deployment-guide.md) | Strategier for applikationsudrulning | 45 min. |
| 3 | [Opret din egen skabelon](custom-templates.md) | Opret og udgiv genbrugelige azd-skabeloner | 30 min. |

---

## 🚀 Hurtig start

Brug den vedligeholdte Flask-eksempelapp fra arkivets rodmappe, mens Docker kører.
Lav først en forhåndsvisning, og klargør og udrul derefter kun i det læringsmiljø, du har valgt.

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

Alternativt `azd up` kombinerer klargøring og udrulning; kør den ikke som
et yderligere påkrævet trin. Efter bekræftelsen skal du gennemgå `azd down` og bekræfte
fjernelsen af ressourcerne i det valgte miljø.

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

## 🔧 Vigtige kommandoer

| Kommando | Beskrivelse |
|---------|-------------|
| `azd init` | Initialiser projekt |
| `azd provision` | Opret Azure-ressourcer |
| `azd deploy` | Udrul applikationskode |
| `azd up` | klargøring + udrulning |
| `azd down` | Gennemgå og slet de administrerede ressourcer i det valgte miljø |

---

## 🔗 Navigation

| Retning | Kapitel |
|-----------|---------|
| **Forrige** | [Kapitel 3: Konfiguration](../chapter-03-configuration/README.md) |
| **Næste** | [Kapitel 5: Multi-agentløsninger](../chapter-05-multi-agent/README.md) |

---

## 📖 Relaterede ressourcer

- [Kontroller før udrulning](../chapter-06-pre-deployment/README.md)
- [Eksempler på Container Apps](../../examples/container-app/README.md)
- [Eksempel på databaseapp](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->