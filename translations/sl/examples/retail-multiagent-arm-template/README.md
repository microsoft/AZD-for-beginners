# Infrastrukturni okvir za maloprodajne večagentne sisteme

**Napreden primer arhitekture — ni delujoča večagentna aplikacija.**

[Domača stran tečaja](../../README.md) ·
[Poglavje 5](../../docs/chapter-05-multi-agent/README.md) ·
[Načrt arhitekture](../retail-scenario.md)

## Kaj to postavi v delo

Ta imenik vsebuje ARM predlogo, parametre in Bash skripto za uvajanje.
Ni **virne kode `azure.yaml` ali maloprodajne aplikacije**.

| Vir | Dejansko stanje po vzpostavitvi |
|---|---|
| Primarni račun Azure OpenAI | `chat` uvajanje z uporabo `gpt-6.1-sol` različica `2026-09-29`, `GlobalStandard` |
| Sekundarni račun OpenAI (izbirno) | `inventory` uvajanje, model `gpt-5.4-mini` različica `2026-03-17`, `GlobalStandard` |
| Račun za vdelave (izbirno) | `embedding` uvajanje, `text-embedding-3-small` različica `1`, `GlobalStandard`; brez cevovoda za indeksiranje |
| Račun OpenAI za ocenjevanje | `grader` uvajanje, model `gpt-6.1-sol` različica `2026-09-29`, `GlobalStandard`; brez ocenjevalnika |
| AI Search | Prazna storitev; brez indeksa ali dokumentov |
| Shramba | Prazno `documents` in `uploads` vsebniki blobov |
| Cosmos DB | Brezstrežniški račun, `chathistory` zbirka podatkov, `conversations` vsebnik, razdeljen po `/userId`, TTL elementov 30 dni |
| Container Apps | Usmerjevalnik in sprednji del aplikacije delujeta `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` na vratih 80 |
| Key Vault (izbirno) | Prazen trezor z omogočenim RBAC; **brez skrivnosti ali dodelitev vlog** |
| Application Insights / Log Analytics (izbirno) | Zbiranje dnevnikov virov in okolja; brez instrumentacije aplikacije po meri, opozoril ali nadzornih plošč |
| Document Intelligence | Račun ravni S0; brez poteka obdelave dokumentov |

Stari Bing Search v7 je bil upokojljen 11. avgusta 2025 in NI **zagotovljen**.
Nadomestna integracija spletne osnove ni implementirana.

**Ni vključeno:** agenti za stranke/inventar, API za usmerjevalnik `/chat`, frontend klepetalni UI,
sheme iskanja ali skripte za zajem, Azure Container Registry, zasebni končni točki,
upravljane identitete, dodelitve RBAC, samodejni preklop, Front Door, rdeča ekipa
skener, evalvacijski CLI, avtentikacija ali CI/CD.

Sporočilo o uspehu ARM samo potrjuje zagotovitev vira. Ne zagotavlja
funkcionalnosti aplikacije, varnosti, razpoložljivosti ali pripravljenosti za produkcijo.

## Predpogoji in stroški

- Bash (Git Bash/WSL v sistemu Windows) in
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, na voljo kot `python3`, za življenjski cikel modela samo za branje/SKU/kvota
  predhodno preverjanje. Uporablja samo standardno knjižnico Pythona.
