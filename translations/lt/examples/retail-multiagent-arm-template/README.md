# Mažmeninės prekybos daugiaveiksmio agento infrastruktūros pagrindas

**Išplėstinis architektūros pavyzdys — tai neveikianti daugiaveiksmio agento programa.**

[Kurso pradžia](../../README.md) ·
[5 skyrius](../../docs/chapter-05-multi-agent/README.md) ·
[Architektūros šablonas](../retail-scenario.md)

## Kas čia diegiama

Šiame kataloge yra ARM šablonas, parametrai ir Bash diegimo scenarijus.
Nėra **`azure.yaml` ar mažmeninės prekybos programos šaltinio**.

| Išteklius | Faktinė būsena po parengimo |
|---|---|
| Pagrindinė Azure OpenAI paskyra | `chat` diegimas naudojant `gpt-6.1-sol` versija `2026-09-29`, `GlobalStandard` |
| Antrinė OpenAI paskyra (pasirenkama) | `inventory` diegimas, modelis `gpt-5.4-mini` versija `2026-03-17`, `GlobalStandard` |
| Įterpinių paskyra (pasirenkama) | `embedding` diegimas, `text-embedding-3-small` versija `1`, `GlobalStandard`; nėra indeksavimo konvejerio |
| Vertinimo OpenAI paskyra | `grader` diegimas, modelis `gpt-6.1-sol` versija `2026-09-29`, `GlobalStandard`; nėra vertintojo |
| AI Search | Tuščia paslauga; nėra indekso ar dokumentų |
| Saugykla | Tuščia `documents` ir `uploads` blob konteineriai |
| Cosmos DB | Serverless paskyra, `chathistory` duomenų bazė, `conversations` konteineris, suskaidytas pagal `/userId`, 30 dienų elementų TTL |
| Container Apps | Maršrutizatorius ir sąsaja veikia `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` 80 prievade |
| Key Vault (pasirenkama) | Tuščias, RBAC įgalintas seifas; **nėra paslapčių ar vaidmenų priskyrimų** |
| Application Insights / Log Analytics (pasirenkama) | Išteklių ir aplinkos žurnalų rinkimas; nėra pasirinktinio programos instrumentavimo, įspėjimų ar ataskaitų sričių |
| Document Intelligence | S0 paskyra; nėra dokumentų apdorojimo darbo eigos |

Senoji Bing Search v7 buvo nutraukta 2025 metų rugpjūčio 11 d. ir **nėra diegiama**.
Nėra įgyvendinta jokia pakeičianti žiniatinklio integracija.

**Neįtraukta:** klientų/inventoriaus agentai, maršrutizatoriaus `/chat` API, priekinės sąsajos pokalbių UI,
paieškos schema ar suvartojimo scenarijai, Azure Container Registry, privačios prieigos taškai,
valdomos tapatybės, RBAC priskyrimai, automatinis perkrovimas, Front Door, raudonosios komandos
skeneris, vertinimo CLI, autentifikacija ar CI/CD.

ARM sėkmės pranešimas tik patvirtina išteklių diegimą. Tai negarantuoja
programos funkcionalumo, saugumo, prieinamumo ar gamybinio paruošimo.

## Išankstiniai reikalavimai ir išlaidos

- Bash (Git Bash/WSL sistemoje Windows) ir
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, pasiekiama kaip `python3`, skirta tik skaitymo modelio gyvavimo ciklo/SKU/kvotų
  išankstinei patikrai. Ji naudoja tik standartinę Python biblioteką.
