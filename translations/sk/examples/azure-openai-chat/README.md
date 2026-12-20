# Bezheslový chat Azure OpenAI

Táto ukážka strednej úrovne vytvorí **vyhradený účet a projekt Microsoft Foundry
a nasadenie modelu**, a potom spustí Pythonové CLI na chatovanie vo vašom počítači. Používa
prihlásenie cez Microsoft Entra a **API Responses v1**. Netreba kľúč API, heslo,
tajomstvo v Key Vault ani hostovanú chatovaciu aplikáciu.

Predvolené nastavenie je `gpt-6.1-sol`verzia `2026-09-29`, `GlobalStandard`, kapacita 10.
Katalóg modelov Azure uvádzal túto verziu ako `GenerallyAvailable` vo východnom regióne USA 2
k 10. decembru 2026. Dostupnosť a kvóty závisia od vášho predplatného. Pred nasadením si pozrite
aktuálny katalóg a [pokyny k životnému cyklu modelu](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
; nevyberajte zastarané ani vyradené verzie.

## Čo sa naučíte

- Zriadiť izolovaný projekt Foundry a model pomocou azd/Bicep.
- Udeľte prihlásenej identite `Cognitive Services OpenAI User` prístup.
- Použiť automatické obnovovanie tokenov bez ukladania prihlasovacích údajov v aplikácii.
- Uchovávať históriu konverzácie lokálne a interpretovať využitie bez vymýšľania nákladov.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Predpoklady

Použite aktuálnu stabilnú verziu [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(overená verzia: **1.40.2**), Azure CLI a Python **3.11+**. Účet, ktorý vykonáva
nasadenie, musí mať povolené vytvárať prostriedky Foundry, nasadenia modelov a
priradenia rolí. Odvodzovanie používa prihlásenú identitu, nielen povolenia na správu prostriedkov
samotné.

```bash
azd auth login
az login
azd version
az version
```

Pre každý nástroj vyberte zamýšľané predplatné. Nekopírujte tokeny ani podrobnosti o účte
do zdrojového kódu, snímok obrazovky, hlásení problémov ani opisov PR.

## Zriadenie a spustenie

V koreňovom adresári úložiska inicializujte prostredie ukážky:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Pred potvrdením skontrolujte zmeny prostriedkov a priradení rolí. Neexistujú žiadne
aplikačné služby v `azure.yaml`; `azd provision` vytvorí infraštruktúru.
Projekt má názov `chat-learning` v novovytvorenom účte.

**Bash:**

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

**PowerShell:**

```powershell
$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT
$env:AZURE_OPENAI_MODEL = azd env get-value AZURE_OPENAI_MODEL
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r src\requirements.txt
python src\chat.py
```

Očakáva sa, že sa zobrazí názov modelu a limit tokenov, po ktorých nasleduje `You:`. Požiadajte o
krátky pozdrav. Úspešná odpoveď obsahuje text a nenulový počet tokenov.
SDK používa `DefaultAzureCredential` a automaticky obnovuje tokeny.
Na účte je vypnuté miestne overovanie pomocou kľúča.

Príkazy: `stats`, `clear`, a `quit`/`exit`. `clear` odstráni históriu konverzácie
ale zachová súčty využitia relácie. Požiadavky nastavujú `store=False`; aplikácia
uchováva svoju históriu iba v pamäti. To nezaručuje nulové zaznamenávanie ani uchovávanie údajov na strane služby: prečítajte si zásady spracovania údajov svojej služby.
Konfigurácia a náklady

## Premenná za behu

| Význam | Povinný koncový bod prostriedku HTTPS bez cesty API |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Názov nasadenia; predvolená hodnota |
| `AZURE_OPENAI_MODEL` | Rozpočet výstupu vrátane uvažovania; predvolená hodnota 4096, rozsah 1–32768 `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Voliteľná sadzba v USD za 1 000 vstupných tokenov |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Voliteľná sadzba v USD za 1 000 výstupných tokenov |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Nastavte |

obe **ceny alebo ani jednu. Bez nich CLI hlási** nie zavádzajúci odhad nulových nákladov. Sadzby sa nikdy neodvodzujú z názvu nasadenia. Konfigurované odhady nezohľadňujú zľavy za vstupné tokeny z vyrovnávacej pamäte, `not configured`,
rozdiely v SKU
regióne, opakovaniach ani daniach; overte si/aktuálne ceny
Ak chcete vybrať iný aktuálny model, zmeňte [a](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

v `openAIModelName`, `openAIModelVersion`,
, skontrolujte životný cyklus v katalógu, `openAICapacity` SKU `infra/main.bicep`kvótu a/znova zriaďte. Premenná modelu za behu vyberá iba existujúce nasadenie./Ukážka zámerne vynecháva teplotu, ktorú nepodporuje každý uvažovací model. Používa
namiesto zastaraného
Overenie a riešenie problémov
Ide o simulované regresné testy, nie o dôkaz cloudového odvodzovania. Živé odvodzovanie overte `max_output_tokens` spustením CLI po zriadení. Kontext otestujte tak, že požiadate model, aby si zapamätal `max_tokens`.

## a potom sa spýtate, ktoré slovo ste zadali. Presné znenie odpovede modelu sa líši.

```bash
python -m unittest discover -s tests -p "test_*.py"
```

skontrolujte tenant, v ktorom ste prihlásení, a
rolu;
`cedar`šírenie nových priradení rolí môže trvať niekoľko minút.

- **403:** skontrolujte koncový bod, názov nasadenia, stav modelu a vybrané prostredie. `Cognitive Services OpenAI User` počkajte a overte regionálnu kvótu. Neúspešné ťahy sa nepridajú do miestnej histórie.
  Neúplná odpoveď
- **404:** zvýšte rozpočet výstupných tokenov alebo skontrolujte filtre obsahu.
- **429:** Dlhá konverzácia
- **použite:** ; ukážka neskracuje kontext.
- **Verejné koncové body sú povolené na účely učenia. Pred vytvorením hostovanej služby pridajte overovanie aplikácie, sieťové:** kontroly, vyhodnocovanie, monitorovanie a trvalé ukladanie. `clear`Tento projekt nenasadzuje agentov, automatické prepnutie pri zlyhaní ani produkčné zabezpečenie.

Vyčistenie
V tomto adresári ukážky pred potvrdením skontrolujte presné prostriedky:
Migrácia

## Staršie revízie vytvárali účet OpenAI s overovaním pomocou kľúča API a Key

Vault. Táto revízia vytvára iný účet bez hesla a inú

```bash
azd down
```

**topológiu projektu.:** Použite
nové prostredie/a potom samostatne skontrolujte a odstráňte všetky staré prostredia;
prírastkové opätovné nasadenie automaticky neodstráni staré tajomstvá **trezora.**, API v1 a overovanie
Register príkladov/Domovská stránka kurzu

[Náklady a konfigurácia](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Zriadiť a spustiť](../README.md) · [Riešenie problémov](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->