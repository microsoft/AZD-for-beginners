# Maloobchodní vícero agentní infrastruktura

**Pokročilý příklad architektury — nefunkční vícero agentní aplikace.**

[Domovská stránka kurzu](../../README.md) ·
[Kapitol 5](../../docs/chapter-05-multi-agent/README.md) ·
[Architektonický plán](../retail-scenario.md)

## Co toto nasazuje

Tento adresář obsahuje ARM šablonu, parametry a nasazovací skript v Bash.
Neexistuje zde **`azure.yaml` ani zdroj maloobchodní aplikace**.

| Prostředek | Skutečný stav po zřízení |
|---|---|
| Primární účet Azure OpenAI | `chat` nasazení používající `gpt-6.1-sol` verzi `2026-09-29`, `GlobalStandard` |
| Sekundární účet OpenAI (volitelný) | `inventory` nasazení, model `gpt-5.4-mini` verzi `2026-03-17`, `GlobalStandard` |
| Účet embeddings (volitelný) | `embedding` nasazení, `text-embedding-3-small` verzi `1`, `GlobalStandard`; bez indexovacího kanálu |
| Účet OpenAI pro hodnocení | `grader` nasazení, model `gpt-6.1-sol` verzi `2026-09-29`, `GlobalStandard`; bez evaluátoru |
| AI Search | Prázdná služba; žádný index ani dokumenty |
| Storage | Prázdné `documents` a `uploads` kontejnery objektů blob |
| Cosmos DB | Bezserverový účet, `chathistory` databáze, `conversations` kontejner rozdělený podle `/userId`, TTL položek 30 dní |
| Container Apps | Router i frontend běží `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` na portu 80 |
| Key Vault (volitelný) | Prázdný trezor s povoleným RBAC; **žádná tajemství ani přiřazení rolí** |
| Application Insights / Log Analytics (volitelné) | Prostředky a shromažďování protokolů prostředí; bez vlastní instrumentace aplikace, upozornění nebo řídicích panelů |
| Document Intelligence | Účet úrovně S0; žádný pracovní postup zpracování dokumentů |

Legacy Bing Search v7 byl ukončen 11. srpna 2025 a **není poskytován**.
Žádná náhradní integrace webového podkladu není implementována.

**Nezařazeno:** zákaznické/inventární agenty, router `/chat` API, uživatelské rozhraní frontendu pro chat,
schéma vyhledávání nebo skripty pro ingestování, Azure Container Registry, privátní koncové body,
spravované identity, přiřazení RBAC, automatické přepnutí, Front Door, red-team
skener, hodnotící CLI, autentifikace nebo CI/CD.

Úspěšná zpráva ARM pouze potvrzuje vytvoření zdrojů. Neosvědčuje
funkčnost aplikace, bezpečnost, dostupnost ani připravenost do produkce.

## Předpoklady a náklady

- Bash (Git Bash/WSL v systému Windows) a
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, k dispozici od verze `python3`, pro/SKU/a kvót
  při předběžné kontrole životního cyklu modelů pouze pro čtení. Používá pouze standardní knihovnu Pythonu.
