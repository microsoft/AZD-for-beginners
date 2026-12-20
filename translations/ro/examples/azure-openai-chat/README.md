# Chat Azure OpenAI fără parolă

Acest exemplu intermediar creează un **cont Microsoft Foundry dedicat, un proiect
și o implementare de model**, apoi rulează o interfață CLI de chat în Python pe mașina ta. Aceasta utilizează
autentificarea Microsoft Entra și API-ul **Responses v1 de la OpenAI**. Nu este necesară nicio cheie API, parolă,
secret din Key Vault sau aplicație de chat găzduită.

Valoarea implicită este `gpt-6.1-sol`, versiunea `2026-09-29`, `GlobalStandard`, capacitate 10.
Catalogul de modele Azure a raportat această versiune ca `GenerallyAvailable` în East US 2
la 10 decembrie 2026. Disponibilitatea și cotele depind de abonamentul dvs. Verificați
catalogul actual și [recomandările privind ciclul de viață al modelului](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
înainte de implementare; nu selectați versiuni depreciate sau retrase.

## Ce vei învăța

- Provisionați un proiect Foundry izolat și un model cu azd/Bicep.
- Acordați identității autentificate `Cognitive Services OpenAI User` acces.
- Folosiți reîmprospătarea automată a tokenului fără a salva acreditările în aplicație.
- Păstrați local istoricul conversațiilor și interpretați utilizarea fără a inventa costuri.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Cerințe prealabile

Folosiți versiunea stabilă curentă [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(versiunea verificată: **1.40.2**), Azure CLI și Python **3.11+**. Contul care efectuează
implementarea trebuie să aibă permisiunea de a crea resurse Foundry, implementări de modele și
atribuiri de roluri. Inferența folosește identitatea autentificată, nu doar permisiunile de gestionare a resurselor
.

```bash
azd auth login
az login
azd version
az version
```

Selectați abonamentul dorit pentru fiecare instrument. Nu copiați tokenuri sau detalii de cont
în codul sursă, capturi de ecran, rapoarte de incidente sau descrieri ale PR-urilor.

## Furnizați și rulați

Din rădăcina depozitului, inițializați mediul exemplului:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Examinați modificările resurselor și ale atribuirilor de roluri înainte de a accepta. Nu există
servicii de aplicație în `azure.yaml`; `azd provision` creează infrastructura.
Proiectul se numește `chat-learning` în cadrul contului nou creat.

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

Așteptat: apar numele modelului și limita de tokenuri, urmate de `You:`. Solicitați un
salut scurt. Un răspuns reușit include text și un număr nenul de tokenuri.
SDK-ul folosește `DefaultAzureCredential` și reîmprospătează automat tokenurile.
Autentificarea cu cheie locală este dezactivată pentru acest cont.

Comenzi: `stats`, `clear`, și `quit`/`exit`. `clear` elimină istoricul conversației
dar păstrează totalurile de utilizare ale sesiunii. Solicitările stabilesc `store=False`; aplicația
își păstrează istoricul doar în memorie. Acest lucru nu garantează absența, la nivelul serviciului, a activităților de
înregistrare sau păstrare: consultați politicile serviciului privind prelucrarea datelor.

## Configurație și costuri

| Variabilă de execuție | Semnificație |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Endpoint HTTPS obligatoriu pentru resursă, fără o cale API |
| `AZURE_OPENAI_MODEL` | Numele implementării; implicit `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Bugetul de ieșire, inclusiv raționamentul; implicit 4096, intervalul 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Tarif opțional în USD per 1.000 de tokenuri de intrare |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Tarif opțional în USD per 1.000 de tokenuri de ieșire |

Setează **ambele** prețuri sau niciuna. Fără ele, CLI raportează `not configured`,
nu o estimare înșelătoare de zero dolari. Tarifele nu sunt deduse niciodată dintr-o implementare
numele. Estimările configurate nu țin cont de reducerile pentru intrările din cache, SKU/regiune
diferențe, reîncercări sau taxe; verifică [prețurile actuale](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

Pentru a selecta un alt model curent, modificați `openAIModelName`, `openAIModelVersion`,
și `openAICapacity` în `infra/main.bicep`, verificați ciclul de viață al catalogului/SKU/cota și
reprovisionați. O variabilă de model de execuție selectează doar o implementare existentă.
Exemplul omite în mod deliberat temperatura, care nu este acceptată de fiecare
model de raționament. Utilizează `max_output_tokens` în locul variantei vechi `max_tokens`.

## Verificare și depanare

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Acestea sunt teste de regresie simulate, nu dovezi ale inferenței în cloud. Verificați inferența live
rulând CLI-ul după configurare. Testați contextul cerându-i să rețină
`cedar`, apoi întrebați ce cuvânt i-ați furnizat. Formularea exactă a modelului variază.

- **403:** verificați tenantul în care v-ați autentificat și `Cognitive Services OpenAI User` rolul;
  noile atribuiri de roluri pot avea nevoie de câteva minute pentru a se propaga.
- **404:** verificați endpointul, numele implementării, starea modelului și mediul selectat.
- **429:** așteptați și verificați cota regională. Interacțiunile eșuate nu sunt incluse în istoricul local.
- **Răspuns incomplet:** măriți bugetul de tokenuri pentru ieșire sau inspectați filtrele de conținut.
- **Conversație lungă:** folosiți `clear`; exemplul nu trunchiază contextul.

Punctele finale publice sunt activate în scop didactic. Adăugați autentificarea aplicației, controale pentru rețea
de control, evaluare, monitorizare și persistență înainte de a crea un serviciu găzduit.
Acest proiect nu implementează agenți, comutarea automată în caz de defecțiune sau măsuri de consolidare pentru producție.

## Curățare

Din acest director de exemple, verifică resursele exacte înainte de confirmare:

```bash
azd down
```

**Migrare:** versiunile mai vechi au creat un cont OpenAI bazat pe cheie API și Key
Vault. Această revizie creează o topologie diferită, fără parolă, a contului/proiectului.
Folosiți un **mediu nou**, apoi examinați și eliminați separat orice mediu vechi;
o redistribuire incrementală nu șterge automat seiful vechi/secretele.

[API-ul v1 și autentificarea](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Indexul exemplelor](../README.md) · [Pagina principală a cursului](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->