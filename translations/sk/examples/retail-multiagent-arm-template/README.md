# Infrastruktúra pre maloobchodnú multi-agentovú platformu

**Pokročilý príklad architektúry — nie funkčná multi-agentová aplikácia.**

[Domov kurzu](../../README.md) ·
[Kapitola 5](../../docs/chapter-05-multi-agent/README.md) ·
[Návrh architektúry](../retail-scenario.md)

## Čo toto nasadzuje

Tento adresár obsahuje ARM šablónu, parametre a Bash skript na nasadenie.
Neexistuje žiadny **`azure.yaml` alebo zdroj maloobchodnej aplikácie**.

| Zdroj | Skutočný stav po zriadení |
|---|---|
| Primárny účet Azure OpenAI | `chat` nasadenie používajúce `gpt-6.1-sol` verziu `2026-09-29`, `GlobalStandard` |
| Sekundárny účet OpenAI (voliteľný) | `inventory` nasadenie, model `gpt-5.4-mini` verziu `2026-03-17`, `GlobalStandard` |
| Účet na vkladanie (voliteľný) | `embedding` nasadenie, `text-embedding-3-small` verziu `1`, `GlobalStandard`; bez kanála indexovania |
| Účet OpenAI na hodnotenie | `grader` nasadenie, model `gpt-6.1-sol` verziu `2026-09-29`, `GlobalStandard`; bez hodnotiteľa |
| AI Search | Prázdna služba; bez indexu a dokumentov |
| Úložisko | Prázdne `documents` a `uploads` kontajnery objektov blob |
| Cosmos DB | Bezserverový účet, `chathistory` databáza, `conversations` kontajner rozdelený podľa `/userId`, TTL položiek 30 dní |
| Container Apps | Smerovač aj frontend bežia `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` na porte 80 |
| Key Vault (voliteľný) | Prázdny trezor s povoleným RBAC; **bez tajných kľúčov a priradení rolí** |
| Application Insights / Log Analytics (voliteľné) | Zdroje a zhromažďovanie protokolov prostredia; bez vlastnej inštrumentácie aplikácie, upozornení a tabúľ |
| Document Intelligence | Účet úrovne S0; bez pracovného postupu spracovania dokumentov |

Legacy Bing Search v7 bol vyradený 11. augusta 2025 a **nie je sprístupnený**.
Nie je implementovaná náhrada integrácie web-grounding.

**Nie je zahrnuté:** zákaznícke/inventárne agenti, router `/chat` API, frontend chat UI,
schéma vyhľadávania alebo skripty na ingestovanie, Azure Container Registry, súkromné koncové body,
spravované identity, priradenia RBAC, automatické prepnutie, Front Door, red-team
skener, hodnotiace CLI, autentifikácia alebo CI/CD.

Správa o úspechu ARM potvrdzuje len nasadenie zdroja. Nezaručuje
funkčnosť aplikácie, bezpečnosť, dostupnosť ani pripravenosť do produkcie.

## Predpoklady a náklady

- Bash (Git Bash/WSL v systéme Windows) a
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, dostupné ako `python3`, na predbežnú kontrolu životného cyklu modelu iba na čítanie/SKU/kvóty
  predbežná kontrola. Používa iba štandardnú knižnicu jazyka Python.
