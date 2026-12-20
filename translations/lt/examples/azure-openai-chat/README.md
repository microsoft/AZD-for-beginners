# Pokalbiai su Azure OpenAI be slaptažodžio

Šis tarpinis pavyzdys sukuria **atskirą Microsoft Foundry paskyrą, projektą
ir modelio diegimą**, tada jūsų kompiuteryje paleidžia Python pokalbių CLI. Jis naudoja
Microsoft Entra prisijungimą ir OpenAI **v1 Responses API**. Nereikia API rakto, slaptažodžio,
Key Vault paslapties ar priglobtos pokalbių programos.

Numatytoji reikšmė yra `gpt-6.1-sol`, versija `2026-09-29`, `GlobalStandard`, talpa – 10.
Azure modelių kataloge nurodyta, kad ši versija buvo prieinama `GenerallyAvailable` East US 2 regione
2026 m. gruodžio 10 d. Prieinamumas ir kvotos priklauso nuo jūsų prenumeratos. Prieš diegdami patikrinkite
dabartinį katalogą ir [modelio gyvavimo ciklo gaires](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
ir nenaudokite nebenaudojamų ar panaikintų versijų.

## Ką išmoksite

- Paruošti izoliuotą Foundry projektą ir modelį naudojant azd/Bicep.
- Suteikti prisijungusiam identitetui `Cognitive Services OpenAI User` prieigą.
- Naudoti automatinį prieigos rakto atnaujinimą neišsaugant kredencialų programoje.
- Vietoje saugoti pokalbio istoriją ir interpretuoti naudojimą neišgalvojant išlaidų.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Būtinosios sąlygos

Naudokite naujausią stabilią [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(patikrintą versiją: **1.40.2**), Azure CLI ir Python **3.11+**. Diegimą vykdančiai paskyrai
turi būti leista kurti Foundry išteklius, modelių diegimus ir
vaidmenų priskyrimus. Išvadoms gauti naudojamas prisijungusio naudotojo identitetas, o ne vien išteklių valdymo
teisės.

```bash
azd auth login
az login
azd version
az version
```

Kiekvienam įrankiui pasirinkite numatytą prenumeratą. Nekopijuokite prieigos raktų ar paskyros
duomenų į šaltinio kodą, ekrano kopijas, problemų ataskaitas ar PR aprašus.

## Paruošimas ir paleidimas

Iš saugyklos šakninio katalogo inicijuokite pavyzdžio aplinką:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Prieš patvirtindami peržiūrėkite išteklių ir vaidmenų priskyrimų pakeitimus. Čia nėra
programos paslaugų; `azure.yaml`; `azd provision` sukuriama infrastruktūra.
Projektas pavadintas `chat-learning` naujai sukurtoje paskyroje.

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

Tikimasi, kad bus parodytas modelio pavadinimas ir prieigos raktų limitas, o tada `You:`. Paprašykite pateikti
trumpą pasisveikinimą. Sėkmingas atsakymas apima tekstą ir nulinį viršijantį prieigos raktų skaičių.
SDK naudoja `DefaultAzureCredential` ir automatiškai atnaujina prieigos raktus.
Paskyroje išjungtas vietinis autentifikavimas raktu.

Komandos: `stats`, `clear`, ir `quit`/`exit`. `clear` pašalina pokalbio istoriją,
bet išsaugo bendrą sesijos naudojimo statistiką. Užklausoms nustatoma `store=False`; programa
istoriją laiko tik atmintyje. Tai negarantuoja, kad paslaugos pusėje
duomenys nebus registruojami ar saugomi: peržiūrėkite savo paslaugos duomenų tvarkymo politiką.

## Konfigūracija ir išlaidos

| Vykdymo aplinkos kintamasis | Reikšmė |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Privalomas HTTPS ištekliaus galinis punktas be API kelio |
| `AZURE_OPENAI_MODEL` | Diegimo pavadinimas; numatytoji reikšmė `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Išvesties biudžetas, įskaitant samprotavimą; numatytoji reikšmė – 4096, diapazonas – 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Pasirenkama USD kaina už 1 000 įvesties prieigos raktų |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Pasirenkama USD kaina už 1 000 išvesties prieigos raktų |

Nurodykite **abi** kainas arba nė vienos. Jei kainos nenurodytos, CLI pateikia `not configured`,
ne klaidinantį nulinės kainos įvertį. Kainos niekada nenustatomos pagal diegimo
pavadinimą. Konfigūruoti įverčiai neatsižvelgia į talpykloje esančios įvesties nuolaidas, SKU/regiono
skirtumus, pakartotinius bandymus ar mokesčius; patikrinkite [dabartines kainas](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

Norėdami pasirinkti kitą šiuo metu naudojamą modelį, pakeiskite `openAIModelName`, `openAIModelVersion`,
ir `openAICapacity` parametrus, `infra/main.bicep`patikrinkite katalogo gyvavimo ciklą/SKU/kvotą ir
iš naujo paruoškite išteklius. Vykdymo aplinkos modelio kintamasis parenka tik esamą diegimą.
Pavyzdyje sąmoningai nenurodoma temperatūra, kurios palaiko ne visi
samprotavimo modeliai. Naudojama `max_output_tokens` o ne pasenusi `max_tokens`.

## Tikrinimas ir trikčių šalinimas

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Tai yra regresijos testai su imitacijomis, o ne debesijos išvadų gavimo įrodymas. Tiesioginį išvadų gavimą patikrinkite
paruošę išteklius ir paleidę CLI. Patikrinkite kontekstą paprašydami modelio įsiminti
`cedar`, o tada paklausdami, kokį žodį pateikėte. Tikslus modelio atsakymo tekstas gali skirtis.

- **403:** patikrinkite prisijungusio naudotojo nuomotoją ir `Cognitive Services OpenAI User` vaidmenį;
  naujų vaidmenų priskyrimų įsigaliojimas gali užtrukti kelias minutes.
- **404:** patikrinkite galinį punktą, diegimo pavadinimą, modelio būseną ir pasirinktą aplinką.
- **429:** palaukite ir patikrinkite regiono kvotą. Nepavykę ėjimai neįtraukiami į vietinę istoriją.
- **Neužbaigtas atsakymas:** padidinkite išvesties prieigos raktų biudžetą arba patikrinkite turinio filtrus.
- **Ilgas pokalbis:** naudokite `clear`; pavyzdys nekoreguoja konteksto apimties.

Mokymosi tikslais įgalinti viešieji galiniai punktai. Prieš kurdami priglobtą paslaugą, įdiekite programos autentifikavimą, tinklo
valdiklius, vertinimą, stebėseną ir duomenų saugojimą.
Šiame projekte neįdiegiami agentai, automatinis perjungimas į atsarginę sistemą ar gamybinėms aplinkoms skirti patobulinimai.

## Išteklių šalinimas

Šio pavyzdžio kataloge prieš patvirtindami peržiūrėkite konkrečius išteklius:

```bash
azd down
```

**Perėjimas prie naujos versijos:** ankstesnės versijos kūrė API raktu autentifikuojamą OpenAI paskyrą ir Key
Vault. Šioje versijoje sukuriama kita, slaptažodžio nereikalaujanti paskyros/ir projekto topologija.
Naudokite **naują aplinką**, tada atskirai peržiūrėkite ir pašalinkite visas senas aplinkas;
atliekant laipsnišką pakartotinį diegimą senoji saugykla automatiškai nepanaikinama,/kaip ir joje esantys slapti duomenys.

[v1 API ir autentifikavimas](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Pavyzdžių rodyklė](../README.md) · [Kurso pradžios puslapis](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->