- Naročnina z dovoljenji za ustvarjanje vseh navedenih virov.
- Preverite razpoložljivost **vsakega modela/različice/SKU-ja v vsaki izbrani regiji** in
  kvoto za vašo naročnino. Privzete vrednosti so primeri, ne jamstva.
  Oglejte si [razpoložljivost modela](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Izberite namensko skupino virov, ki jo lahko po testiranju izbrišete.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Privzete lokacije: primarna `eastus2`, sekundarna `westus3`, vdelave `francecentral`;
ocenjevalnik privzeto uporablja primarno regijo, razen če `graderLocation` je navedeno.
`--no-multi-region` preskoči račune sekundarne regije in vdelav; ne preskoči
računa ocenjevalnika.

Za iskanje se zaračunava tudi, kadar je zagotovljeno, četudi prazno. Minimalne replike zabojnikov,
redundanca shranjevanja, zahteve/shranjevanje Cosmos DB, modelni tokeni, klici Document Intelligence
in zajem/shranjevanje dnevnikov lahko povečajo stroške. Ni **fiksnega ali preverjenega
mesečnega skupnega zneska**. Natančno ocenite SKU-je v
[kalkulatorju cen Azure](https://azure.microsoft.com/pricing/calculator/) in
nastavite proračun pred uvajanjem.

### Načini uvajanja

Te nastavitve so velikosti virov, **ne certifikati za produkcijo ali SLA**:

| Način | Enote zmogljivosti za klepet / mini / vdelave / grader | Replike usmerjevalnika | Replike frontenda | Stopnja iskanja | Shranjevanje |
|---|---|---|---|---|---|
| minimalno | 10 / 10 / 20 / 5 | 0–3 | 1–2 | osnovno, 1 replika | Standard_LRS |
| standardno | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standardno, 1 replika | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 repliki | Standard_GRS |

Enote zmogljivosti modela so specifične za model/SKU; ne seštevajte jih kot univerzalno TPM
jamstvo. Premium ne omogoča conovno redundantnih Container Apps: to zahteva
dodatno zasnovo omrežja. Basic Search podpira vektorsko iskanje, obpogojeno z
omejitvami storitve; ni inherentno nezdružljivo z vektorji.

`GlobalStandard` obdelava ni omejena na regijo računa. Če imate
zahteve glede lokacije podatkov, izberite podprto regionalno/SKU podatkovnega območja in posodobite
tako uvedbo kot tudi ustrezne predhodne preverbe pred uporabo.

## 🚀 Hitro uvajanje

Najprej preglejte `azuredeploy.json` in `azuredeploy.parameters.json`. Ukazi
spodaj **ustvarijo zaračunljive vire Azure**; niso offline preverjanja.

Iz korena repozitorija:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

Skript uporablja poti glede na svoj imenik, preverja prijavo/orodja/argumente,
zavrne modele, ki za svojo regijo niso navedeni kot splošno dostopni/SKU, ter preveri
skupno zmogljivost modelov primerja z razpoložljivo kvoto, ustvari skupino virov, če
ne obstaja, preveri uvedbo, jo vzpostavi in
prikaže izhode, ki niso skrivni. Ne `jq`, polnjenje podatkov, pridobivanje skrivnosti ali
nastavitev aplikacije po uvedbi ni potrebna in se ne izvaja.

Uporabite `--subscription "$SUBSCRIPTION_ID"` za določanje ciljne naročnine brez spreminjanja
privzetih nastavitev skupnega Azure CLI-ja. Za preverjanje modela samo za branje zaženite
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Njegove regresijske preizkuse brez povezave zaženite z
`python3 -m unittest discover -s . -p "test_*.py"`.

Privzete vrednosti ukazne vrstice skripte preglasijo ustrezne vrednosti v
datoteki parametrov. Uredite datoteko parametrov za nastavitve kot so sekundarne/terciarne
regije; uporabite neposredno CLI uvajanje, če potrebujete poljubne nadzore parametrov:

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

Namestitev lahko traja 15–45 minut ali več in lahko ne uspe zaradi regionalnih kvot ali
omejitev življenjskega cikla modela. Ne ponavljajte slepo: najprej preberite neuspešno operacijo.

## Možnosti konfiguracije

| Parameter | Privzeto v predlogi | Pomen |
|---|---|---|
| `projectName` | Obvezno (`retail` v datoteki parametrov) | 3–10 malih črk/števk |
| `location` | Lokacija skupine virov | Primarna regija (`eastus2` v datoteki parametrov) |
| `secondaryLocation` | `westus3` | Regija računa za mini model |
| `tertiaryLocation` | `francecentral` | Regija računa za vdelave |
| `graderLocation` | Primarna regija | Regija neodvisnega računa ocenjevalnika |
| `environmentName` | `dev` | `dev`, `staging`, ali `prod`; samo ime, ne možnost za varnostno utrjevanje |
| `deploymentMode` | `standard` | SKU/izbira zmogljivosti |
| `enableMultiRegion` | `true` | Dodaj sekundarne račune in račune za vdelave |
| `enableMonitoring` | `true` | Dodaj Insights/delovni prostor in zbiranje dnevnikov okolja |
| `enableSecurity` | `true` | Ustvari samo prazen trezor z omogočenim RBAC |

Zavajajoči parameter `openAiApiVersion` je bil odstranjen: različica API podatkovne ravni
ne nadzoruje različic ARM virov ali modelov. Pari imena/različice modelov
so v `variables.modelDeployments`; preverite jih skupaj z SKU za uvajanje.

## Preverite namestitev

Uporabite ime uvajanja iz izhoda skripte ali `az deployment group list`.
Za neposredno uvajanje zgoraj:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Pričakovano stanje uvajanja `Succeeded`. V primeru napake preglejte podrobnosti napake operacije.
Izhod seznama virov sam po sebi ni zanesljiva kontrola stanja namestitve.

Preizkusite nadomestni znak **root**, ne neobstoječ konec agenta:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Pričakovana stran HTTP 200 hello-world, **ne odziv klepeta**. HTTP napaka
ne šteje kot uspešna verifikacija.

Če želite preizkusiti vse štiri uvedbe modelov z **izključno sintetičnimi vhodi** (plačljivo),
uporabite preverjevalnik smoke testov brez gesla. Vaša prijavljena identiteta potrebuje vlogo za izvajanje sklepanja
na primer **Cognitive Services OpenAI User**, z obsegom, omejenim na nove račune, ali
njihovo namensko skupino. Samo dovoljenje za upravljalno ravnino ne omogoča sklepanja z modelom
Predloga vam te vloge ne dodeli.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

To zaženite iz tega vzorčnega imenika po **večregijski** uvedbi. En
enoregijski hitri začetek namenoma preskoči inventar in vdelave, zato ta
ne more opraviti tega preverjanja s štirimi uvedbami. Nastavite `SUBSCRIPTION_ID` in `RG` zaupno;
njihovih vrednosti ali izpisa uvedbe ne vključujte v repozitorij.

Pričakovano: zaključen pogovor/inventar/ocenjevalnik preveri pozitivno porabo žetonov in
dva končna, neničelna vektorja vdelav z 1,536 dimenzijami. Preverjanje inventarja uporablja
izmišljen izdelek in preveri njegovo SKU-oznako. Preverjevalnik uporablja kratkožive žetone Entra
v pomnilniku, nikoli ne pridobiva ključev API, zavrača preusmeritve in ne
izpisuje končnih točk, identifikatorjev virov, besedila modela ali vrednosti vdelav.

Zahteve Responses nastavijo `store: false`; to ne izklopi veljavnih pravil Azure glede
beleženja storitev ali spremljanja zlorab. Azure prejme sintetične preizkusne
zahteve, pri čemer lahko `GlobalStandard` obdelava poteka zunaj regije računa.
Žetoni za sklepanje se štejejo v omejitev izhoda; nepopoln odgovor pomeni
neuspešno preverjanje, ne pa uspešen preizkus, ki preverja samo HTTP. To so preizkusi delovanja ob uvedbi,
ne pa dokaz, da so implementirani agent, integracija inventarja, cevovod za pridobivanje podatkov
ali preklop v primeru odpovedi med regijami.

## 🔧 Po uvajanju: Naslednji koraki

To je **razvojni seznam nalog**, ne dokončana vaja:

1. Implementirajte overjene agente za stranke/inventar in pogodbo usmerjevalnika.
2. Implementirajte frontend in potrdite njegovo konfiguracijo.
3. Ustvarite in zapolnite iskalni indeks z dimenzijo/profilom, ki ustreza vašemu
   vdelanemu modelu, ter obdelajte napake in posodobitve dokumentov.
4. Ustvarite register in konfigurirajte identiteto/dovoljenja za poteg slike.
5. Zgradite in potisnite resnične slike. Pred testiranjem spremenite vhodne porte in preiskave Container App, da
   bodo ustrezale tem slikam; port 80 tukaj pripada nadomestnim mestom.
6. Konfigurirajte skrivnosti ali upravljane identitete ter vloge s povezanimi območji podatkovne ravni. Ne
   navajajte izmišljenih imen skrivnosti: ta predloga ne ustvarja aplikacijskih skrivnosti.
7. Instrumentirajte aplikacije, konfigurirajte opozorila, preizkusite napake/obnovitve in ocenite
   rezultate z reprezentativno dejansko resnico in človeškim pregledom.

Oglejte si [osnutek arhitekture](../retail-scenario.md) za meje oblikovanja.

## Odpravljanje težav in varnostne meje

- **Model ni na voljo:** posodobite model/različico/SKU in regijo skupaj. Skript
  se ustavi pred ustvarjanjem virov, če življenjskega cikla, SKU-ja ali kvote ni mogoče potrditi.
  Neposredni `az deployment` ukazi obidejo predhodno preverjanje modela v skriptu.
- **Regionalna zmogljivost Search:** `InsufficientResourcesAvailable` se lahko pojavi celo
  po uspešnem preverjanju ARM. Preglejte neuspešno operacijo uvedbe; preverjanja kvot za model
  ne rezervirajo zmogljivosti Search. Uporabite odobreno podprto regijo
  ali poskusite znova šele po spremembi zmogljivosti ter odstranite delno ustvarjene preskusne vire.
- **Spremljanje je onemogočeno:** cilj dnevnika okolja je `none`, ne pa
  neveljavna prazna konfiguracija Log Analytics.
- **Samo nadomestna mesta:** `/chat`, vrednotenje agenta in vnos datotek ne obstajajo.
- **Omrežje/identiteta:** javne končne točke in lokalno preverjanje pristnosti so omogočeni.
  Samo omogočanje RBAC za Key Vault ne ustvari dodelitev vlog ali identitet.
- **Produkcija:** dodajte preverjanje pristnosti, identitete z omejenim obsegom, upravljanje skrivnosti,
  zasebno omrežje, kjer je to primerno, zasnovo razpoložljivosti in operativne preskuse.
  Večregionalni računi modelov sami po sebi ne zagotavljajo preklopa ob odpovedi.

## Čiščenje

Tukaj ni projekta AZD; `azd down` ni ukaz za čiščenje.
Po preverjanju, da skupina vsebuje samo vaše učne vire:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Pričakovano po končani izbrisu: `false`. Soft-izbrisani viri Key Vault in Cognitive Services
lahko ohranijo imena; izbris zahteva ustrezna dovoljenja.
Preverite upravljanje stroškov za morebitne zamujene stroške uporabe.

[Prijavite težavo](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->