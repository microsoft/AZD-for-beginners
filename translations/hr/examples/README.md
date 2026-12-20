# Primjeri — Izvor na engleskom i Azure uzorci

Ovo su uzorci za učenje, a ne aplikacije certificirane za produkciju. Pročitajte
preduvjete, ograničenja, troškove i upute za čišćenje svakog primjera prije
pokretanja naredbi. Dostupnost i kvote Azurea morate provjeriti u svojoj pretplati.

- [Početna stranica tečaja](../README.md)
- [Instalacija](../docs/chapter-01-foundation/installation.md)
- [Rješavanje problema](../docs/chapter-07-troubleshooting/common-issues.md)

## Što zapravo postoji lokalno

Postoje **četiri uzorka aplikacija** i **jedna infrastruktura za podizanje**:

| Primjer | Lokalna implementacija | Fokus učenja | Razina |
|---|---|---|---|
| [Jednostavan Flask API](../../../examples/container-app/simple-flask-api) | Flask CRUD API, Dockerfile, Bicep, `azure.yaml` | Implementacija spremnika, probe, zapisnici | Početna |
| [Mikroservisi s dvije usluge](../../../examples/container-app/microservices) | Node.js pristupnik i Pythonova usluga proizvoda samo za čitanje, Dockerfileovi, Bicep, `azure.yaml` | Interna HTTPS komunikacija, neovisno skaliranje | Srednja |
| [Aplikacija baze podataka](../../../examples/database-app) | Flask API za čitanje, Azure SQL, App Service, Bicep, `azure.yaml` | Povezivanje sa SQL-om, inicijalizacija, zapisnici | Srednja |
| [Razgovor uz Azure OpenAI](../../../examples/azure-openai-chat) | Lokalni Python CLI, Foundry račun bez lozinke/projekt/model Bicep, samo infrastruktura `azure.yaml` | Provjera autentičnosti Entra, v1 Responses, povijest razgovora | Srednja |
| [Maloprodajna infrastruktura](../../../examples/retail-multiagent-arm-template) | ARM predložak, parametri, Bash skripta za implementaciju; **samo spremnici hello-world** | Infrastruktura za buduću aplikaciju s više agenata | Napredna |

Scenarij [maloprodaje](retail-scenario.md) je **arhitektonski nacrt**, a ne
potpuna implementacija više-agenta. Nema koda za maloprodajnog agenta, sučelja za chat,
API-ja rutera, podatkovnog pipelinesa za pretraživanje, CLI-ja za evaluaciju, automatskog failovera
ili produkcijskog osnaživanja. Sve to mora biti dizajnirano, izgrađeno i testirano zasebno.

Pregled [mikrousloga](microservices/README.md) vodi do pokretljivog
uzorka s dvije usluge; to nije još jedan direktorij za implementaciju.

## Što je validirano

Ovaj [zapis o validaciji od 10. prosinca 2026.](VALIDATION.md) navodi točne provjere
za svaku lokalnu aplikaciju koja koristi azd 1.40.2. One uključuju stvarne HTTP provjere,
pozive modela bez lozinke, postojanost podataka u SQL-u i provjere upravljanog identiteta te
telemetriju između servisa gdje je implementirana. Aplikacija za razgovor ostaje
lokalni CLI koji poziva Azure, a ne hostirana web-aplikacija.

Retail ima potvrde uspješnog zaključivanja za inventar i generiranja vektorskih ugradnji, ali njegov
potpuni kostur za više regija i dalje je blokiran, a nije isporučena funkcionalna aplikacija agenta.
Uspješno prolazi i potpuna izrada slike dev-containera, uz dokumentirano
zadano ograničenje mrežnog pristupa paketima nakon stvaranja. Tretirajte izgradnju iz izvornog koda, izradu slike
kao različite rezultate od provjere aktivne usluge i potpune implementacije na Azureu.

## Preporučeni put učenja

1. Implementirajte Flask API i provjerite `/health` i CRUD operacije.
2. Implementirajte aplikaciju baze podataka i potvrdite njenih pet unaprijed unesenih proizvoda.
3. Implementirajte uzorak s dvije usluge i provjerite zahtjeve s gatewaya do proizvoda.
4. Nabavite chat resurse i pokrenite interaktivni CLI **lokalno**.
5. Proučite maloprodajni nacrt nakon završetka radnih primjera.

Predvidite otprilike 30–60 minuta po svakom uzorku aplikacije uključujući potrebne preduvjete i
provjeru. Implementacija maloprodaje je zaseban razvojni projekt, ne
radionica od 30 minuta. Čitanje njene arhitekture traje oko 2–3 sata; implementacija
i spremnost za produkciju mogu potrajati znatno duže od ilustrativnih
80–120 sati razvoja navedenih u vodiču.

## Brzi početak

Iz korijena repozitorija, za prvi uzorak kontejnera:

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Očekivano: HTTP 200 i JSON koji sadrži `"status": "healthy"`.
Potreban je pokrenut Docker za lokalnu izgradnju kontejnera.

Za chat slijedite [README za chat](azure-openai-chat/README.md): upotrijebite
`azd provision`, učitajte netajne izlazne podatke za krajnju točku/implementaciju, prijavite se pomoću
Azure CLI, instalirajte `src/requirements.txt`i pokrenite `python src/chat.py`.
Ne postoji hostana usluga za chat niti API ključ koji treba dohvatiti.

