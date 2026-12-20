# Infrastrukturni okvir za maloprodajne višeagentne sustave

**Napredni primjer arhitekture — nije radna višeagentna aplikacija.**

[Početna stranica tečaja](../../README.md) ·
[Poglavlje 5](../../docs/chapter-05-multi-agent/README.md) ·
[Arhitektonski nacrt](../retail-scenario.md)

## Što se ovim implementira

Ova mapa sadrži ARM predložak, parametre i Bash skriptu za implementaciju.
Ne postoji **izvorni kod `azure.yaml` ili maloprodajne aplikacije**.

| Resurs | Stvarno stanje nakon dodjele resursa |
|---|---|
| Primarni račun za Azure OpenAI | `chat` implementaciju koja koristi `gpt-6.1-sol` verziju `2026-09-29`, `GlobalStandard` |
| Sekundarni OpenAI račun (neobavezan) | `inventory` implementaciju, model `gpt-5.4-mini` verziju `2026-03-17`, `GlobalStandard` |
| Račun za ugrađivanja (neobavezan) | `embedding` implementaciju, `text-embedding-3-small` verziju `1`, `GlobalStandard`; nema cjevovoda za indeksiranje |
| OpenAI račun za ocjenjivanje | `grader` implementaciju, model `gpt-6.1-sol` verziju `2026-09-29`, `GlobalStandard`; nema evaluatora |
| AI Search | Prazna usluga; nema indeksa ni dokumenata |
| Pohrana | Prazni `documents` i `uploads` blob spremnici |
| Cosmos DB | Račun bez poslužitelja, `chathistory` baza podataka, `conversations` spremnik particioniran prema `/userId`, TTL stavki od 30 dana |
| Container Apps | Usmjerivač i sučelje oboje rade `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` na priključku 80 |
| Key Vault (neobavezan) | Prazan trezor s omogućenim RBAC-om; **nema tajni ni dodjela uloga** |
| Application Insights / Log Analytics (neobavezni) | Prikupljanje zapisnika resursa i okruženja; nema prilagođene instrumentacije aplikacije, upozorenja ni nadzornih ploča |
| Document Intelligence | Račun razine S0; nema tijeka obrade dokumenata |

Legacy Bing Search v7 je povučen 11. kolovoza 2025. i **nije implementiran**.
Nije implementirana zamjena za web-grounding integraciju.

**Nije uključeno:** agenti za korisnike/inventar, router `/chat` API, frontend chat UI,
shema pretraživanja ili skripte za unos, Azure Container Registry, privatne krajnje točke,
upravljane identitete, RBAC dodjele, automatski failover, Front Door, red-team
skener, evaluacijski CLI, autentikacija ili CI/CD.

ARM poruka o uspjehu samo potvrđuje implementaciju resursa. Ne jamči
funkcionalnost aplikacije, sigurnost, dostupnost ili spremnost za produkciju.

## Preduvjeti i troškovi

- Bash (Git Bash/WSL u sustavu Windows) i
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, dostupan kao `python3`, za provjeru životnog ciklusa modela samo za čitanje/SKU/kvote
  provjeru prije pokretanja. Koristi samo Pythonovu standardnu biblioteku.
