# 4 skyrius: infrastruktūra kaip kodas ir diegimas

**📚 Kursas**: [AZD For Beginners](../../README.md) | **⏱Trukmė**: 2–3 val. skaitymo; diegimo pratimams skirkite papildomo laiko | **⭐ Sudėtingumas**: Vidutinis

---

## Apžvalga

Šiame skyriuje aptariama infrastruktūra kaip kodas (IaC) šablonų „Bicep“ naudojimo modeliai, išteklių parengimas ir diegimo strategijos naudojant „Azure Developer CLI“.

> **Peržiūros apimtis:** Šio skyriaus komandos buvo patikrintos pagal `azd 1.37.2` lapkritį.
> Atskiras [gruodžio pavyzdžio patvirtinimas](../../examples/VALIDATION.md) naudoja
> `azd 1.40.2` ir apima pasirinktas tiesiogines „Azure“ patikras, bet ne kiekvieną pamokos fragmentą.

## Mokymosi tikslai

Baigę šį skyrių, gebėsite:
- Suprasti „Bicep“ šablonų struktūrą ir sintaksę
- Parengti „Azure“ išteklius naudojant `azd provision`
- Diegti programas naudojant `azd deploy`
- Taikyti mėlynojo ir žaliojo bei laipsniško diegimo strategijas

---

## 📚 Pamokos

| # | Pamoka | Aprašymas | Laikas |
|---|--------|-------------|------|
| 1 | [Išteklių parengimas](provisioning.md) | „Azure“ išteklių valdymas naudojant AZD | 45 min. |
| 2 | [Diegimo vadovas](deployment-guide.md) | Programų diegimo strategijos | 45 min. |
| 3 | [Savo šablono kūrimas](custom-templates.md) | Kurti ir publikuoti pakartotinai naudojamus azd šablonus | 30 min. |

---

## 🚀 Greita pradžia

Iš saugyklos šakninio katalogo naudokite prižiūrimą „Flask“ pavyzdį, kai veikia „Docker“.
Pirmiausia peržiūrėkite, tada parenkite ir įdiekite tik pasirinktoje mokymosi aplinkoje.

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

Arba `azd up` apima parengimą ir diegimą; nevykdykite jo kaip
papildomo privalomo veiksmo. Patikrinę peržiūrėkite `azd down` ir patvirtinkite
pasirinktos aplinkos išteklių pašalinimą.

---

## 📁 AZD projekto struktūra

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

## 🔧 Pagrindinės komandos

| Komanda | Aprašymas |
|---------|-------------|
| `azd init` | Inicijuoti projektą |
| `azd provision` | Kurti „Azure“ išteklius |
| `azd deploy` | Diegti programos kodą |
| `azd up` | parengti + įdiegti |
| `azd down` | Peržiūrėti ir panaikinti pasirinktos aplinkos valdomus išteklius |

---

## 🔗 Navigacija

| Kryptis | Skyrius |
|-----------|---------|
| **Ankstesnis** | [3 skyrius: Konfigūracija](../chapter-03-configuration/README.md) |
| **Kitas** | [5 skyrius: Daugiaveikės agentinės sistemos](../chapter-05-multi-agent/README.md) |

---

## 📖 Susiję ištekliai

- [Patikros prieš diegimą](../chapter-06-pre-deployment/README.md)
- [„Container App“ pavyzdžiai](../../examples/container-app/README.md)
- [Duomenų bazės programos pavyzdys](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->