# Paroolivaba Azure OpenAI vestlus

See kesktaseme näidis loob **eraldi Microsoft Foundry konto, projekti,
ning mudelijuurutuse**, seejärel käivitab sinu arvutis Pythoni vestluse CLI. See kasutab
Microsoft Entra sisselogimist ja OpenAI **v1 Responses API-t**. API-võtit, parooli,
Key Vaulti saladust ega hostitud vestlusrakendust pole vaja.

Vaikimisi on `gpt-6.1-sol`, versioon `2026-09-29`, `GlobalStandard`, mahutavusega 10.
Azure'i mudelikataloogi andmetel oli see versioon `GenerallyAvailable` piirkonnas East US 2
10. detsembril 2026. Saadavus ja kvoodid sõltuvad teie tellimusest. Kontrollige
kehtivat kataloogi ja [mudeli elutsükli juhiseid](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
enne juurutamist; ärge valige aegunud või kasutuselt kõrvaldatud versioone.

## Mida õpid

- Loo azd abil eraldatud Foundry projekt ja mudel/Bicep.
- Anna sisselogitud identiteedile `Cognitive Services OpenAI User` juurdepääs.
- Kasuta automaatset tokenite värskendamist ilma rakenduses mandaate salvestamata.
- Hoia vestluste ajalugu kohalikuna ja tõlgenda kasutust ilma kulusid välja mõtlemata.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Eeltingimused

Kasuta uusimat stabiilset [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(kontrollitud versioon: **1.40.2**), Azure CLI ja Python **3.11+**. Juurutust teostav konto
peab saama luua Foundry ressursse, mudelijuurutusi ja
rollimääranguid. Järelduste tegemisel kasutatakse sisselogitud identiteeti, mitte ainult ressursihalduse
õigusi.

```bash
azd auth login
az login
azd version
az version
```

Vali iga tööriista jaoks sobiv tellimus. Ära kopeeri tokeneid ega konto
andmeid lähtekoodi, ekraanipiltidesse, probleemiraportitesse ega PR-i kirjeldustesse.

## Varusta ja käivita

Lähtestage näidise keskkond hoidla juurkataloogist:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Vaadake enne nõustumist üle ressursi- ja rollimäärangute muudatused. Puuduvad
rakendusteenused asukohas `azure.yaml`; `azd provision` loob taristu.
Projekti nimi on `chat-learning` äsja loodud konto piires.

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

Oodatud: kuvatakse mudeli nimi ja tokenite limiit, millele järgneb `You:`. Paluge
lühikest tervitust. Edukas vastus sisaldab teksti ja nullist suuremat tokenite arvu.
SDK kasutab `DefaultAzureCredential` ning värskendab tokenid automaatselt.
Kontol on kohaliku võtmega autentimine keelatud.

Käsud: `stats`, `clear`, ja `quit`/`exit`. `clear` eemaldab vestluse ajaloo
kuid säilitab seansi kasutuse koondandmed. Päringud määravad `store=False`; rakendus
säilitab oma ajalugu ainult mälus. See ei taga, et teenuse poolel ei toimu
logimist ega säilitamist: vaadake üle oma teenuse andmekäitluspõhimõtted.

## Konfiguratsioon ja kulud

| Käitusaegne muutuja | Tähendus |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Nõutav HTTPS-i ressursi lõpp-punkt ilma API-teeta |
| `AZURE_OPENAI_MODEL` | Juurutuse nimi; vaikeväärtus `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Väljundi eelarve koos arutluskäiguga; vaikeväärtus 4096, vahemik 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Valikuline USD-hind 1000 sisendtokeni kohta |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Valikuline USD-hind 1000 väljundtokeni kohta |

Määra **mõlemad** hinnad või ära määra kumbagi. Ilma nendeta teatab CLI `not configured`,
mitte eksitavat null dollarit maksvat hinnangut. Hinnamäärasid ei tuletata kunagi juurutuse
nimest. Konfigureeritud hinnangutes ei arvestata vahemällu salvestatud sisendi allahindlusi ega SKU/piirkondade
erinevusi, korduskatseid ega makse; kontrolli [kehtivaid hindu](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

Teise praeguse mudeli valimiseks muutke `openAIModelName`, `openAIModelVersion`,
ja `openAICapacity` failis `infra/main.bicep`, kontrollige kataloogi elutsüklit/SKU/kvooti ning
juurutage mudel uuesti. Käitusaja mudelimuutuja valib ainult olemasoleva juurutuse.
Näidis jätab temperatuuri teadlikult välja, kuna kõik
arutlusmudelid seda ei toeta. See kasutab `max_output_tokens` mitte pärand- `max_tokens`.

## Kontrollimine ja tõrkeotsing

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Need on simuleeritud regressioonitestid, mitte tõend pilves toimuva inferentsi kohta. Kontrolli reaalset inferentsi
käivitades CLI pärast ettevalmistamist. Testi konteksti, paludes sellel meelde jätta
`cedar`, seejärel küsi, millise sõna sa sellele andsid. Mudeli täpne sõnastus varieerub.

- **403:** kontrolli sisselogitud rentnikku ja `Cognitive Services OpenAI User` rolli;
  uute rollimäärangute jõustumine võib võtta mitu minutit.
- **404:** kontrolli lõpp-punkti, juurutuse nime, mudeli olekut ja valitud keskkonda.
- **429:** oota ja kontrolli piirkondlikku kvooti. Ebaõnnestunud voorud ei jõua kohalikku ajalukku.
- **Mittetäielik vastus:** suurenda väljundtokenite eelarvet või kontrolli sisufiltreid.
- **Pikk vestlus:** kasuta `clear`; näidis ei kärbi konteksti.

Õppimiseks on avalikud lõpp-punktid lubatud. Enne majutatud teenuse loomist lisage rakenduse autentimine ja võrgu
kontrollid, hindamine, jälgimine ning püsisalvestus.
See projekt ei juuruta agente, automaatset tõrkesiiret ega tootmiskeskkonna turvatugevdamist.

## Puhastamine

Vaadake enne kinnitamist sellest näidiskataloogist pärit täpsed ressursid üle:

```bash
azd down
```

**Migratsioon:** varasemad versioonid lõid API-võtmepõhise OpenAI konto ja Key
Vaulti. See versioon loob teistsuguse, paroolivaba konto/projektitopoloogia.
Kasuta **uut keskkonda**, seejärel vaata kõik vanad keskkonnad eraldi üle ja eemalda need;
astmeline kordusjuurutus ei kustuta vana hoidla/saladusi.

[v1 API ja autentimine](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Näidete register](../README.md) · [Kursuse avaleht](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->