- Pretplata s dozvolama za stvaranje svih navedenih resursa.
- Provjerite dostupnost **svakog modela/verzije/SKU-a u svakoj odabranoj regiji** i
  kvotu za vašu pretplatu. Zadane vrijednosti su primjeri, a ne jamstvo.
  Pogledajte [dostupnost modela](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Odaberite namjensku grupu resursa koju možete izbrisati nakon testiranja.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Zadane lokacije: primarna `eastus2`, sekundarna `westus3`, embeddings `francecentral`;
grader prema zadanim postavkama koristi primarnu regiju, osim ako `graderLocation` nije navedeno.
`--no-multi-region` preskače sekundarne račune i račune za embeddings; ne preskače
račun ocjenjivača.

Pretraživanje se naplaćuje dok je implementirano iako je prazno. Minimalni broj replika kontejnera,
redundancija skladišta, zahtjevi i skladištenje Cosmos DB-a, tokeni modela, pozivi Document Intelligence
i unos/skladištenje dnevnika mogu dodati troškove. Nema **fiksnog ili potvrđenog
mjesečnog ukupnog troška**. Procijenite točne SKU-ove u
[Azure kalkulatoru cijena](https://azure.microsoft.com/pricing/calculator/) i
postavite budžet prije implementacije.

### Načini implementacije

Ove postavke su veličine resursa, **ne certifikati za produkciju ili SLA**:

| Način | Chat / mini / embedding / grader kapacitetni jedinice | Router replike | Frontend replike | Search sloj | Skladište |
|---|---|---|---|---|---|
| minimalno | 10 / 10 / 20 / 5 | 0–3 | 1–2 | basic, 1 replika | Standard_LRS |
| standardno | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standard, 1 replika | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 replike | Standard_GRS |

Kapacitetne jedinice modela specifične su za model/SKU; nemojte ih zbrajati kao univerzalnu TPM
garanciju. Premium ne omogućuje zona-redundantne Container Apps: to zahtijeva
dodatni mrežni dizajn. Basic Search podržava vektorsko pretraživanje, podložno
ograničenjima usluge; nije inherentno nekompatibilan s vektorima.

`GlobalStandard` obrada nije ograničena na regiju računa. Ako imate
zahtjeve za rezidentnost podataka, odaberite podržani regionalni/SKU podatkovne zone i ažurirajte
i implementaciju i odgovarajuće prethodne provjere prije upotrebe.

## 🚀 Brza implementacija

Najprije pregledajte `azuredeploy.json` i `azuredeploy.parameters.json`. Sljedeće naredbe
**stvaraju naplatljive Azure resurse**; nisu offline provjere.

Iz korijena repozitorija:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

Skripta upotrebljava putanje relativne u odnosu na vlastiti direktorij, provjerava/alate za prijavu/argumente,
odbacuje modele koji nisu navedeni kao općenito dostupni za svoju regiju/SKU, provjerava
ukupni kapacitet modela u odnosu na dostupnu kvotu, stvara grupu resursa ako
ne postoji, provjerava valjanost implementacije, dodjeljuje resurse i
prikazuje izlaze koji ne sadrže tajne. Ne `jq`, popunjavanje podataka, dohvaćanje tajni ni
postavljanje aplikacije nakon implementacije nije potrebno niti se provodi.

Upotrijebite `--subscription "$SUBSCRIPTION_ID"` za odabir pretplate bez promjene
zajedničkih zadanih postavki Azure CLI-ja. Za provjeru modela samo za čitanje pokrenite
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Pokrenite njegove izvanmrežne regresijske testove pomoću
`python3 -m unittest discover -s . -p "test_*.py"`.

Zadane vrijednosti naredbenog retka skripte nadjačavaju odgovarajuće vrijednosti u
datoteci parametara. Uredite datoteku parametara za postavke poput sekundarnih/tercijarnih
regija; koristite izravnu CLI implementaciju ako trebate proizvoljna preklapanja parametara:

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

Implementacija može trajati 15–45 minuta ili duže, i može neuspjeti zbog regionalnih kvota ili
ograničenja životnog ciklusa modela. Nemojte slijepo ponavljati: prvo pročitajte neuspjelu operaciju.

## Opcije konfiguracije

| Parametar | Zadano u predlošku | Značenje |
|---|---|---|
| `projectName` | Obavezno (`retail` u datoteci parametara) | 3–10 malih slova/znamenki |
| `location` | Lokacija grupe resursa | Primarna regija (`eastus2` u datoteci parametara) |
| `secondaryLocation` | `westus3` | Regija računa za mini model |
| `tertiaryLocation` | `francecentral` | Regija računa za ugrađivanja |
| `graderLocation` | Primarna regija | Regija neovisnog računa za ocjenjivanje |
| `environmentName` | `dev` | `dev`, `staging`, ili `prod`; samo naziv, ne prekidač za pojačavanje sigurnosti |
| `deploymentMode` | `standard` | SKU/odabir kapaciteta |
| `enableMultiRegion` | `true` | Dodajte sekundarne račune i račune za ugrađivanja |
| `enableMonitoring` | `true` | Dodajte radni prostor Insights/i prikupljanje zapisnika okruženja |
| `enableSecurity` | `true` | Stvorite samo prazan trezor s omogućenim RBAC-om |

Zavodni `openAiApiVersion` parametar je uklonjen: API verzija ravnine podataka
ne upravlja ARM verzijama resursa ili verzijama modela. Parovi imena/verzije modela
nalaze se u `variables.modelDeployments`; provjerite ih zajedno s implementacijskim SKU-om.

## Provjera implementacije

Koristite ime implementacije iz izlaza skripte ili `az deployment group list`.
Za izravnu implementaciju gore:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Očekivano: stanje implementacije `Succeeded`. Za neuspjeh, pregledajte detalje greške operacije.
Samo izlaz popisa resursa nije pouzdana provjera stanja implementacije.

Testirajte rezervni **root**, a ne nepostojeću krajnju točku agenta:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Očekivano: HTTP 200 hello-world stranica, **ne chat odgovor**. HTTP greška
se ne računa kao uspješna provjera.

Za testiranje svih četiriju implementacija modela koristeći **isključivo sintetičke ulaze** (uz naplatu),
upotrijebite alat za brzu provjeru bez lozinke. Vaš prijavljeni identitet treba ulogu za inferenciju
kao što je **Cognitive Services OpenAI User**, dodijeljenu novim računima ili
njihovoj namjenskoj grupi. Samo dopuštenje na upravljačkoj ravnini ne omogućuje modelsku
inferenciju. Predložak vam ne dodjeljuje tu ulogu.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Pokrenite ovo iz ovog direktorija primjera nakon **višeregijske** implementacije. Brzi početak za
jednu regiju namjerno preskače inventar i ugradnje, pa
ne može proći ovu provjeru s četiri implementacije. Postavite `SUBSCRIPTION_ID` i `RG` kao privatne vrijednosti;
nemojte dodavati njihove vrijednosti ni izlaz implementacije u commit.

Očekivano: dovršen razgovor/inventar/provjere ocjenjivača s pozitivnom potrošnjom tokena i
dva konačna, nenulta vektora za ugradnju dimenzije 1.536. Provjera inventara koristi
izmišljeni proizvod i provjerava njegov SKU. Provjerivač koristi kratkotrajne Entra
tokene u memoriji, nikad ne dohvaća API ključeve, odbija preusmjeravanja i ne
ispisuje krajnje točke, identifikatore resursa, tekst modela ni vrijednosti vektora za ugradnju.

Zahtjevi za Responses postavljaju `store: false`; to ne onemogućuje primjenjiva pravila Azurea o
usluzi, evidentiranju ili praćenju zlouporabe. Azure prima zahtjeve sintetičkog testa
zahtjeve, a `GlobalStandard` obrada se može odvijati izvan regije računa.
Tokeni za razmišljanje ulaze u ograničenje izlaza; nepotpun odgovor predstavlja
neuspjelu provjeru, a ne uspješan test koji provjerava samo HTTP. Ovo su testovi za provjeru ispravnosti implementacije pri uvođenju,
a ne dokaz postojanja implementiranog agenta, integracije s inventarom, procesa dohvaćanja podataka
ili prebacivanja u slučaju kvara između regija.

## 🔧 Nakon implementacije: sljedeći koraci

Ovo je **razvojni zaostatak**, ne završena vježba:

1. Implementirajte autentificirane agente za kupce/inventar i ugovor routera.
2. Implementirajte frontend i validirajte njegovu konfiguraciju.
3. Kreirajte i napunite indeks pretraživanja dimenzijom/profilom koji odgovara vašem
   embedding modelu, i upravljajte neuspjesima i ažuriranjima dokumenata.
4. Kreirajte registar i konfigurirajte identitet/dopuštenja za prikaz slika.
5. Izgradite i gurnite stvarne slike. Promijenite ulazne portove i sonde Container App-a da
   odgovaraju tim slikama prije testiranja; port 80 ovdje pripada rezervnim mjestima.
6. Konfigurirajte tajne ili upravljane identitete i uloge na razini ravnine podataka. Ne
   referirajte zamišljena imena tajni: ovaj predložak ne stvara aplikacijske tajne.
7. Instrumentirajte aplikacije, konfigurirajte upozorenja, testirajte neuspjehe/oporavak i procijenite
   rezultate s reprezentativnom stvarnom istinom i ljudskom recenzijom.

Pogledajte [dijagram arhitekture](../retail-scenario.md) za granice dizajna.

## Rješavanje problema i sigurnosne granice

- **Model nije dostupan:** ažurirajte model/verziju/SKU i regiju zajedno. Skripta
  zaustavlja se prije stvaranja resursa ako nije moguće potvrditi životni ciklus, SKU ili kvotu.
  Izravne `az deployment` naredbe zaobilaze prethodnu provjeru modela u skripti.
- **Regionalni kapacitet usluge Search:** `InsufficientResourcesAvailable` može se pojaviti čak
  i nakon uspješne provjere ARM-a. Pregledajte neuspjelu operaciju implementacije; što se tiče modela,
  provjere kvote ne rezerviraju kapacitet usluge Search. Upotrijebite odobrenu podržanu regiju
  ili pokušajte ponovno tek nakon promjene kapaciteta te uklonite djelomično stvorene testne resurse.
- **Nadzor onemogućen:** odredište zapisnika okruženja jest `none`, a ne
  neispravna prazna konfiguracija usluge Log Analytics.
- **Samo rezervirana mjesta:** `/chat`, evaluacija agenta i unos datoteka ne postoje.
- **Mreža/identitet:** javne krajnje točke i lokalna autentifikacija omogućene su.
  Samo uključivanje RBAC-a za Key Vault ne stvara dodjele uloga ni identitete.
- **Produkcija:** dodajte autentifikaciju, identitete ograničenog opsega, upravljanje tajnama,
  privatno umrežavanje gdje je prikladno, planiranje dostupnosti i operativna testiranja.
  Sami računi modela u više regija ne osiguravaju prebacivanje u slučaju kvara.

## Čišćenje

Ovdje nema AZD projekta; `azd down` nije naredba za čišćenje.
Nakon provjere da grupa sadrži samo vaše resurse za učenje:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Očekivano nakon završetka brisanja: `false`. Soft-obrisani resursi Key Vault-a i Cognitive Services
mogu zadržati imena; čišćenje zahtijeva odgovarajuća dopuštenja.
Provjerite Cost Management za odgođene troškove korištenja.

[Prijavite problem](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->