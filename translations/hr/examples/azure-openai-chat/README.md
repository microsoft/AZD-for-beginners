# Azure OpenAI chat bez lozinke

Ovaj primjer srednje razine stvara **namjenski Microsoft Foundry račun, projekt,
i implementaciju modela**, a zatim pokreće Python CLI za chat na vašem računalu. Koristi
prijavu putem Microsoft Entra i OpenAI **v1 Responses API**. Ne trebate API ključ, lozinku,
tajnu iz Key Vaulta ni hostiranu aplikaciju za chat.

Zadano je `gpt-6.1-sol`, verzija `2026-09-29`, `GlobalStandard`, kapacitet 10.
Azure katalog modela prijavio je ovu verziju kao `GenerallyAvailable` u East US 2
10. prosinca 2026. Dostupnost i kvote ovise o vašoj pretplati. Provjerite
trenutačni katalog i [smjernice za životni ciklus modela](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
prije implementacije; nemojte odabrati zastarjele ili povučene verzije.

## Što ćete naučiti

- Izradite izolirani projekt Foundry i model pomoću azd/Bicepa.
- Dodijelite prijavljenom identitetu `Cognitive Services OpenAI User` pristup.
- Koristite automatsko osvježavanje tokena bez spremanja vjerodajnica u aplikaciji.
- Čuvajte povijest razgovora lokalno i tumačite potrošnju bez izmišljanja troškova.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Preduvjeti

Upotrijebite najnoviju stabilnu verziju [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
((provjerena verzija: **1.40.2**), Azure CLI i Python **3.11+**. Račun koji obavlja
implementaciju mora imati dopuštenje za stvaranje resursa Foundry, implementacija modela i
dodjela uloga. Zaključivanje koristi identitet prijavljenog korisnika, a ne oslanja se samo na
dozvole za upravljanje resursima.

```bash
azd auth login
az login
azd version
az version
```

Odaberite odgovarajuću pretplatu za svaki alat. Nemojte kopirati tokene ili podatke o računu
u izvorni kod, snimke zaslona, prijave problema ili opise PR-ova.

## Omogućite i pokrenite

Iz korijena repozitorija inicijalizirajte okruženje primjera:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Pregledajte promjene resursa i dodjele uloga prije prihvaćanja. Nema
aplikacijskih usluga u `azure.yaml`; `azd provision` stvara infrastrukturu.
Projekt se zove `chat-learning` unutar novostvorenog računa.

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

Očekivano: prikazuju se naziv modela i ograničenje broja tokena, nakon čega slijedi `You:`.
kratak pozdrav. Uspješan odgovor uključuje tekst i broj tokena veći od nule.
SDK upotrebljava `DefaultAzureCredential` i automatski osvježava tokene.
Autentifikacija lokalnim ključem onemogućena je na računu.

Naredbe: `stats`, `clear`, i `quit`/`exit`. `clear` uklanja povijest razgovora
ali zadržava ukupne statistike upotrebe sesije. Zahtjevi postavljaju `store=False`; aplikacija
čuva svoju povijest samo u memoriji. To ne jamči da usluga ništa ne
bilježi niti zadržava: pregledajte pravila svoje usluge o postupanju s podacima.

## Konfiguracija i troškovi

| Varijabla izvođenja | Značenje |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Obvezna HTTPS krajnja točka resursa, bez API putanje |
| `AZURE_OPENAI_MODEL` | Naziv implementacije; zadano `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Ograničenje izlaza, uključujući razmišljanje; zadano 4096, raspon 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Neobavezna cijena u USD-u za 1.000 ulaznih tokena |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Neobavezna cijena u USD-u za 1.000 izlaznih tokena |

Postavite **obje** cijene ili nijednu. Bez njih CLI prikazuje `not configured`,
a ne obmanjujuću procjenu od nula dolara. Tarife se nikad ne izvode iz implementacijskog
naziva. Konfigurirane procjene ne uzimaju u obzir popuste za ulaz iz predmemorije, SKU/regije
razlike, ponovne pokušaje ni poreze; provjerite [aktualne cijene](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

Za odabir drugog trenutačnog modela promijenite `openAIModelName`, `openAIModelVersion`,
i `openAICapacity` u `infra/main.bicep`provjerite životni ciklus kataloga/SKU/kvotu, a zatim
ponovno dodijelite resurse. Varijabla modela tijekom izvođenja samo odabire postojeću implementaciju.
Primjer namjerno izostavlja temperaturu, koju ne podržava svaki
model za zaključivanje. Upotrebljava `max_output_tokens` umjesto zastarjelog `max_tokens`.

## Provjera i otklanjanje poteškoća

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Ovo su simulirani regresijski testovi, a ne dokaz zaključivanja u oblaku. Provjerite zaključivanje uživo
pokretanjem CLI-ja nakon dodjele resursa. Testirajte kontekst tako da zatražite da zapamti
`cedar`, a zatim pitajte koju ste riječ naveli. Točna formulacija modela može se razlikovati.

- **403:** provjerite tenant s kojim ste prijavljeni i `Cognitive Services OpenAI User` ulogu;
  Može proći nekoliko minuta dok se nove dodjele uloga ne primijene.
- **404:** provjerite krajnju točku, naziv implementacije, status modela i odabrano okruženje.
- **429:** pričekajte i provjerite regionalnu kvotu. Neuspjele interakcije ne ulaze u lokalnu povijest.
- **Nedovršen odgovor:** povećajte proračun izlaznih tokena ili provjerite filtre sadržaja.
- **Dug razgovor:** upotrijebite `clear`; ogledni primjer ne skraćuje kontekst.

Javne krajnje točke omogućene su za učenje. Dodajte autentifikaciju aplikacije, mrežne
kontrole, evaluaciju, nadzor i trajnu pohranu prije izrade hostane usluge.
Ovaj projekt ne implementira agente, automatsko prebacivanje u slučaju kvara ni sigurnosno ojačavanje za produkciju.

## Čišćenje

Iz ovog oglednog direktorija pregledajte točne resurse prije potvrde:

```bash
azd down
```

**Migracija:** starije su verzije stvorile OpenAI račun temeljen na API ključu i Key
Vault. Ova revizija stvara drukčiji račun bez lozinke/i topologiju projekta.
Upotrijebite **novo okruženje**, a zatim zasebno pregledajte i uklonite svako staro okruženje;
inkrementalna ponovna implementacija ne briše automatski stare trezorske/tajne.

[v1 API i autentifikacija](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Kazalo primjera](../README.md) · [Početna stranica tečaja](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->