- Prenumerata, turinti teises kurti visus išvardytus išteklius.
- Patikrinkite **kiekvieno modelio/versijos/SKU prieinamumą kiekviename pasirinktame regione** ir
  jūsų prenumeratos kvotą. Numatytoji reikšmė yra pavyzdys, o ne garantija.
  Peržiūrėkite [modelių prieinamumą](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Pasirinkite tam skirtą išteklių grupę, kurią galėsite ištrinti po bandymų.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Numatytosios vietos: pagrindinė `eastus2`, antrinė `westus3`, įterpiniai `francecentral`;
vertintojas pagal numatytuosius nustatymus naudoja pagrindinį regioną, nebent `graderLocation` pateikiama.
`--no-multi-region` praleidžia antrines ir įterpinių paskyras; jis nepraleidžia
vertintojo paskyros.

Paieška yra apmokestinama, kol vykdoma, net jei tuščia. Minimalūs konteinerių kopijų skaičiai,
saugojimo atsarginės kopijos, Cosmos DB užklausos/saugojimas, modelio žetonai, Dokumentų intelekto
kvietimai ir žurnalų vartojimas/saugojimas gali padidinti sąnaudas. Nėra **fiksuoto ar patvirtinto
mėnesinio bendrojo mokesčio**. Įvertinkite tikslius SKU
[Azure kainoraštyje](https://azure.microsoft.com/pricing/calculator/) ir
nustatykite biudžetą prieš diegdami.

### Diegimo režimai

Šie nustatymai yra išteklių dydžiai, **ne gamybos ar SLA patvirtinimai**:

| Režimas | Pokalbio / mini / įterpimų / vertintuvo pajėgumų vienetai | Maršrutizatoriaus kopijos | Priekinės sąsajos kopijos | Paieškos lygis | Saugykla |
|---|---|---|---|---|---|
| minimalus | 10 / 10 / 20 / 5 | 0–3 | 1–2 | pagrindinis, 1 kopija | Standard_LRS |
| standartinis | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standartinis, 1 kopija | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standartinis2, 2 kopijos | Standard_GRS |

Modelio pajėgumų vienetai yra pagal modelį/SKU; nesumųskite jų kaip universalaus TPM
garantijos. Premium režimas neprisijungia prie zonos atsarginių kopijų konteinerių programoms; tam reikia
papildomo tinklo dizaino. Pagrindinė Paieška palaiko vektorinę paiešką, priklausomai nuo
paslaugos apribojimų; ji nėra savaime nesuderinama su vektoriais.

`GlobalStandard` apdorojimas neapsiriboja paskyros regionu. Jei turite
duomenų saugojimo konkrečiame regione reikalavimų, pasirinkite palaikomą regioninį/data-zone SKU ir atnaujinkite
tiek diegimą, tiek su juo susijusius išankstinius patikrinimus prieš naudojimą.

## 🚀 Greitas diegimas

Pirmiausia peržiūrėkite `azuredeploy.json` ir `azuredeploy.parameters.json`. Toliau pateikti komandų
pavyzdžiai **sukuria apmokestinamus Azure išteklius**; tai nėra offline patikrinimai.

Iš saugyklos šaknies:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

Scenarijus naudoja kelius, santykinius su savo katalogu, patikrina prisijungimą/įrankių/argumentus,
atmeta modelius, kurie nėra įtraukti į visuotinai prieinamų sąrašą jų regiono/SKU, patikrina
bendrą modelių talpą su galima kvota, sukuria išteklių grupę, jei jos
nėra, patikrina diegimą, paruošia ir
rodo ne slaptus rezultatus. Nereikalaujama ir neatliekama `jq`, duomenų pildymo, paslapčių gavimo ar
programos sąrankos po diegimo.

Naudokite `--subscription "$SUBSCRIPTION_ID"` prenumeratai pasirinkti, nekeičiant
bendrųjų Azure CLI numatytųjų nustatymų. Norėdami atlikti tik skaitymo modelio patikrą, vykdykite
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Jo regresijos testus neprisijungus vykdykite naudodami
`python3 -m unittest discover -s . -p "test_*.py"`.

Scenarijaus numatytos komandinės eilutės reikšmės viršija atitinkamas reikšmes
parametrų faile. Redaguokite parametrų failą, kad nustatytumėte, pvz., antrines/trečiąsias
zonas; jei reikia bet kokių parametrų perrašymų, naudokite tiesioginį CLI diegimą:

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

Diegimas gali užtrukti 15–45 minutes ar ilgiau ir gali nepavykti dėl regioninių kvotų ar
modelio gyvenimo ciklo apribojimų. Nesinaudokite įsimintinai: pirmiausia perskaitykite nepavykusią operaciją.

## Konfigūracijos parinktys

| Parametras | Numatytoji reikšmė šablone | Reikšmė |
|---|---|---|
| `projectName` | Privalomas (`retail` parametrų faile) | 3–10 mažųjų raidžių/skaitmenų |
| `location` | Išteklių grupės vieta | Pagrindinis regionas (`eastus2` parametrų faile) |
| `secondaryLocation` | `westus3` | Mini modelio paskyros regionas |
| `tertiaryLocation` | `francecentral` | Įterpinių paskyros regionas |
| `graderLocation` | Pagrindinis regionas | Nepriklausomo vertintojo paskyros regionas |
| `environmentName` | `dev` | `dev`, `staging`, arba `prod`; tik pavadinimas, o ne saugos sustiprinimo perjungiklis |
| `deploymentMode` | `standard` | SKU/talpos pasirinkimas |
| `enableMultiRegion` | `true` | Pridėti antrines ir įterpinių paskyras |
| `enableMonitoring` | `true` | Pridėti „Insights“/darbo srities ir aplinkos žurnalų rinkimas |
| `enableSecurity` | `true` | Sukurti tik tuščią RBAC įgalintą saugyklą |

Klaidinantis `openAiApiVersion` parametras buvo pašalintas: duomenų srauto API versija
nekontroliuoja ARM išteklių versijų arba modelio versijų. Modelio pavadinimų/versijų poros
yra `variables.modelDeployments`; patikrinkite jas kartu su diegimo SKU.

## Patikrinkite parengtį

Naudokite diegimo pavadinimą iš skripto išvesties arba `az deployment group list`.
Tiesioginiam aukščiau nurodytam diegimui:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Tikėtina: diegimo būsena `Succeeded`. Nepavykus, patikrinkite operacijos klaidos
detales. Tik išteklių sąrašo išvestis nėra patikra dėl parengties būsena.

Išbandykite rezervinį **root**, o ne neegzistuojantį agento galinį tašką:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Tikėtina: HTTP 200 hello-world puslapis, **ne pokalbio atsakymas**. HTTP klaida
nelaikoma sėkmingu patvirtinimu.

Norėdami išbandyti visus keturis modelių diegimus su **tik sintetinėmis įvestimis** (apmokestinama),
naudokite slaptažodžio nereikalaujantį greitojo patikrinimo įrankį. Jūsų prisijungusiam naudotojui reikia išvadų generavimo
vaidmens, pavyzdžiui, **Cognitive Services OpenAI User**, taikomo naujoms paskyroms arba
jų specialiai tam skirtai grupei. Vien valdymo plokštumos teisės nesuteikia modelio
išvadų generavimo. Šablonas šio vaidmens jums nepriskiria.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Paleiskite tai iš šio pavyzdžio katalogo po **kelių regionų** diegimo. Vieno regiono
greitosios pradžios procedūra sąmoningai praleidžia inventorių ir įterpinius, todėl ji
negali išlaikyti šio keturių diegimų patikrinimo. Nustatykite `SUBSCRIPTION_ID` ir `RG` privačiai;
neįtraukite jų reikšmių ar diegimo išvesties į versijų kontrolę.

Tikimasi: užbaigtas pokalbis/atsargų/vertintuvo patikros su teigiamu žetonų naudojimu ir
du baigtiniai, nenuliniai, 1 536 matmenų įterpimo vektoriai. Atsargų patikrai naudojamas
išgalvotas produktas ir patikrinamas jo SKU. Tikrintuvas naudoja trumpalaikius Entra
žetonus atmintyje, niekada negauna API raktų, atmeta peradresavimus ir nespausdina
galinių taškų, išteklių identifikatorių, modelio teksto ar įterpinių reikšmių.

Responses užklausų rinkinys `store: false`; tai neišjungia Azure taikomų
paslaugos registravimo ar piktnaudžiavimo stebėjimo politikų. Azure gauna sintetines bandomąsias
užklausas, o `GlobalStandard` jos gali būti apdorojamos už paskyros regiono ribų.
Samprotavimo žetonai įskaičiuojami į išvesties limitą; neužbaigtas atsakymas yra
nepavykęs patikrinimas, o ne sėkmingas vien HTTP testas. Tai diegimo dūmų testai,
o ne įrodymas, kad įgyvendintas agentas, integruotas inventorius, veikia duomenų gavimo grandinė
arba automatinis perjungimas į kitą regioną.

## 🔧 Po diegimo: kiti žingsniai

Tai yra **plėtros darbų sąrašas**, o ne baigtas pratimas:

1. Įgyvendinkite autentifikuotus klientų/inventoriaus agentus ir maršrutizatoriaus sutartį.
2. Įgyvendinkite frontend'ą ir patikrinkite jo konfigūraciją.
3. Sukurkite ir užpildykite paieškos indeksą su matmenų/profilio, atitinkančio jūsų
   įterpimo modelį, ir apdorokite dokumentų klaidas bei atnaujinimus.
4. Sukurkite registrą ir sukonfigūruokite paveikslėlių traukimo tapatybę/leidimus.
5. Sukurkite ir išsiųskite tikrus paveikslėlius. Prieš bandymą pakeiskite konteinerio programos įėjimo prievadus ir patikras,
   kad jie atitiktų tuos paveikslėlius; čia prievadas 80 priklauso rezerviniams.
6. Konfigūruokite slaptus duomenis arba valdomas tapatybes ir apribotų duomenų ploto vaidmenis.
   Nenurodykite įsivaizduojamų slaptų vardų: šablonas nesukuria jokio programos slaptumo.
7. Instrumentuokite programas, sukonfigūruokite įspėjimus, išbandykite gedimus/atkūrimą ir įvertinkite
   rezultatus naudojant reprezentatyvią tikrąją informaciją ir žmonių apžvalgą.

Žr. [architektūros projektą](../retail-scenario.md), kad sužinotumėte projektavimo ribas.

## Trikčių šalinimas ir saugumo ribos

- **Modelis nepasiekiamas:** atnaujinkite modelį/versiją/SKU ir regioną kartu. Scenarijus
  sustabdomas prieš išteklių kūrimą, jei nepavyksta patvirtinti gyvavimo ciklo, SKU arba kvotos.
  Tiesioginės `az deployment` komandos apeina scenarijaus atliekamą išankstinę modelio patikrą.
- **Search regioninis pajėgumas:** `InsufficientResourcesAvailable` gali pasitaikyti net
  sėkmingai užbaigus ARM patikrą. Peržiūrėkite nepavykusią diegimo operaciją; modelio
  kvotos patikros nerezervuoja Search pajėgumo. Naudokite patvirtintą palaikomą regioną
  arba bandykite dar kartą tik pasikeitus pajėgumui ir pašalinkite iš dalies sukurtus bandomuosius išteklius.
- **Stebėjimas išjungtas:** aplinkos žurnalų paskirties vieta yra `none`, o ne
  netinkama tuščia Log Analytics konfigūracija.
- **Tik vietaženkliai:** `/chat`, agentų vertinimas ir failų įtraukimas neegzistuoja.
- **Tinklas/tapatybė:** įjungti viešieji galiniai punktai ir vietinis autentifikavimas.
  Vien įjungus Key Vault RBAC, vaidmenų priskyrimai ar tapatybės nesukuriami.
- **Gamybinė aplinka:** pridėkite autentifikavimą, ribotos apimties tapatybes, paslapčių valdymą,
  privataus tinklo sprendimus, kai tinka, pasiekiamumo architektūrą ir eksploatacinius bandymus.
  Vien kelių regionų modelių paskyros neužtikrina automatinio perjungimo.

## Išvalymas

Čia nėra AZD projekto; `azd down` nėra išvalymo komanda.
Patikrinę, kad grupėje yra tik jūsų mokymosi ištekliai:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Tikėtina po ištrynimo pabaigos: `false`. Key Vault ir Cognitive Services
minkštai ištrinti ištekliai gali išlaikyti vardus; visam ištrinimui reikalingos tinkamos teisės.
Patikrinkite Kostų valdymą dėl vėluojančių naudojimo mokesčių.

[Pranešti apie problemą](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->