- Predplatné s oprávneniami na vytvorenie všetkých uvedených zdrojov.
- Overte dostupnosť **každého modelu/verzie/SKU v každej vybratej oblasti** a
  kvótu pre vaše predplatné. Predvolené hodnoty sú príklady, nie záruky.
  Pozrite si [dostupnosť modelov](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Vyberte vyhradenú skupinu prostriedkov, ktorú môžete po testovaní odstrániť.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Predvolené umiestnenia: primary `eastus2`, secondary `westus3`, embeddings `francecentral`;
grader predvolene používa primárny región, pokiaľ `graderLocation` nie je zadané.
`--no-multi-region` preskakuje účty secondary a embeddings; nepreskočí však
účet grader.

Vyhľadávanie je spoplatnené počas nasadenia aj keď je prázdne. Minimálne repliky kontajnerov,
redundancia úložiska, požiadavky/uloženie Cosmos DB, tokeny modelov, volania Document Intelligence
a ingestovanie/uloženie logov môžu pridať poplatky. Neexistuje **žiadny fixný alebo overený
mesačný celkový poplatok**. Odhadnite presné SKU v
[Azure kalkulačke cien](https://azure.microsoft.com/pricing/calculator/) a
nastavte si rozpočet pred nasadením.

### Spôsoby nasadenia

Tieto nastavenia sú veľkosti zdrojov, **nie certifikáty produkcie alebo SLA**:

| Režim | Chat / mini / embedding / grader kapacitné jednotky | Repliky routera | Repliky frontendu | Vyhľadávacia vrstva | Úložisko |
|---|---|---|---|---|---|
| minimálny | 10 / 10 / 20 / 5 | 0–3 | 1–2 | základný, 1 replika | Standard_LRS |
| štandardný | 20 / 15 / 30 / 15 | 1–3 | 1–2 | štandardný, 1 replika | Standard_ZRS |
| prémiový | 40 / 30 / 60 / 30 | 1–10 | 1–5 | štandard2, 2 repliky | Standard_GRS |

Kapacitné jednotky modelu sú špecifické pre model/SKU; nesčítavajte ich ako univerzálnu TPM
záruku. Prémiový režim neaktivuje zónovo-redundantné Container Apps: na to je potrebný
dodatočný sieťový dizajn. Základné vyhľadávanie podporuje vektorové vyhľadávanie, s
obmedzeniami služby; nie je inherentne nekompatibilné s vektormi.

`GlobalStandard` spracovanie nie je obmedzené na oblasť účtu. Ak máte
požiadavky na umiestnenie údajov, vyberte podporovanú regionálnu/SKU pre zónu údajov a aktualizujte
pred použitím nasadenie aj zodpovedajúce predbežné kontroly.

## 🚀 Rýchle nasadenie

Najskôr si prezrite `azuredeploy.json` a `azuredeploy.parameters.json`. Príkazy
nižšie **vytvárajú zúčtovateľné zdroje Azure**; nie sú to offline kontroly.

Z koreňa repozitára:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

Skript používa cesty relatívne k vlastnému adresáru, kontroluje prihlásenie,/nástroje,/argumenty,
odmieta modely, ktoré nie sú uvedené ako všeobecne dostupné pre daný región/a SKU, kontroluje
celkovú kapacitu modelu v porovnaní s dostupnou kvótou, vytvorí skupinu prostriedkov, ak
neexistuje, overí nasadenie, zriadi ho a
zobrazí výstupy, ktoré neobsahujú tajné údaje. Nie je potrebné ani sa nevykonáva `jq`, napĺňanie údajmi, získavanie tajných údajov ani
nastavenie aplikácie po nasadení.

Použite `--subscription "$SUBSCRIPTION_ID"` na zacielenie predplatného bez zmeny
zdieľaných predvolených nastavení Azure CLI. Na kontrolu modelu iba na čítanie spustite
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Spustite jeho offline regresné testy pomocou
`python3 -m unittest discover -s . -p "test_*.py"`.

Predvolené hodnoty príkazového riadku skriptu prepisujú zodpovedajúce hodnoty v
parametrovom súbore. Upravte parametrový súbor pre nastavenia ako sekundárne/terciárne
regióny; použite priame nasadenie CLI, ak potrebujete ľubovoľné prepísanie parametrov:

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

Nasadenie môže trvať 15–45 minút alebo dlhšie a môže zlyhať kvôli regionálnym kvótam alebo
obmedzeniam životného cyklu modelu. Nepokračujte slepo s opakovaním: najskôr si prečítajte neúspešnú operáciu.

## Konfiguračné možnosti

| Parameter | Predvolená hodnota v šablóne | Význam |
|---|---|---|
| `projectName` | Povinné (`retail` v súbore parametrov) | 3–10 malých písmen/číslic |
| `location` | Umiestnenie skupiny prostriedkov | Primárna oblasť (`eastus2` v súbore parametrov) |
| `secondaryLocation` | `westus3` | Oblasť účtu Mini model |
| `tertiaryLocation` | `francecentral` | Oblasť účtu embeddings |
| `graderLocation` | Primárna oblasť | Oblasť účtu nezávislého hodnotiteľa |
| `environmentName` | `dev` | `dev`, `staging`, alebo `prod`; iba názov, nie prepínač spevnenia zabezpečenia |
| `deploymentMode` | `standard` | SKU/výber kapacity |
| `enableMultiRegion` | `true` | Pridať sekundárne účty a účty embeddings |
| `enableMonitoring` | `true` | Pridať Insights/pracovný priestor a zhromažďovanie denníkov prostredia |
| `enableSecurity` | `true` | Vytvoriť iba prázdny trezor s povoleným RBAC |

Zavádzajúci parameter `openAiApiVersion` bol odstránený: API verzia dátovej roviny
neovplyvňuje verzie ARM zdrojov ani modelov. Pár názov/verzia modelu
sú v `variables.modelDeployments`; skontrolujte ich spolu s nasadeným SKU.

## Overenie poskytovania

Použite názov nasadenia zo skriptu alebo `az deployment group list`.
Pre priame nasadenie vyššie:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Očakávané: stav nasadenia `Succeeded`. V prípade zlyhania skontrolujte podrobnosti chyby operácie.
Výstup zo zoznamu zdrojov sám o sebe nie je spoľahlivou kontrolou stavu poskytovania.

Otestujte zástupný symbol **root**, nie neexistujúci agentový koncový bod:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Očakávané: HTTP 200 stránka hello-world, **nie odpoveď v chate**. HTTP chyba sa
nepočíta ako úspešné overenie.

Ak chcete otestovať všetky štyri nasadenia modelov pomocou **iba syntetických vstupov** (spoplatnené),
použite nástroj na rýchly test bez hesla. Vaša prihlásená identita musí mať pridelenú rolu na inferenciu
napríklad **Cognitive Services OpenAI User**, s rozsahom obmedzeným na nové účty alebo
ich vyhradenú skupinu. Samotné oprávnenie v rovine správy neudeľuje oprávnenie na modelovú
inferenciu. Šablóna vám túto rolu nepriraďuje.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Spustite to z adresára tejto ukážky po **viacregiónovom** nasadení. Jednoregiónový rýchly štart zámerne vynecháva inventár a embeddingy, takže
to
nemôže prejsť touto kontrolou štyroch nasadení. Nastavte `SUBSCRIPTION_ID` a `RG` v súkromí;
ich hodnoty ani výstup nasadenia necommitujte.

Očakávané: dokončený chat/inventár/kontrolami hodnotiteľa s kladným využitím tokenov a
dvoma konečnými nenulovými vektormi embeddingov s 1 536 dimenziami. Kontrola inventára používa
vymyslený produkt a overuje jeho SKU. Kontrola používa krátkodobé tokeny Entra
v pamäti, nikdy nezískava kľúče API, odmieta presmerovania a nevypisuje
koncové body, identifikátory zdrojov, text modelu ani hodnoty embeddingov.

Požiadavky Responses nastavujú `store: false`; tým sa nevypínajú príslušné zásady Azure pre
zaznamenávanie služby ani monitorovanie zneužitia. Azure prijíma syntetické testovacie
požiadavky a `GlobalStandard` spracovanie môže prebiehať mimo oblasti účtu.
Tokeny na uvažovanie sa započítavajú do limitu výstupu; neúplná odpoveď je
neúspešnou kontrolou, nie úspešným testom iba cez HTTP. Ide o dymové testy nasadenia,
nie o dôkaz implementovaného agenta, integrácie inventára, kanála načítavania
ani prepnutia pri zlyhaní medzi oblasťami.

## 🔧 Po nasadení: Ďalšie kroky

Toto je **vývojový zoznam úloh**, nie dokončené cvičenie:

1. Implementujte overených zákazníckych/inventárnych agentov a routerovú zmluvu.
2. Implementujte front-end a overte jeho konfiguráciu.
3. Vytvorte a naplňte vyhľadávací index s rozmermi/profilom zodpovedajúcim vášmu
   embedding modelu a spracujte zlyhania dokumentov a aktualizácie.
4. Vytvorte register a nakonfigurujte identitu/opravenia pre sťahovanie obrázkov.
5. Vytvorte a nahrajte skutočné obrázky. Pred testovaním upravte porty a sondy Container App
   tak, aby zodpovedali týmto obrázkom; port 80 tu patrí zástupcom.
6. Nakonfigurujte tajomstvá alebo spravované identity a role pre scope data-plane. Neodkazujte
   na imaginárne názvy tajomstiev: táto šablóna nevytvára žiadne aplikačné tajomstvá.
7. Instrumentujte aplikácie, nakonfigurujte upozornenia, testujte zlyhania/obnovenia a
   vyhodnoťte výsledky s reprezentatívnou pravdou a ľudským hodnotením.

Pozrite si [architektonický plán](../retail-scenario.md) pre hranice dizajnu.

## Riešenie problémov a bezpečnostné hranice

- **Model nie je k dispozícii:** aktualizujte model/verziu/SKU a región súčasne. Skript
  sa zastaví pred vytvorením prostriedkov, ak nemožno potvrdiť životný cyklus, SKU alebo kvótu.
  Priame `az deployment` príkazy obchádzajú predbežnú kontrolu modelu v skripte.
- **Kapacita služby Search v regióne:** `InsufficientResourcesAvailable` sa môže vyskytnúť aj
  po úspešnej validácii ARM. Skontrolujte neúspešnú operáciu nasadenia; kontroly kvót modelu
  nezaručujú kapacitu služby Search. Použite schválený podporovaný región
  alebo skúste znova až po zmene kapacity a odstráňte čiastočne vytvorené testovacie prostriedky.
- **Monitorovanie je vypnuté:** cieľom protokolovania prostredia je `none`, nie
  neplatná prázdna konfigurácia Log Analytics.
- **Iba zástupné symboly:** `/chat`, vyhodnocovanie agentov a prijímanie súborov neexistujú.
- **Sieť/identita:** verejné koncové body a lokálne overovanie sú povolené.
  Samotné povolenie Key Vault RBAC nevytvorí priradenia rolí ani identity.
- **Produkcia:** pridajte overovanie, identity s obmedzeným rozsahom, správu tajomstiev,
  súkromné siete tam, kde je to vhodné, návrh dostupnosti a prevádzkové testy.
  Samotné účty modelov vo viacerých regiónoch nezabezpečujú prepnutie pri zlyhaní.

## Čistenie

Tu nie je žiadny projekt AZD; `azd down` nie je príkaz na čistenie.
Po kontrole, že skupina obsahuje iba vaše učebné zdroje:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Očakávané po ukončení mazania: `false`. Soft-delete zdroje Key Vault a Cognitive Services môžu
ponechať názvy; zmazanie vyžaduje príslušné oprávnenia.
Skontrolujte Cost Management pre oneskorené poplatky za používanie.

[Nahlásiť problém](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->