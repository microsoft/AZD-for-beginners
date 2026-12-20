# Brezgeselski klepet Azure OpenAI

Ta vmesni primer ustvari **namenski račun Microsoft Foundry, projekt
in uvedbo modela**, nato pa v vašem računalniku zažene vmesnik ukazne vrstice za klepet v Pythonu. Uporablja
prijavo z Microsoft Entra in OpenAI **v1 Responses API**. Ne potrebujete ključa API-ja, gesla,
skrivnosti v Key Vaultu ali gostovane aplikacije za klepet.

Privzeto je `gpt-6.1-sol`, različica `2026-09-29`, `GlobalStandard`, zmogljivost 10.
Katalog modelov Azure je to različico navajal kot `GenerallyAvailable` v regiji East US 2
10. decembra 2026. Razpoložljivost in kvote so odvisne od vaše naročnine. Preverite
trenutni katalog in [smernice glede življenjskega cikla modela](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
pred uvedbo; ne izberite zastarelih ali umaknjenih različic.

## Kaj se boste naučili

- Vzpostavite izoliran projekt Foundry in model z azd/Bicep.
- Prijavljeni identiteti dodelite `Cognitive Services OpenAI User` dostop.
- Uporabite samodejno osveževanje žetonov, ne da bi poverilnice shranjevali v aplikaciji.
- Zgodovino pogovorov hranite lokalno, porabo pa interpretirajte, ne da bi si izmišljali stroške.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Predpogoji

Uporabite trenutno stabilno različico [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(preverjeno pri izdaji: **1.40.2**), Azure CLI in Python **3.11+**. Račun, ki izvaja
uvajanje, mora imeti dovoljenje za ustvarjanje virov Foundry, uvedb modelov in
dodelitev vlog. Sklepanje uporablja prijavljeno identiteto, ne pa zgolj dovoljenj za upravljanje virov
samih.

```bash
azd auth login
az login
azd version
az version
```

Izberite predvideno naročnino za vsako orodje. Ne kopirajte žetonov ali podatkov o računu
v izvorno kodo, posnetke zaslona, poročila o težavah ali opise PR-jev.

## Zagotovite in zaženite

V korenu repozitorija inicializirajte okolje vzorca:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Pred sprejetjem preglejte spremembe virov in dodelitev vlog. Ni
aplikacijskih storitev v `azure.yaml`; `azd provision` ustvari infrastrukturo.
Projekt se imenuje `chat-learning` v novo ustvarjenem računu.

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

Pričakovano: prikažeta se ime modela in omejitev žetonov, nato pa `You:`. Zahtevajte
kratko pozdravno sporočilo. Uspešen odgovor vključuje besedilo in neničelno število žetonov.
SDK uporablja `DefaultAzureCredential` in samodejno osvežuje žetone.
Preverjanje pristnosti z lokalnim ključem je v računu onemogočeno.

Ukazi: `stats`, `clear`, in `quit`/`exit`. `clear` odstrani zgodovino pogovora
vendar ohrani skupne podatke o uporabi seje. Zahteve določajo `store=False`; aplikacija
svojo zgodovino hrani samo v pomnilniku. To ne zagotavlja, da na strani storitve ni
beleženja ali hranjenja podatkov: preglejte pravilnike storitve o ravnanju s podatki.

## Konfiguracija in stroški

| Spremenljivka med izvajanjem | Pomen |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Obvezna končna točka vira HTTPS, brez poti API |
| `AZURE_OPENAI_MODEL` | Ime uvedbe; privzeto `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Proračun izhodnih žetonov, vključno z razmišljanjem; privzeto 4096, razpon 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Izbirna cena v USD na 1.000 vhodnih žetonov |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Izbirna cena v USD na 1.000 izhodnih žetonov |

Nastavite **obe** ceni ali pa nobene. Brez njiju CLI prikaže `not configured`,
ne pa zavajajoče ocene v višini nič dolarjev. Cen se nikoli ne sklepa na podlagi imena uvedbe.
Konfigurirane ocene ne upoštevajo popustov za predpomnjene vhode, SKU/regije
razlik, ponovnih poskusov ali davkov; preverite [trenutne cene](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

Če želite izbrati drug trenutno razpoložljiv model, spremenite `openAIModelName`, `openAIModelVersion`,
in `openAICapacity` v `infra/main.bicep`, preverite življenjski cikel kataloga/SKU/kvoto in
znova omogočite. Spremenljivka modela med izvajanjem izbere samo obstoječo uvedbo.
Vzorec namenoma izpušča temperaturo, ki je ne podpira vsak
model za sklepanje. Uporablja `max_output_tokens` namesto zastarelega `max_tokens`.

## Preverite in odpravite težave

```bash
python -m unittest discover -s tests -p "test_*.py"
```

To so simulirani regresijski testi, ne dokaz delovanja sklepanja v oblaku. Preverite delovanje sklepanja v živo
tako, da po vzpostavitvi okolja zaženete CLI. Kontekst preizkusite tako, da ga prosite, naj si zapomni
`cedar`, nato pa vprašate, katero besedo ste navedli. Natančno besedilo odgovora modela se lahko razlikuje.

- **403:** preverite prijavljenega najemnika in `Cognitive Services OpenAI User` vlogo;
  uveljavitev novih dodelitev vlog lahko traja več minut.
- **404:** preverite končno točko, ime uvedbe, stanje modela in izbrano okolje.
- **429:** počakajte in preverite regionalno kvoto. Neuspešne poteze niso shranjene v lokalno zgodovino.
- **Nepopoln odgovor:** povečajte proračun izhodnih žetonov ali preverite filtre vsebine.
- **Dolg pogovor:** uporabite `clear`; vzorec ne skrajša konteksta.

Javni končni priključki so omogočeni za učenje. Preden zgradite gostovano storitev, dodajte avtentikacijo aplikacije in omrežne
kontrole, vrednotenje, spremljanje in trajno shranjevanje.
Ta projekt ne uvaja agentov, samodejnega preklopa ob odpovedi ali utrjevanja za produkcijsko okolje.

## Čiščenje

V tem vzorčnem imeniku pred potrditvijo preglejte natančne vire:

```bash
azd down
```

**Selitev:** starejše revizije so ustvarile račun OpenAI, ki temelji na ključu API, in Key
Vault. Ta revizija ustvari drugačen račun brez gesla/topologijo projekta.
Uporabite **novo okolje**, nato ločeno preglejte in odstranite morebitno staro okolje;
postopna ponovna uvedba ne izbriše samodejno skrivnosti starega trezorja/skrivnosti.

[API v1 in avtentikacija](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Kazalo primerov](../README.md) · [Domača stran tečaja](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->