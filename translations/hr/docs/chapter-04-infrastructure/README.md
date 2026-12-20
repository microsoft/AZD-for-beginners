# Poglavlje 4: Infrastruktura kao kod i implementacija

**📚 Tečaj**: [AZD za početnike](../../README.md) | **⏱️ Trajanje**: 2–3 sata čitanja; odvojite dodatno vrijeme za vježbe implementacije | **⭐ Složenost**: Srednja

---

## Pregled

Ovo poglavlje obuhvaća obrasce infrastrukture kao koda (IaC) s predlošcima Bicep, dodjelom resursa i strategijama implementacije pomoću alata Azure Developer CLI.

> **Opseg pregleda:** Naredbe u poglavlju provjerene su prema `azd 1.37.2` u studenome.
> Zasebna [provjera primjera iz prosinca](../../examples/VALIDATION.md) koristi
> `azd 1.40.2` i uključuje odabrane provjere Azurea uživo, a ne svaki fragment lekcije.

## Ciljevi učenja

Po završetku ovog poglavlja moći ćete:
- Razumjeti strukturu i sintaksu predložaka Bicep
- Dodjeljivati Azure resurse pomoću alata `azd provision`
- Implementirati aplikacije pomoću alata `azd deploy`
- Implementirati strategije plavo-zelene i postupne implementacije

---

## 📚 Lekcije

| # | Lekcija | Opis | Vrijeme |
|---|--------|-------------|------|
| 1 | [Dodjela resursa](provisioning.md) | Upravljanje Azure resursima pomoću AZD-a | 45 min |
| 2 | [Vodič za implementaciju](deployment-guide.md) | Strategije implementacije aplikacija | 45 min |
| 3 | [Izrada vlastitog predloška](custom-templates.md) | Izradite i objavite predloške azd za ponovnu upotrebu | 30 min |

---

## 🚀 Brzi početak

U korijenskoj mapi repozitorija upotrijebite održavani primjer aplikacije Flask dok je Docker pokrenut.
Najprije pregledajte, a zatim dodijelite resurse i implementirajte samo u odabranom okruženju za učenje.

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

Umjesto toga, `azd up` objedinjuje dodjelu resursa i implementaciju; nemojte ga pokretati kao
dodatni obavezni korak. Nakon provjere pregledajte `azd down` i potvrdite
uklanjanje resursa odabranog okruženja.

---

## 📁 Struktura projekta AZD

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

## 🔧 Osnovne naredbe

| Naredba | Opis |
|---------|-------------|
| `azd init` | Inicijaliziraj projekt |
| `azd provision` | Stvori Azure resurse |
| `azd deploy` | Implementiraj kod aplikacije |
| `azd up` | dodjela resursa + implementacija |
| `azd down` | Pregledajte i izbrišite upravljane resurse odabranog okruženja |

---

## 🔗 Navigacija

| Smjer | Poglavlje |
|-----------|---------|
| **Prethodno** | [Poglavlje 3: Konfiguracija](../chapter-03-configuration/README.md) |
| **Sljedeće** | [Poglavlje 5: Rješenja s više agenata](../chapter-05-multi-agent/README.md) |

---

## 📖 Povezani resursi

- [Provjere prije implementacije](../chapter-06-pre-deployment/README.md)
- [Primjeri aplikacija Container Apps](../../examples/container-app/README.md)
- [Primjer aplikacije s bazom podataka](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->