- Předplatné s oprávněními k vytvoření všech uvedených prostředků.
- Ověřte dostupnost **každého modelu/verze/SKU v každém vybraném regionu** a
  kvótu pro vaše předplatné. Výchozí hodnoty jsou příklady, nikoli záruky.
  Viz [dostupnost modelů](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Zvolte vyhrazenou skupinu prostředků, kterou můžete po testování odstranit.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Výchozí umístění: primární `eastus2`, sekundární `westus3`, embeddingy `francecentral`;
Hodnoticí systém ve výchozím nastavení používá primární oblast, pokud není `graderLocation` zadán.
`--no-multi-region` přeskakuje sekundární a embeddingové účty; nepřeskakuje účet
hodnoticího systému.

Search je účtován, dokud je poskytován, i když je prázdný. Minimální repliky kontejneru,
redundance úložiště, požadavky/uložení Cosmos DB, tokeny modelů, volání Document Intelligence
a ingestování/uložení protokolů mohou zvyšovat náklady. Neexistuje **žádný pevný nebo ověřený
měsíční součet**. Odhadněte přesné SKU v
[Azure kalkulačce cen](https://azure.microsoft.com/pricing/calculator/) a
nastavte rozpočet před nasazením.

### Režimy nasazení

Tyto nastavení jsou velikosti zdrojů, **nikoli certifikace produkce nebo SLA**:

| Režim | Chat / mini / embedding / jednotky kapacity pro hodnotitele | Repliky směrovače | Repliky frontendu | Vyhledávací vrstva | Úložiště |
|---|---|---|---|---|---|
| minimal | 10 / 10 / 20 / 5 | 0–3 | 1–2 | základní, 1 replika | Standard_LRS |
| standard | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standardní, 1 replika | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 repliky | Standard_GRS |

Jednotky kapacity modelu jsou specifické pro model/SKU; nesčítejte je jako univerzální TPM
záruku. Premium neumožňuje zónově redundantní Container Apps: to vyžaduje
další návrh sítě. Základní Vyhledávání podporuje vektorové vyhledávání, s výhradou
limitů služby; není inherentně nekompatibilní s vektory.

`GlobalStandard` zpracování není omezeno na oblast účtu. Pokud máte
požadavky na umístění dat, vyberte podporovanou regionální/SKU datové zóny a aktualizujte
před použitím nasazení i odpovídající předběžné kontroly.

## 🚀 Rychlé nasazení

Nejprve si přečtěte `azuredeploy.json` a `azuredeploy.parameters.json`. Níže uvedené příkazy
**vytvářejí zpoplatněné zdroje Azure**; nejsou to offline kontroly.

Z kořenového adresáře repozitáře:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

Skript používá cesty relativní ke svému vlastnímu adresáři a kontroluje přihlašovací/nástroje/argumenty,
odmítá modely, které nejsou pro SKU daného regionu uvedeny jako obecně dostupné/SKU a kontroluje
celkovou kapacitu modelu vůči dostupné kvótě a v případě potřeby vytvoří skupinu prostředků
pokud neexistuje, ověří nasazení, zajistí jeho zřízení a
zobrazí výstupy, které neobsahují tajné údaje. Žádné `jq`, naplňování dat, získávání tajných údajů ani
nastavení aplikace po nasazení není vyžadováno ani se neprovádí.

Použijte `--subscription "$SUBSCRIPTION_ID"` k výběru předplatného, aniž byste měnili
sdílená výchozí nastavení Azure CLI. Pro kontrolu modelu pouze pro čtení spusťte
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Jeho offline regresní testy spusťte pomocí
`python3 -m unittest discover -s . -p "test_*.py"`.

Výchozí hodnoty příkazového řádku skriptu přepisují odpovídající hodnoty v
souboru parametrů. Upravte soubor parametrů pro nastavení jako sekundární/terciární
regiony; použijte přímé nasazení CLI, pokud potřebujete libovolné přepsání parametrů:

```bash
az group create --name retail-learning-rg --location eastus2
az deployment group create \
  --resource-group retail-learning-rg \
  --name retail-learning \
  --template-file azuredeploy.json \
  --parameters azuredeploy.parameters.json \
  --parameters projectName=retail environmentName=dev \
    deploymentMode=minimal enableMultiRegion=false
```

Poskytování může trvat 15–45 minut nebo déle a může selhat kvůli regionálním kvótám nebo
omezením životního cyklu modelu. Neopakujte slepě: nejdříve si přečtěte neúspěšnou operaci.

## Možnosti konfigurace

| Parametr | Výchozí hodnota v šabloně | Význam |
|---|---|---|
| `projectName` | Povinné (`retail` v souboru parametrů) | 3–10 malých písmen/číslic |
| `location` | Umístění skupiny prostředků | Primární oblast (`eastus2` v souboru parametrů) |
| `secondaryLocation` | `westus3` | Oblast účtu mini modelu |
| `tertiaryLocation` | `francecentral` | Oblast účtu embeddings |
| `graderLocation` | Primární oblast | Oblast účtu nezávislého hodnotitele |
| `environmentName` | `dev` | `dev`, `staging`, nebo `prod`; pouze název, nikoli přepínač zesílení zabezpečení |
| `deploymentMode` | `standard` | SKU/výběr kapacity |
| `enableMultiRegion` | `true` | Přidat sekundární účty a účty embeddings |
| `enableMonitoring` | `true` | Přidat Insights/pracovní prostor a shromažďování protokolů prostředí |
| `enableSecurity` | `true` | Vytvořit pouze prázdný trezor s povoleným RBAC |

Zavádějící parametr `openAiApiVersion` byl odstraněn: verze API datové roviny
nekontroluje verze zdrojů ARM ani verze modelu. Pár názvu/verze modelu
jsou v `variables.modelDeployments`; zkontrolujte je spolu s nasazením SKU.

## Ověření poskytování

Použijte název nasazení z výstupu skriptu nebo `az deployment group list`.
Pro přímé nasazení výše:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Očekáváno: stav nasazení `Succeeded`. V případě selhání zkontrolujte chybu operace
podrobněji. Výstup seznamu zdrojů sám o sobě není spolehlivou kontrolou stavu poskytování.

Otestujte zástupný symbol **root**, nikoli neexistující koncový bod agenta:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Očekáváno: HTTP 200 stránka hello-world, **nikoli odpověď chatu**. HTTP chyba
se nepovažuje za úspěšné ověření.

Chcete-li otestovat všechna čtyři nasazení modelů pomocí **pouze syntetických vstupů** (zpoplatněných),
použijte bezheslový kontrolní nástroj pro smoke testy. Vaše přihlášená identita potřebuje oprávnění k inferenci
jako například **Cognitive Services OpenAI User**, s přiřazením k novým účtům nebo
k jejich vyhrazené skupině. Samotné oprávnění k rovině správy nezajišťuje inferenci
modelu. Šablona vám tuto roli nepřiřazuje.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Spusťte jej z adresáře této ukázky po **víceregionálním** nasazení. Jednoregionální
rychlý start záměrně vynechává inventář a embeddingy, takže
neprojde touto kontrolou čtyř nasazení. Nastavte `SUBSCRIPTION_ID` a `RG` soukromě;
jejich hodnoty ani výstup nasazení necommitujte.

Očekává se: dokončený chat/inventář/kontroly hodnotitele s kladným využitím tokenů a
dva konečné, nenulové vektory embeddingů o 1 536 dimenzích. Kontrola inventáře používá
vymyšlený produkt a ověřuje jeho SKU. Kontrolní mechanismus používá krátkodobé tokeny Entra
uložené v paměti, nikdy nezískává klíče API, odmítá přesměrování a nevypisuje
koncové body, identifikátory prostředků, text modelu ani hodnoty embeddingů.

Požadavky Responses nastavují `store: false`; tím se nevypínají příslušné zásady Azure pro
protokolování služby ani zásady sledování zneužití. Azure přijímá syntetické testovací
požadavky a `GlobalStandard` zpracování může probíhat mimo oblast účtu.
Tokeny uvažování se započítávají do limitu výstupu; neúplná odpověď je
neúspěšnou kontrolou, nikoli úspěšným testem pouze přes HTTP. Jde o rychlé testy nasazení,
nikoli o důkaz implementovaného agenta, integrace inventáře, kanálu načítání informací
ani převzetí služeb při selhání mezi oblastmi.

## 🔧 Po nasazení: další kroky

Toto je **vývojový backlog**, nikoli hotové cvičení:

1. Implementovat autentizované zákaznické/inventární agenty a smlouvu směrovače.
2. Implementovat frontend a ověřit jeho konfiguraci.
3. Vytvořit a naplnit vyhledávací index s dimenzí/profil, který odpovídá vašemu
   embedding modelu, a řešit selhání a aktualizace dokumentů.
4. Vytvořit registr a nastavit identitu/oprávnění pro tahání image.
5. Vytvořit a nahrát reálné image. Změňte porty vstupu a sondy Container App
   tak, aby odpovídaly těmto image před testováním; port 80 zde patří zástupným symbolům.
6. Nakonfigurovat tajemství nebo spravované identity a role v datové rovině s omezením rozsahu.
   Neodkazujte na imaginární názvy tajemství: tato šablona nevytváří žádná aplikační tajemství.
7. Instrumentovat aplikace, konfigurovat upozornění, testovat selhání/obnovu a
   vyhodnotit výsledky s reprezentativní pravdivostí a lidskou kontrolou.

Viz [architektonický plán](../retail-scenario.md) pro hranice návrhu.

## Řešení problémů a bezpečnostní hranice

- **Model není k dispozici:** aktualizujte model/verzi/SKU a oblast společně. Skript
  se zastaví před vytvořením prostředků, pokud nelze potvrdit životní cyklus, SKU nebo kvótu.
  Přímé `az deployment` příkazy obcházejí předběžnou kontrolu modelu ve skriptu.
- **Kapacita služby Search v regionu:** `InsufficientResourcesAvailable` může být problémem i
  poté, co ověření ARM proběhne úspěšně. Prohlédněte si neúspěšnou operaci nasazení; ověřování kvót modelu
  nevyhrazuje kapacitu služby Search. Použijte schválený podporovaný region
  nebo zkuste akci znovu až po změně kapacity a odstraňte částečně vytvořené testovací prostředky.
- **Monitorování zakázáno:** cílem protokolů prostředí je `none`, nikoli
  neplatná prázdná konfigurace Log Analytics.
- **Pouze zástupné symboly:** `/chat`, vyhodnocování agentů a příjem souborů neexistují.
- **Síť/identita:** jsou povoleny veřejné koncové body a místní ověřování.
  Pouhé povolení RBAC služby Key Vault nevytvoří přiřazení rolí ani identity.
- **Produkce:** přidejte ověřování, identity s vymezenými oprávněními, správu tajných údajů,
  soukromou síť tam, kde je to vhodné, návrh dostupnosti a provozní testy.
  Účty modelů ve více regionech samy o sobě nezajišťují převzetí služeb při selhání.

## Vyčištění

Tady není žádný projekt AZD; `azd down` není příkaz pro vyčištění.
Po ověření, že skupina obsahuje pouze vaše učební zdroje:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Očekávejte po dokončení odstranění: `false`. Zdroje Key Vault a Cognitive Services
, které jsou měkce smazané, mohou zachovat názvy; úplné odstranění vyžaduje odpovídající oprávnění.
Zkontrolujte Cost Management kvůli zpožděným poplatkům za využití.

[Nahlásit problém](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->