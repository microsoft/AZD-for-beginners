# Jaemüügi mitmeagendi infrastruktuuri raamistik

**Täpsem arhitektuuri näide — mitte töötav mitmeagendi rakendus.**

[Kursuse avaleht](../../README.md) ·
[5. peatükk](../../docs/chapter-05-multi-agent/README.md) ·
[Arhitektuuri plaan](../retail-scenario.md)

## Mida see juurutab

See kaust sisaldab ARM-malli, parameetreid ja Bash-i juurutusskripti.
Siin **ei ole `azure.yaml` ega jaemüügi rakenduse lähtekoodi**.

| Ressurss | Tegelik olek pärast juurutamist |
|---|---|
| Azure OpenAI põhikonto | `chat` juurutus, kasutades `gpt-6.1-sol` versiooni `2026-09-29`, `GlobalStandard` |
| Teisene OpenAI konto (valikuline) | `inventory` juurutus, mudel `gpt-5.4-mini` versioon `2026-03-17`, `GlobalStandard` |
| Embeddingute konto (valikuline) | `embedding` juurutus, `text-embedding-3-small` versioon `1`, `GlobalStandard`; indekseerimistoru puudub |
| Hindaja OpenAI konto | `grader` juurutus, mudel `gpt-6.1-sol` versioon `2026-09-29`, `GlobalStandard`; hindaja puudub |
| AI Search | Tühi teenus; indeksit ega dokumente pole |
| Salvestusruum | Tühi `documents` ja `uploads` bloobikonteinerid |
| Cosmos DB | Serverless-konto, `chathistory` andmebaas, `conversations` partitsioneeritud võtme järgi `/userId`, üksuste TTL 30 päeva |
| Container Apps | Nii ruuter kui ka kasutajaliides töötavad `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` pordil 80 |
| Key Vault (valikuline) | Tühi RBAC-i toega varahoidla; **saladusi ega rollimääranguid pole** |
| Application Insights / Log Analytics (valikuline) | Ressursside ja keskkonna logide kogumine; rakenduse kohandatud instrumentatsiooni, hoiatusi ega armatuurlaudu pole |
| Document Intelligence | S0 konto; dokumentide töötlemise töövoogu pole |

Legacy Bing Search v7 pensionitati 11. augustil 2025 ja seda **ei juurutata**.
Asendavat veebipõhist ühendust pole rakendatud.

**Ei ole kaasatud:** kliendi/lao agendid, ruuderi `/chat` API, esipaneeli jutuliides,
otsinguskeem või ingesti skriptid, Azure Container Registry, privaatotsad,
hallatud identiteedid, RBAC määramised, automaatne rikkeümberlülitus, Front Door, punase meeskonna
skanner, hindamise CLI, autentimine või CI/CD.

ARM-i edukuse teade kinnitab ainult ressursside juurutamist. See ei kinnita
rakenduse funktsionaalsust, turvalisust, kättesaadavust ega tootmisvalmidust.

## Eeltingimused ja kulud

- Bash (Git Bash/Windowsi WSL) ja
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, saadaval kujul `python3`, kirjutuskaitstud mudeli elutsükli/SKU/kvoodi
  eelkontroll. See kasutab ainult Pythoni standardteeki.