Za maloprodaju koristite [ARM vodič](retail-multiagent-arm-template/README.md).
On nema `azure.yaml` i **se ne implementira niti briše** pomoću `azd up`/`azd down`.

## Troškovi i ograničenja

- Sve implementacije stvaraju naplaćive Azure resurse. Skaliranje na nulu odnosi se samo na
  računsku snagu aplikacije; ne uklanja troškove registra, baze podataka, spremišta, pretraživanja ili zapisa.
- Točne cijene ovise o regiji, valuti, prometu, modelu/SKU i zadržavanju podataka.
  Koristite [Azure kalkulator cijena](https://azure.microsoft.com/pricing/calculator/)
  prije implementacije i konfigurirajte budžet u Azure Cost Managementu.
- Flask CRUD podaci su u memoriji, ograničeni na jednog radnika i najviše jednu repliku po
  zadanim postavkama. Nestaju pri ponovnom pokretanju ili skaliranju na nulu. Ovo nije trajna pohrana.
- Mikrousługa proizvoda izlaže samo GET endpointove. Nema usluge za narudžbe, korisnike,
  baze podataka, Service Bus, implementaciju u C# ili Go.
- Application Insights resursi ne instrumentiraju automatski svaku aplikaciju.
  Provjerite svaki primjer za stvarni emitirani telemetry.
- Primjeri ne sadrže autentikaciju aplikacije. Dodajte identitet, autorizaciju,
  trajnu pohranu, mrežne kontrole, testove i operativne procedure prije produkcije.

## Vanjski Azure primjeri — klonirajte zasebno

Ove poveznice upućuju na zasebne repozitorije, **ne lokalne primjere**.
Njihovi održavatelji su odgovorni za upute za postavljanje, implementaciju, ovisnosti i troškove.

| Primjer | Fokus |
|---|---|
| [Node.js + MongoDB todo](https://github.com/Azure-Samples/todo-nodejs-mongo) | Node.js aplikacija s bazom podataka |
| [C# + SQL todo](https://github.com/Azure-Samples/todo-csharp-sql) | C# i Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | Statični frontend s C# funkcijama i SQL-om |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Python serverless aplikacija |
| [Container Apps store API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | Kontejnerizirani backend trgovine |
| [AI chat quickstart](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI chat aplikacija |
| [AI agents quickstart](https://github.com/Azure-Samples/get-started-with-ai-agents) | Agenti aplikacija |
| [Search + OpenAI demo](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG s pretraživanjem i citatima |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | Primjer konverzacijskog AI |
| [Java on Container Apps](https://github.com/Azure-Samples/java-on-aca) | Java mikrousluge |

**Status uzvodnih izvora provjeren je 10. prosinca 2026.:** četiri `todo-*` repozitorija
i `contoso-chat` u ovoj tablici su **arhivirani**. Zadržite ih samo kao povijesne
reference, a ne kao trenutačne početne točke za implementaciju. Ostalih pet repozitorija
nisu arhivirani. Prikvačeni [naknadni zapis](VALIDATION.md#external-source-pins-and-validation-scope)
bilježi 11 dovršenih provjera izgradnje komponenti/i testiranja od ukupno 20, uključujući alternativne javne prijenose paketa
Devet jedinica ostaje blokirano; nijedna od ovih vanjskih
aplikacija nije dobila novu implementaciju na Azureu tijekom ove revizije.

Otkrijte više projekata u [AZD galeriji predložaka](https://azure.github.io/awesome-azd/).
Nemojte pretpostavljati da vanjski projekt podržava `azd` bez provjere aktualnog README-a.

## Struktura repozitorija

```text
examples/
├── azure-openai-chat/               # Local CLI + model infrastructure
├── container-app/
│   ├── simple-flask-api/            # Single Flask API
│   └── microservices/               # Gateway + read-only product service
├── database-app/                    # Flask + Azure SQL on App Service
├── microservices/README.md          # Navigation to the canonical example
├── retail-multiagent-arm-template/  # Infrastructure scaffold only
└── retail-scenario.md               # Architecture blueprint
```

Nema zajedničkog `configurations/`, `scripts/` ili direktorija za testove kojeg ovaj indeks obećava.
Stvarne datoteke i opcionalne ideje za proširenje identificirane su u svakom vodiču.

## Čišćenje

Za četiri AZD uzorka, pokrenite ovo **iz direktorija odabranog uzorka**:

```bash
azd down
```

Pregledajte upit za brisanje. Za maloprodajno okruženje izbrišite samo namjensku grupu resursa
koju ste stvorili, prema uputama u njezinu ARM vodiču. Provjerite Azure Cost Management
nakon čišćenja; podaci o naplati mogu stići kasnije. Provjerite je li brisanje dovršeno,
a ne samo poslano. Nemojte uklanjati ponovno upotrijebljene projekte Foundry ni trajno izbrisati
stavke koje su prethodno meko izbrisane bez zasebne provjere vlasništva i izričitog odobrenja.

## Doprinos

Uključite izvorni kod, infrastrukturu, konfiguraciju postavljanja, korake za verificiranje i
ograničenja, kao i upute za čišćenje kod svakog primjera aplikacije.
Izričito označite materijale koji se odnose samo na arhitekturu i nepotpune isječke.
Ne tvrdite da je spremno za produkciju bez testova postavljanja, funkcionalnosti i rada.

[Često postavljana pitanja](../resources/faq.md) · [Vodič za učenje](../resources/study-guide.md) ·
[Prijavite problem](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->