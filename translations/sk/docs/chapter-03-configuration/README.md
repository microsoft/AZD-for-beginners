# Kapitola 3: Konfigurácia a autentifikácia

**📚 Kurz**: [AZD For Beginners](../../README.md) | **⏱️ Trvanie**: 90 – 150 minút vrátane praktického cvičenia integrácie | **⭐ Zložitosť**: Stredne pokročilá

---

## Prehľad

Táto kapitola sa venuje konfigurácii prostredia, spôsobom autentifikácie a osvedčeným postupom zabezpečenia pri nasadzovaní pomocou Azure Developer CLI.

> **Rozsah kontroly:** Príkazy kapitoly boli skontrolované podľa `azd 1.37.2` v novembri.
> Samostatné [decembrové overenie vzoriek](../../examples/VALIDATION.md) využíva
> `azd 1.40.2` a zahŕňa vybrané živé kontroly Azure, nie každý fragment lekcie.

## Ciele vzdelávania

Po dokončení tejto kapitoly budete vedieť:
- Osvojiť si hierarchiu konfigurácie AZD
- Spravovať viacero prostredí (dev, staging, prod)
- Implementovať zabezpečenú autentifikáciu pomocou spravovaných identít
- Konfigurovať nastavenia špecifické pre prostredie

---

## Lekcie

| # | Lekcia | Popis | Čas |
|---|--------|-------------|------|
| 1 | [Sprievodca konfiguráciou](configuration.md) | Nastavenie a správa prostredia | 30 minút |
| 2 | [Autentifikácia a zabezpečenie](authsecurity.md) | Vzory spravovanej identity a RBAC | 30 minút |

---

## Rýchly štart

Spustite z koreňového adresára **už inicializovanej aplikácie azd**, nie z repozitára kurzu. Ak už tieto názvy prostredí existujú, použite nepoužívané názvy.

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` je ilustračné: ovplyvňuje infraštruktúru iba vtedy, ak ho vaša šablóna výslovne používa. Bežné `azd env set` hodnoty sa ukladajú lokálne v obyčajnom texte; nejde o bezpečné úložisko tajomstiev.

---

## Hierarchia konfigurácie

Udržiavajte oddelené tri rôzne konfiguračné vrstvy: globálne predvoľby (`azd config`), štruktúru projektu (`azure.yaml`), hodnoty pre jednotlivé prostredia (`azd env`). Príznaky prepíšu iba nastavenia, ktoré skutočne podporujú; neexistuje univerzálne prekrytie ľubovoľných premenných prostredia nad `azure.yaml` alebo Bicep.

---

## Osvedčené bezpečnostné postupy

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## Navigácia

| Smer | Kapitola |
|-----------|---------|
| **Predchádzajúca** | [Kapitola 2: Vývoj s AI](../chapter-02-ai-development/README.md) |
| **Nasledujúca** | [Kapitola 4: Infraštruktúra](../chapter-04-infrastructure/README.md) |

---

## Súvisiace zdroje

- [Kontroly pred nasadením](../chapter-06-pre-deployment/README.md)
- [Riešenie problémov](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->