- Tellimus, millel on õigused kõigi loetletud ressursside loomiseks.
- Kontrollige saadavust **iga mudeli/versiooni/SKU kohta igas valitud piirkonnas** ja
  teie tellimuse kvooti. Vaikeväärtused on näited, mitte garantiid.
  Tutvuge [mudelite saadavusega](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Valige eraldi ressursirühm, mille saate pärast testimist kustutada.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Vaikekohad: esmane `eastus2`, teisene `westus3`, embeddingud `francecentral`;
hindaja kasutab vaikimisi esmast piirkonda, välja arvatud juhul, kui `graderLocation` on määratud.
`--no-multi-region` jätab vahele teisesed ja embeddingute kontod; see ei jäta vahele
hindaja kontot.

Otsingut arvestatakse, kui see on juurutatud, isegi kui see on tühi. Konteineri miinimum koopiad,
salvestuse mitmekordistamine, Cosmos DB päringud/salvestus, mudeli tokenid, Dokumendi intelligentsuse
kõned ja logi sööte/salvestus võivad lisada kulusid. Ei ole fikseeritud ega valideeritud
igakuine kogus**. Hinnake täpsed SKU-d aadressil
[Azure hinnakalkulaator](https://azure.microsoft.com/pricing/calculator/) ja
seadistage eelarve enne juurutamist.

### Juurutamisrežiimid

Need seaded on ressursi suurused, **mitte tootmis- või SLA-sertifikaadid**:

| Režiim | Vestlus / mini / manustamine / hindaja mahuühikud | Marsruuteri replikad | Esipaneeli replikad | Otsingu tase | Salvestus |
|---|---|---|---|---|---|
| minimaalne | 10 / 10 / 20 / 5 | 0–3 | 1–2 | põhiline, 1 replik | Standard_LRS |
| standard | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standard, 1 replik | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 replikat | Standard_GRS |

Mudelimahtude ühikud on mudeli/SKU-spetsiifilised; ärge summeerige neid universaalseks TPM-i
garantiiks. Premium ei võimalda tsoonide ülekatteta Container Apps-i: see nõuab
täiendavat võrgu projekteerimist. Põhiosing toetab vektorotsingut, tingimusel et
teenuse piirangud seda lubavad; see ei ole vektorsõbralik.

`GlobalStandard` töötlemine ei piirdu konto piirkonnaga. Kui teil on
andmete asukohanõuded, valige toetatud piirkondlik/data-zone SKU ja värskendage
enne kasutamist nii juurutust kui ka sellele vastavaid eelkontrolle.

## 🚀 Kiirjuurutus

Vaadake esmalt üle `azuredeploy.json` ja `azuredeploy.parameters.json`. Alljärgnevad käsud
**loovad tasustatavad Azure ressursid**; need ei ole võrguühenduseta kontrollid.

Hoidla juurtest:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

Skript kasutab oma kataloogi suhtes suhtelisi teid, kontrollib sisselogimist,/tööriistu/argumente,
lükkab tagasi mudelid, mida pole nende piirkonna jaoks üldiselt kättesaadavaks loetletud/SKU puhul kontrollib
mudelite kogumahtu võrreldes saadaoleva kvoodiga, loob ressursirühma, kui seda
pole, valideerib juurutuse, loob ressursid ja
kuvab mittesalajasi väljundeid. Ei nõuta ega tehta `jq`, andmete sisestamist, saladuste hankimist ega
rakenduse seadistamist pärast juurutamist.

Kasuta `--subscription "$SUBSCRIPTION_ID"` tellimuse määramiseks, muutmata
Azure CLI ühiseid vaikesätteid. Ainult lugemiseks mõeldud mudelikontrolli jaoks käivita
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Käivita selle võrguühenduseta regressioonitestid käsuga
`python3 -m unittest discover -s . -p "test_*.py"`.

Skripti vaikeväärtused käsureal kirjutavad üle vastavad väärtused
parameetrite failis. Redigeerige parameetrite faili selliseid seadeid nagu teise/kolmanda
piirkonna seadistused; kui on vaja suvalisi parameetrite ülekirjutusi, kasutage otsest CLI juurutust:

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

Provisioneerimine võib kesta 15–45 minutit või kauem ning see võib ebaõnnestuda piirkondlike piirangute või
mudeli elutsükli piirangute tõttu. Ära proovi pimesi uuesti: loe esmalt ebaõnnestunud toimingut.

## Konfiguratsiooni valikud

| Parameeter | Vaikimisi mallis | Tähendus |
|---|---|---|
| `projectName` | Kohustuslik (`retail` parameetrite failis) | 3–10 väiketähte/numbrit |
| `location` | Ressursirühma asukoht | Esmane piirkond (`eastus2` parameetrite failis) |
| `secondaryLocation` | `westus3` | Minimudeli konto piirkond |
| `tertiaryLocation` | `francecentral` | Manustuste konto piirkond |
| `graderLocation` | Esmane piirkond | Sõltumatu hindaja konto piirkond |
| `environmentName` | `dev` | `dev`, `staging`, või `prod`; ainult nimi, mitte turbetugevdamise lüliti |
| `deploymentMode` | `standard` | SKU/võimsuse valik |
| `enableMultiRegion` | `true` | Lisa teisesed ja manustuste kontod |
| `enableMonitoring` | `true` | Lisa Insights/tööruumi ja keskkonna logide kogumine |
| `enableSecurity` | `true` | Loo ainult tühi RBAC-toega võtmehoidla |

Eksitav `openAiApiVersion` parameeter eemaldati: andmetasandi API versioon
ei juhi ARM-i ressursside versioone ega mudelite versioone. Mudeli nimi/versiooni paarid
on `variables.modelDeployments`; kontrolli neid koos juurutamise SKU-ga.

## Provisioneerimise kontrollimine

Kasuta skripti väljundist või `az deployment group list` juurutamise nime.
Otsese juurutamise puhul ülal:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Oodata: juurutamise olek `Succeeded`. Ebaõnnestumise korral vaata toimingu vea
üksikasju. Ressursside nimekirja väljund üksi ei ole usaldusväärne provisioneerimise oleku kontroll.

Testi kohtlejana **root**, mitte mitteolevat agendi lõpp-punkti:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Oodata: HTTP 200 tere-maailma lehekülg, **mitte vestluse vastus**. HTTP viga
ei loeta edukaks kontrolliks.

Kõigi nelja mudelijuurutuse testimiseks **ainult sünteetiliste sisenditega** (tasuline),
kasutage paroolivaba suitsutesti kontrollijat. Teie sisselogitud identiteedil peab olema mudeli järelduste tegemise
roll, näiteks **Cognitive Services OpenAI User**, mis on määratud uutele kontodele või
nende jaoks loodud rühmale. Juhtimistasandi õigused üksi ei anna mudeli
järelduste tegemise õigust. Mall ei määra seda rolli teie eest.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Käivitage see sellest näidiskataloogist pärast **mitme piirkonna** juurutamist. Ühe
piirkonna kiirkäivitus jätab inventari ja vektorrepresentatsioonid tahtlikult vahele, mistõttu see
ei läbi seda nelja juurutuse kontrolli. Seadistage `SUBSCRIPTION_ID` ja `RG` privaatselt;
ärge lisage nende väärtusi ega juurutamise väljundit versioonihaldusse.

Oodatud: lõpetatud vestlus/inventar/hindaja kontrollid positiivse tokenikasutuse ning
kaks lõplikku, nullist erinevat, 1536-mõõtmelist manustusvektorit. Inventari kontroll kasutab
väljamõeldud toodet ja kontrollib selle SKU-d. Kontrollija kasutab lühiajalisi Entra
tokeneid mälus, ei hangi kunagi API võtmeid, keeldub ümbersuunamistest ega
prindi lõpp-punkte, ressursiidentifikaatoreid, mudeli teksti ega manustusvektorite väärtusi.

Responsesi päringud seavad `store: false`; see ei keela Azure'i suhtes kehtivaid
teenuse logimise ega väärkasutuse jälgimise eeskirju. Azure saab sünteetilised test
päringud ning `GlobalStandard` töötlemine võib toimuda väljaspool konto piirkonda.
Arutlustokenid lähevad väljundipiirangu arvestusse; mittetäielik vastus on
ebaõnnestunud kontroll, mitte ainult HTTP-d kontrolliva testi edukas tulemus. Need on juurutamise suitsutestid,
mitte tõendid toimiva agendi, varude integratsiooni, otsingutorustiku
ega piirkondadevahelise tõrkesiirde kohta.

## 🔧 Pärast juurutamist: järgmised sammud

See on **arendusjärjekord**, mitte lõpetatud harjutus:

1. Rakenda autentitud kliendi/varude agendid ja marsruuteri leping.
2. Rakenda kasutajaliides ja valideeri selle konfiguratsioon.
3. Loo ja täida otsingukaart mõõtmete/profiiliga, mis vastab sinu
   embedding mudelile, ning halda dokumentide ebaõnnestumisi ja uuendusi.
4. Loo register ja konfigureeri pilditõmbamise identiteet/lubade seadistus.
5. Ehita ja saada reaalsed pildid. Muuda konteinerirakenduse sisenemise pordid ja sondid,
   et need vastaksid nendele piltidele enne testimist; port 80 siin kuulub kohtletaladele.
6. Konfigureeri saladused või hallatud identiteedid ja ulatatud andmetasandi rollid. Ära
   viita kujuteldavatele saladuste nimedele: see mall ei loo rakenduse saladusi.
7. Instrumendi rakendused, seadista hoiatused, testi ebaõnnestumist/taastumist ja
   hinda tulemusi esindusliku ground truth'i ja inimliku ülevaate abil.

Vaata [arhitektuuri mustrit](../retail-scenario.md) disaini piiride kohta.

## Tõrkeotsing ja turvapiirid

- **Mudel pole saadaval:** uuenda mudelit/versiooni/SKU-d ja regiooni koos. Skript
  peatub enne ressursside loomist, kui elutsüklit, SKU-d või kvooti ei saa kinnitada.
  Otsesed `az deployment` käsud jätavad skripti mudeli eelkontrolli vahele.
- **Searchi piirkondlik võimsus:** `InsufficientResourcesAvailable` võib esineda isegi
  ARM-i valideerimise õnnestumise järel. Uuri nurjunud juurutustoimingut; mudeli
  kvoodikontrollid ei taga Searchi võimsust. Kasuta heakskiidetud ja toetatud regiooni
  või proovi uuesti alles pärast võimsuse muutumist ning eemalda osaliselt loodud testressursid.
- **Jälgimine on keelatud:** keskkonna logisihtkoht on `none`, mitte
  vigane tühi Log Analyticsi konfiguratsioon.
- **Ainult kohatäited:** `/chat`, agendi hindamist ega failide sissevõttu pole olemas.
- **Võrk/identiteet:** avalikud lõpp-punktid ja kohalik autentimine on lubatud.
  Ainuüksi Key Vault RBAC-i lubamine ei loo rollimääranguid ega identiteete.
- **Tootmiskeskkond:** lisa autentimine, piiratud ulatusega identiteedid, saladuste haldus,
  vajaduse korral privaatvõrgundus, käideldavuse kavandamine ja käitustestid.
  Mitme regiooniga mudelikontod üksi ei taga tõrkesiiret.

## Puhastamine

Siin pole AZD projekti; `azd down` ei ole puhastus käsk.
Peale kindlustamist, et grupp sisaldab ainult sinu õppevahendeid:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Oodatav pärast kustutamise lõppu: `false`. Key Vault ja Cognitive Services
pehmendatud kustutusega ressursid võivad nimed säilitada; puhastamiseks on vaja sobivaid õigusi.
Kontrolli Kulu haldust hilinenud kasutustasude osas.

[Teata probleemist](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->