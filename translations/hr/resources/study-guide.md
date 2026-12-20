# Vodič za učenje – sveobuhvatni ciljevi učenja

**Navigacija kroz put učenja**
- **📚 Početna stranica tečaja**: [AZD za početnike](../README.md)
- **📖 Počnite učiti**: [Poglavlje 1: Osnove i brzi početak](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Praćenje napretka**: [Završetak tečaja](../README.md#-course-completion--certification)

## Uvod

Ovaj sveobuhvatni vodič za učenje sadržava strukturirane ciljeve učenja, ključne pojmove, praktične vježbe i materijale za procjenu koji će vam pomoći da ovladate alatom Azure Developer CLI (azd). Upotrijebite ovaj vodič za praćenje napretka i provjeru jeste li obradili sve ključne teme.

## Ciljevi učenja

Po završetku ovog vodiča za učenje moći ćete:
- Ovladati svim temeljnim i naprednim konceptima alata Azure Developer CLI
- Razviti praktične vještine implementacije i upravljanja aplikacijama na Azureu
- Steći samopouzdanje u otklanjanju poteškoća i optimizaciji implementacija
- Razumjeti prakse implementacije spremne za produkciju i sigurnosna pitanja

## Ishodi učenja

Nakon što dovršite sve odjeljke ovog vodiča za učenje, moći ćete:
- Dizajnirati, implementirati i upravljati cjelovitim arhitekturama aplikacija pomoću alata azd
- Primijeniti sveobuhvatne strategije nadzora, sigurnosti i optimizacije troškova
- Samostalno otklanjati složene probleme implementacije
- Izrađivati prilagođene predloške i doprinositi zajednici azd

## Struktura učenja u 8 poglavlja

Upotrijebite [zapisnik provjere uzorka s datumom](../examples/VALIDATION.md) uz
ovaj vodič. Osnovna prosinačka verzija je **azd 1.40.2**; paketa Foundry
**minimalna verzija 1.37.0** nije tvrdnja o najnovijoj verziji. Dimni test mala je provjera
stvarne pokrenute usluge, primjerice njezina zdravstvenog odgovora. Uspješna izgradnja
sama po sebi ne dokazuje da je usluga implementirana ili da radi.

Započnite s [putem učenja lokalne aplikacije](../examples/README.md#recommended-learning-path).
Upotrijebite generirane ulazne podatke i provjeru autentičnosti identitetom Microsoft Entra, a ne spremljene API
ključeve ni stvarne podatke korisnika. Maloprodajni kostur i vanjski projekti imaju
zasebna ograničenja implementacije, mreže paketa i implementacije; koristite njihove
zabilježene dokaze pri odabiru vježbe, umjesto da pretpostavite kako je svaki primjer
spreman za neizmijenjeno pokretanje.

### Poglavlje 1: Osnove i brzi početak (1. tjedan)
**Trajanje**: 75–120 minuta, uključujući prvu implementaciju | **Složenost**: ⭐

#### Ciljevi učenja
- Razumjeti osnovne koncepte i terminologiju alata Azure Developer CLI
- Uspješno instalirati i konfigurirati AZD na razvojnoj platformi
- Implementirati prvu aplikaciju pomoću postojećeg predloška
- Učinkovito se snalaziti u sučelju naredbenog retka AZD

#### Ključni pojmovi koje treba usvojiti
- Struktura i komponente projekta AZD (azure.yaml, infra/, src/)
- Tijekovi rada implementacije temeljeni na predlošcima
- Osnove konfiguracije okruženja
- Upravljanje grupama resursa i pretplatama

#### Praktične vježbe
1. **Provjera instalacije**: Instalirajte AZD i provjerite pomoću `azd version`
2. **Prva implementacija**: Implementirajte [lokalni Flask API](../../../examples/container-app/simple-flask-api) i provjerite njegove zdravstvene odgovore i CRUD odgovore; nemojte počinjati od arhiviranih predložaka todo
3. **Postavljanje okruženja**: Konfigurirajte prve varijable okruženja
4. **Istraživanje resursa**: Pregledajte implementirane resurse na portalu Azure
5. **Razvojno okruženje**: Provjerite `azd version` u [razvojnom spremniku](../docs/chapter-01-foundation/dev-containers.md); razlikujte uspjeh izgradnje slike od postavljanja nakon stvaranja i interaktivnog pokretanja
6. **Provjera čišćenja**: Pregledajte `azd down` za odabrano okruženje i potvrdite da njegovi resursi nestanu; nemojte automatski čistiti ni brisati projekte koji se ponovno koriste

#### Pitanja za provjeru znanja
- Koje su temeljne komponente projekta AZD?
- Kako inicijalizirati novi projekt iz predloška?
- Koja je razlika između `azd up` i `azd deploy`?
- Kako upravljati većim brojem okruženja pomoću AZD-a?

---

### Poglavlje 2: Razvoj s umjetnom inteligencijom na prvom mjestu (2. tjedan)
**Trajanje**: 4–5 sati, uključujući radionicu | **Složenost**: ⭐⭐

#### Ciljevi učenja
- Integrirati usluge Microsoft Foundryja u tijekove rada AZD
- Upotrijebiti GA `microsoft.foundry` paket s AZD 1.37.0+ za razvoj agenata u oblaku
- Implementirati i konfigurirati aplikacije s umjetnom inteligencijom
- Razumjeti RAG (generiranje prošireno dohvaćanjem) obrasce implementacije
- Upravljati implementacijama modela umjetne inteligencije i njihovim skaliranjem

#### Ključni pojmovi koje treba usvojiti
- Integracija usluge Microsoft Foundry Models i upravljanje API-jima
- Konfiguracija AI Searcha i vektorsko indeksiranje
- Strategije implementacije modela i planiranje kapaciteta
- Nadzor aplikacija umjetne inteligencije i optimizacija performansi
- Local Agent Inspector nasuprot tragovima u oblaku, implementaciji izvornog koda i sredstvima za evaluaciju u sustavu kontrole verzija

#### Praktične vježbe
1. **Čavrljanje bez lozinke**: Slijedite upute za [lokalni CLI za čavrljanje](../../../examples/azure-openai-chat) za dodjelu njegovih namjenskih resursa i provjeru sintetičkog odgovora i povijesti razgovora
2. **Neobavezni projekt RAG**: Pregledajte [plan implementacije Search + OpenAI](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) prije indeksiranja generiranih dokumenata; izgradnja slike pozadinskog sustava ne potvrđuje ispravnost cijele aplikacije
3. **Konfiguracija modela**: Postavite više modela umjetne inteligencije za različite namjene
4. **Nadzor umjetne inteligencije**: Implementirajte Application Insights za radna opterećenja umjetne inteligencije
5. **Agent u oblaku GA**: Slijedite upute za [agenta u oblaku](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); usporedite lokalne odgovore s odgovorima u oblaku, pregledajte rezultat evaluacije i provjerite tko je odgovoran za čišćenje

#### Pitanja za provjeru znanja
- Kako konfigurirati usluge Microsoft Foundry Models u predlošku AZD?
- Koje su ključne komponente arhitekture RAG?
- Kako upravljati kapacitetom i skaliranjem modela umjetne inteligencije?
- Koje su mjerne vrijednosti nadzora važne za aplikacije umjetne inteligencije?
- Koja su proširenja obuhvaćena u `microsoft.foundry`, i zašto se evaluacije instaliraju zasebno?
- Zašto lokalni testovi agenata i dalje uzrokuju troškove za modele na Azureu?
- Što `azd down` ostavlja za sobom kada ponovno upotrijebite postojeći projekt Foundry?
- Zašto ispravan rad lokalnog CLI-ja za čavrljanje ne dokazuje da je implementirana aplikacija agenta u oblaku ili RAG?

---

### Poglavlje 3: Konfiguracija i provjera autentičnosti (3. tjedan)
**Trajanje**: 90–150 minuta, uključujući vježbu integracije | **Složenost**: ⭐⭐

#### Ciljevi učenja
- Ovladati strategijama konfiguracije i upravljanja okruženjem
- Primijeniti sigurne obrasce provjere autentičnosti i upravljani identitet
- Organizirati resurse primjenom odgovarajućih pravila imenovanja
- Konfigurirati implementacije u više okruženja (dev, staging, prod)

#### Ključni pojmovi koje treba usvojiti
- Hijerarhija okruženja i prednost konfiguracije
- Upravljani identitet i provjera autentičnosti glavnog računala usluge
- Integracija s Key Vaultom za upravljanje tajnama
- Upravljanje parametrima specifičnima za okruženje

#### Praktične vježbe
1. **Postavljanje više okruženja**: Konfigurirajte okruženja dev, staging i prod
2. **Sigurnosna konfiguracija**: Primijenite provjeru autentičnosti upravljanim identitetom
3. **Upravljanje tajnama**: Integrirajte Azure Key Vault za osjetljive podatke
4. **Upravljanje parametrima**: Izradite konfiguracije specifične za okruženje

#### Pitanja za provjeru znanja
- Kako konfigurirati različita okruženja pomoću AZD-a?
- Koje su prednosti upravljanog identiteta u odnosu na glavne račune usluge?
- Kako sigurno upravljati tajnama aplikacije?
- Kakva je hijerarhija konfiguracije u AZD-u?

---

### Poglavlje 4: Infrastruktura kao kod i implementacija (4.–5. tjedan)
**Trajanje**: 2–3 sata čitanja; odvojite dodatno vrijeme za implementaciju | **Složenost**: ⭐⭐⭐

#### Ciljevi učenja
- Izrađivati i prilagođavati infrastrukturne predloške Bicep
- Primijeniti napredne obrasce i tijekove rada implementacije
- Razumjeti strategije dodjele resursa
- Dizajnirati skalabilne arhitekture s više usluga

- Implementirati aplikacije u spremnicima pomoću usluga Azure Container Apps i AZD


#### Ključni pojmovi koje treba usvojiti
- Struktura predložaka Bicep i najbolje prakse
- Ovisnosti resursa i redoslijed implementacije
- Datoteke parametara i modularnost predložaka
- Prilagođene kuke i automatizacija implementacije
- Obrasci implementacije aplikacija u spremnicima (brzi početak, produkcija, mikrousluge)

#### Praktične vježbe
1. **Izrada prilagođenog predloška**: Izradite predložak aplikacije s više usluga
2. **Ovladavanje alatom Bicep**: Izradite modularne infrastrukturne komponente koje se mogu ponovno upotrebljavati
3. **Automatizacija implementacije**: Implementirajte kuke prije/i nakon implementacije
4. **Dizajn arhitekture**: Implementirajte složenu arhitekturu mikrousluga
5. **Implementacija aplikacije u spremniku**: Implementirajte [jednostavni Flask API](../../../examples/container-app/simple-flask-api) i [primjere arhitekture mikrousluga](../../../examples/container-app/microservices) pomoću AZD-a

#### Pitanja za provjeru znanja
- Kako izraditi prilagođene predloške Bicep za AZD?
- Koje su najbolje prakse za organizaciju infrastrukturnog koda?
- Kako upravljati ovisnostima resursa u predlošcima?
- Koji obrasci implementacije podržavaju ažuriranja bez prekida rada?

---

### Poglavlje 5: Rješenja s više agenata umjetne inteligencije (6.–7. tjedan)
**Trajanje**: 2–3 sata | **Složenost**: ⭐⭐⭐⭐

#### Ciljevi učenja
- Dizajnirati i implementirati arhitekture s više agenata umjetne inteligencije
- Orkestrirati koordinaciju i komunikaciju agenata
- Utvrdite implementacijski i nadzorni rad potreban prije produkcije
- Razumjeti specijalizaciju agenata i obrasce tijeka rada
- Integrirati mikrousluge u spremnicima kao dio rješenja s više agenata

#### Ključni pojmovi koje treba usvojiti
- Obrasci arhitekture s više agenata i načela dizajna
- Komunikacijski protokoli agenata i tijek podataka
- Strategije uravnoteženja opterećenja i skaliranja za agente umjetne inteligencije
- Nadzor sustava s više agenata u produkciji
- Komunikacija između usluga u okruženjima sa spremnicima

#### Praktične vježbe
1. **Pregled maloprodajne arhitekture**: Analizirajte maloprodajni nacrt i utvrdite koje komponente aplikacije treba implementirati prije implementacije
2. **Dizajn agenata**: Opišite ponašanje agenata Customer i Inventory kao implementacijski posao; maloprodajni spremnici ne sadržavaju kod agenata
3. **Skaliranje arhitekture**: Izradite nacrt testova uravnoteženja opterećenja i prebacivanja u slučaju pogreške umjesto da pretpostavite kako su već dostupni
4. **Nadzor produkcije**: Definirajte zahtjeve za nadzor i upozoravanje; dodjela resursa za Application Insights ne instrumentira aplikaciju
5. **Integracija mikrousluga**: Proširite primjer [arhitekture mikrousluga](../../../examples/container-app/microservices) kako biste podržali tijekove rada temeljene na agentima
6. **Neobvezna provjera modela**: Pregledajte maloprodajni [sintetički alat za provjeru izvođenja zaključivanja](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) nakon zasebno odobrene dodjele resursa; potrebne su sve četiri implementacije, a zaključivanje modela nije test agenta od početka do kraja

#### Pitanja za provjeru znanja
- Kako dizajnirati učinkovite obrasce komunikacije između agenata?
- Koja su ključna pitanja pri skaliranju radnih opterećenja agenata umjetne inteligencije?
- Kako nadzirati i otklanjati poteškoće u sustavima s više agenata umjetne inteligencije?
- Koji produkcijski obrasci osiguravaju pouzdanost agenata umjetne inteligencije?

---

### Poglavlje 6: Provjera valjanosti i planiranje prije implementacije (8. tjedan)
**Trajanje**: 2–4 sata čitanja; odvojite dodatno vrijeme za prilagođeni laboratorijski rad | **Složenost**: ⭐⭐

#### Ciljevi učenja
- Provesti sveobuhvatno planiranje kapaciteta i provjeru resursa
- Odabrati optimalne Azure SKU-ove radi isplativosti
- Primijeniti automatizirane provjere prije pokretanja i validaciju
- Planirati implementacije uz strategije optimizacije troškova

#### Ključni pojmovi koje treba usvojiti
- Kvote resursa Azurea i ograničenja kapaciteta
- Kriteriji odabira SKU-ova i optimizacija troškova
- Automatizirane skripte za provjeru valjanosti i testiranje
- Planiranje implementacije i procjena rizika

#### Praktične vježbe
1. **Analiza kapaciteta**: Analizirajte zahtjeve za resurse svojih aplikacija
2. **Optimizacija SKU-ova**: Usporedite i odaberite isplative razine usluga
3. **Automatizacija provjere valjanosti**: Implementirajte skripte za provjeru prije implementacije
4. **Planiranje troškova**: Izradite procjene troškova i proračune za implementaciju

#### Pitanja za provjeru znanja
- Kako provjeriti kapacitet Azurea prije implementacije?
- Koji čimbenici utječu na odluke o odabiru SKU-a?
- Kako automatizirati provjeru valjanosti prije implementacije?
- Koje strategije pomažu optimizirati troškove implementacije?
- Zašto provjera valjanosti ARM-a i dostupna kvota modela mogu proći, a da usluga ipak odbije dodjelu resursa?
- Što učiniti kada Azure prijavi ograničenje dodjele resursa na razini računa, a ne nedostatak kapaciteta?

---

### Poglavlje 7: Otklanjanje poteškoća i uklanjanje pogrešaka (9. tjedan)
**Trajanje**: 1–1,5 sati | **Složenost**: ⭐⭐

#### Ciljevi učenja
- Razviti sustavne pristupe otklanjanju pogrešaka pri implementacijama AZD
- Riješiti uobičajene probleme implementacije i konfiguracije
- Otklanjati probleme specifične za umjetnu inteligenciju i probleme s performansama
- Primijeniti nadzor i upozoravanje za proaktivno otkrivanje problema

#### Ključni pojmovi koje treba usvojiti
- Dijagnostičke tehnike i strategije zapisivanja
- Uobičajeni obrasci pogrešaka i njihova rješenja
- Nadzor performansi i optimizacija
- Postupci odgovora na incidente i oporavka

#### Praktične vježbe
1. **Dijagnostičke vještine**: Vježbajte na namjerno pokvarenim implementacijama
2. **Analiza zapisnika**: Učinkovito koristite Azure Monitor i Application Insights
3. **Podešavanje performansi**: Optimizirajte aplikacije sa slabim performansama
4. **Postupci oporavka**: Implementirajte sigurnosno kopiranje i oporavak od katastrofe
5. **Sigurno postupanje u slučaju pogreške**: Uklonite privatne dijagnostičke podatke; ako postoji ograničenje dodjele resursa na strani usluge, zaustavite se i obratite se podršci za Azure umjesto da pokušavate zaobići ograničenje promjenom identiteta, regije ili API-ja

#### Pitanja za provjeru znanja
- Koji su najčešći neuspjesi implementacije AZD?
- Kako otkloniti poteškoće s provjerom autentičnosti i dozvolama?
- Koje strategije nadzora pomažu spriječiti probleme u produkciji?
- Kako optimizirati performanse aplikacija na Azureu?

---

### Poglavlje 8: Produkcijski i poslovni obrasci (10.–11. tjedan)
**Trajanje**: 2–3 sata | **Složenost**: ⭐⭐⭐⭐

#### Ciljevi učenja
- Primijeniti strategije implementacije poslovne razine
- Dizajnirati sigurnosne obrasce i okvire usklađenosti
- Uspostaviti nadzor, upravljanje i upravljanje troškovima
- Izraditi skalabilne CI/CD kanale integrirane s AZD-om
- Primijeniti najbolje prakse za produkcijske implementacije aplikacija u spremnicima (sigurnost, nadzor, troškovi, CI/CD)

#### Ključni pojmovi koje treba usvojiti
- Zahtjevi za poslovnu sigurnost i usklađenost
- Okviri upravljanja i primjena pravila
- Napredni nadzor i upravljanje troškovima
- CI/CD integracija i automatizirani kanali implementacije
- Strategije plavo-zelene implementacije i kanarskog izdanja za radna opterećenja u spremnicima

#### Praktične vježbe
1. **Poslovna sigurnost**: Primijenite sveobuhvatne sigurnosne obrasce
2. **Okvir upravljanja**: Postavite Azure Policy i upravljanje resursima
3. **Napredni nadzor**: Izradite nadzorne ploče i automatizirano upozoravanje
4. **CI/CD integracija**: Izradite automatizirane kanale implementacije
5. **Aplikacije Container Apps u produkciji**: Primijenite sigurnost, nadzor i optimizaciju troškova na [Arhitektura mikrousluga](../../../examples/container-app/microservices) primjer

#### Pitanja za procjenu
- Kako implementirati sigurnost na razini poduzeća u implementacijama AZD-a?
- Koji obrasci upravljanja osiguravaju usklađenost i kontrolu troškova?
- Kako osmisliti skalabilni nadzor za produkcijske sustave?
- Koji obrasci za CI/CD najbolje funkcioniraju s tijekovima rada AZD-a?

#### Ciljevi učenja
- Razumjeti osnove i ključne koncepte Azure Developer CLI-ja
- Uspješno instalirati i konfigurirati azd u razvojnom okruženju
- Izvršiti prvu implementaciju pomoću postojećeg predloška
- Kretati se strukturom projekta azd i razumjeti njegove ključne komponente

#### Ključni koncepti koje treba usvojiti
- Predlošci, okruženja i usluge
- Struktura konfiguracije azure.yaml
- Osnovne naredbe azd-a (init, up, down, deploy)
- Načela infrastrukture kao koda
- Autentikacija i autorizacija u Azureu

#### Praktične vježbe

**Vježba 1.1: Instalacija i postavljanje**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**Vježba 1.2: Prva implementacija**
```text
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
```

**Vježba 1.3: Analiza strukture projekta**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Pitanja za samoprocjenu
1. Koja su tri temeljna koncepta arhitekture azd-a?
2. Koja je svrha datoteke azure.yaml?
3. Kako okruženja pomažu u upravljanju različitim ciljnim lokacijama implementacije?
4. Koje metode autentikacije možete koristiti s azd-om?
5. Što se događa kada prvi put pokrenete `azd up` ?

---

## Praćenje napretka i okvir za procjenu
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**Vježba 2.2: Napredna konfiguracija**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**Vježba 2.3: Sigurnosna konfiguracija**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Pitanja za samoprocjenu
1. Kako azd određuje prednost varijabli okruženja?
2. Što su kuke za implementaciju i kada ih treba koristiti?
3. Kako konfigurirati različite SKU-ove za različita okruženja?
4. Koje su sigurnosne implikacije različitih metoda autentikacije?
5. Kako upravljati tajnama i osjetljivim konfiguracijskim podacima?

### Modul 3: Implementacija i dodjela resursa (4. tjedan)

#### Ciljevi učenja
- Usvojiti tijekove rada implementacije i najbolje prakse
- Razumjeti infrastrukturu kao kod pomoću predložaka Bicep
- Implementirati složene arhitekture s više usluga
- Optimizirati performanse i pouzdanost implementacije

#### Ključni koncepti koje treba usvojiti
- Struktura predložaka i moduli Bicep
- Ovisnosti među resursima i redoslijed
- Strategije implementacije (blue-green, postupna ažuriranja)
- Implementacije u više regija
- Migracije baza podataka i upravljanje podacima

#### Praktične vježbe

**Vježba 3.1: Prilagođena infrastruktura**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Vježba 3.2: Aplikacija s više usluga**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Vježba 3.3: Integracija baze podataka**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Pitanja za samoprocjenu
1. Koje su prednosti korištenja Bicepa umjesto ARM predložaka?
2. Kako upravljati migracijama baza podataka u implementacijama azd-a?
3. Koje strategije postoje za implementacije bez zastoja?
4. Kako upravljati ovisnostima među uslugama?
5. Što treba uzeti u obzir pri implementacijama u više regija?

### Modul 4: Provjera valjanosti prije implementacije (5. tjedan)

#### Ciljevi učenja
- Implementirati sveobuhvatne provjere prije implementacije
- Usvojiti planiranje kapaciteta i provjeru valjanosti resursa
- Razumjeti odabir SKU-ova i optimizaciju troškova
- Izgraditi automatizirane cjevovode za provjeru valjanosti

#### Ključni koncepti koje treba usvojiti
- Kvote i ograničenja resursa Azurea
- Kriteriji odabira SKU-a i utjecaj na troškove
- Automatizirane skripte i alati za provjeru valjanosti
- Metodologije planiranja kapaciteta
- Testiranje i optimizacija performansi

#### Praktične vježbe

**Vježba 4.1: Planiranje kapaciteta**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**Vježba 4.2: Provjera prije pokretanja**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**Vježba 4.3: Optimizacija SKU-a**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Pitanja za samoprocjenu
1. Koji bi čimbenici trebali utjecati na odluke o odabiru SKU-a?
2. Kako provjeriti dostupnost resursa Azurea prije implementacije?
3. Koje su ključne komponente sustava za provjere prije pokretanja?
4. Kako procijeniti i kontrolirati troškove implementacije?
5. Koji je nadzor ključan za planiranje kapaciteta?

### Modul 5: Otklanjanje poteškoća i uklanjanje pogrešaka (6. tjedan)

#### Ciljevi učenja
- Usvojiti sustavne metodologije otklanjanja poteškoća
- Razviti stručnost u uklanjanju pogrešaka u složenim problemima implementacije
- Implementirati sveobuhvatan nadzor i upozoravanje
- Izraditi postupke odgovora na incidente i oporavka

#### Ključni koncepti koje treba usvojiti
- Uobičajeni obrasci neuspjele implementacije
- Tehnike analize i korelacije zapisnika
- Nadzor i optimizacija performansi
- Otkrivanje sigurnosnih incidenata i odgovor na njih
- Oporavak od katastrofe i kontinuitet poslovanja

#### Praktične vježbe

**Vježba 5.1: Scenariji otklanjanja poteškoća**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Vježba 5.2: Implementacija nadzora**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**Vježba 5.3: Odgovor na incidente**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Pitanja za samoprocjenu
1. Koji je sustavni pristup otklanjanju poteškoća pri implementacijama azd-a?
2. Kako povezati zapisnike iz više usluga i resursa?
3. Koji su pokazatelji nadzora najvažniji za rano otkrivanje problema?
4. Kako implementirati učinkovite postupke oporavka od katastrofe?
5. Koje su ključne komponente plana odgovora na incidente?

### Modul 6: Napredne teme i najbolje prakse (7.–8. tjedan)

#### Ciljevi učenja
- Implementirati obrasce implementacije na razini poduzeća
- Usvojiti integraciju CI/CD-a i automatizaciju
- Razviti prilagođene predloške i pridonositi zajednici
- Razumjeti napredne zahtjeve sigurnosti i usklađenosti

#### Ključni koncepti koje treba usvojiti
- CI/Obrasci integracije cjevovoda CD
- Razvoj i distribucija prilagođenih predložaka
- Upravljanje i usklađenost na razini poduzeća
- Napredne konfiguracije umrežavanja i sigurnosti
- Optimizacija performansi i upravljanje troškovima

#### Praktične vježbe

**Vježba 6.1: Integracija CI/CD-a**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Vježba 6.2: Razvoj prilagođenog predloška**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Vježba 6.3: Implementacija na razini poduzeća**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Pitanja za samoprocjenu
1. Kako integrirati azd u postojeće tijekove rada CI/CD-a?
2. Što treba uzeti u obzir pri razvoju prilagođenih predložaka?
3. Kako implementirati upravljanje i usklađenost u implementacijama azd-a?
4. Koje su najbolje prakse za implementacije na razini poduzeća?
5. Kako učinkovito pridonositi zajednici azd?

## Praktični projekti

### Projekt 1: Osobna portfeljna web-stranica
**Složenost**: Početna  
**Trajanje**: 1–2 tjedna

Izradite i implementirajte osobnu portfeljnu web-stranicu koristeći:
- Hosting statičke web-stranice na Azure Storageu
- Konfiguraciju prilagođene domene
- Integraciju CDN-a za globalne performanse
- Automatizirani cjevovod implementacije

**Rezultati**:
- Funkcionalna web-stranica implementirana na Azureu
- Prilagođeni predložak azd za implementaciju portfeljnih stranica
- Dokumentaciju postupka implementacije
- Analizu troškova i preporuke za optimizaciju

### Projekt 2: Aplikacija za upravljanje zadacima
**Složenost**: Srednja  
**Trajanje**: 2–3 tjedna

Izradite cjelovitu aplikaciju za upravljanje zadacima s:
- Sučeljem React implementiranim u App Service
- Pozadinskim API-jem Node.js s autentikacijom
- Bazom podataka PostgreSQL s migracijama
- Nadzorom Application Insights

**Rezultati**:
- Cjelovitom aplikacijom s autentikacijom korisnika
- Shema baze podataka i skripte za migraciju
- Nadzorne ploče i pravila upozoravanja
- Konfiguracijom implementacije za više okruženja

### Projekt 3: Platforma za e-trgovinu temeljena na mikrouslugama
**Složenost**: Napredna  
**Trajanje**: 4–6 tjedana

Osmislite i implementirajte platformu za e-trgovinu temeljenu na mikrouslugama:
- Više API usluga (katalog, narudžbe, plaćanja, korisnici)
- Integracija reda poruka sa Service Busom
- Predmemorija Redis za optimizaciju performansi
- Sveobuhvatno zapisivanje i nadzor

**Referentni primjer**: Pogledajte [Arhitektura mikrousluga](../../../examples/container-app/microservices) za ogledni primjer učenja s dvije usluge i vodič za implementaciju. Redovi čekanja, trajna pohrana, autentikacija, obrada plaćanja i priprema za produkciju zasebni su projektni zadaci.

**Rezultati**:
- Cjelovita arhitektura mikrousluga
- Obrasci komunikacije među uslugama
- Testiranje i optimizacija performansi
- Sigurnosna implementacija spremna za produkciju

## Procjena i certifikacija

### Provjere znanja

Nakon svakog modula riješite ove provjere:

**Procjena za modul 1**: Osnovni koncepti i instalacija
- Pitanja s višestrukim izborom o temeljnim konceptima
- Praktični zadaci instalacije i konfiguracije
- Jednostavna vježba implementacije

**Procjena za modul 2**: Konfiguracija i okruženja
- Scenariji upravljanja okruženjima
- Vježbe otklanjanja poteškoća s konfiguracijom
- Implementacija sigurnosne konfiguracije

**Procjena za modul 3**: Implementacija i dodjela resursa
- Izazovi u osmišljavanju infrastrukture
- Scenariji implementacije više usluga
- Vježbe optimizacije performansi

**Procjena za modul 4**: Provjera valjanosti prije implementacije
- Studije slučaja planiranja kapaciteta
- Scenariji optimizacije troškova
- Implementacija cjevovoda za provjeru valjanosti

**Procjena za modul 5**: Otklanjanje poteškoća i uklanjanje pogrešaka
- Vježbe dijagnosticiranja problema
- Zadaci implementacije nadzora
- Simulacije odgovora na incidente

**Procjena za modul 6**: Napredne teme
- CI/Dizajn cjevovoda CD
- Razvoj prilagođenih predložaka
- Scenariji arhitekture poduzeća

### Završni projekt

Osmislite i implementirajte cjelovito rješenje koje pokazuje ovladanost svim konceptima:

**Zahtjevi**:
- Arhitektura aplikacije s više razina
- Više okruženja za implementaciju
- Sveobuhvatan nadzor i upozoravanje
- Implementacija sigurnosti i usklađenosti
- Optimizacija troškova i ugađanje performansi
- Cjelovita dokumentacija i priručnici za rad

**Kriteriji vrednovanja**:
- Kvaliteta tehničke implementacije
- Potpunost dokumentacije
- Poštivanje sigurnosnih načela i najboljih praksi
- Optimizacija performansi i troškova
- Učinkovitost otklanjanja poteškoća i nadzora

## Resursi za učenje i reference

### Službena dokumentacija
- [Dokumentacija za Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Dokumentacija za Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)

### Resursi zajednice
- [Galerija predložaka AZD](https://azure.github.io/awesome-azd/)
- [GitHub organizacija Azure-Samples](https://github.com/Azure-Samples)
- [GitHub repozitorij Azure Developer CLI-ja](https://github.com/Azure/azure-dev)

### Okruženja za vježbanje
- [Besplatni račun za Azure](https://azure.microsoft.com/free/)
- [Besplatna razina Azure DevOpsa](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Dodatni alati
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Proširenje Azure Tools](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Preporuke za raspored učenja

### Učenje s punim radnim vremenom (8 tjedana)
- **1.–2. tjedan**: Moduli 1–2 (Početak rada, konfiguracija)
- **3.–4. tjedan**: Moduli 3–4 (Implementacija, provjera prije implementacije)
- **5.–6. tjedan**: Moduli 5–6 (Otklanjanje poteškoća, napredne teme)
- **7.–8. tjedan**: Praktični projekti i završna procjena

### Učenje uz nepuno radno vrijeme (16 tjedana)
- **1.–4. tjedan**: Modul 1 (Početak rada)
- **5.–7. tjedan**: Modul 2 (Konfiguracija i okruženja)
- **8.–10. tjedan**: Modul 3 (Implementacija i dodjela resursa)
- **11.–12. tjedan**: Modul 4 (Provjera valjanosti prije implementacije)
- **13.–14. tjedan**: Modul 5 (Otklanjanje poteškoća i uklanjanje pogrešaka)
- **15.–16. tjedan**: Modul 6 (Napredne teme i procjena)

---

## Praćenje napretka i okvir za procjenu

### Popis za provjeru dovršetka poglavlja

Pratite napredak u svakom poglavlju pomoću ovih mjerljivih ishoda:

#### 📚 Poglavlje 1: Osnove i brzi početak
- [ ] **Instalacija dovršena**: AZD je instaliran i provjeren na vašoj platformi
- [ ] **Prva implementacija**: Predložak todo-nodejs-mongo uspješno je implementiran
- [ ] **Postavljanje okruženja**: Konfigurirane su prve varijable okruženja
- [ ] **Kretanje po resursima**: Istraženi su implementirani resursi na portalu Azure
- [ ] **Ovladavanje naredbama**: Dobro poznajete osnovne naredbe AZD-a

#### 🤖 Poglavlje 2: Razvoj uz AI na prvom mjestu  
- [ ] **Implementacija predloška AI-ja**: Predložak azure-search-openai-demo uspješno je implementiran
- [ ] **Implementacija RAG-a**: Konfigurirano je indeksiranje i dohvaćanje dokumenata
- [ ] **Konfiguracija modela**: Postavljeno je više AI modela za različite namjene
- [ ] **Nadzor AI-ja**: Implementiran je Application Insights za AI radna opterećenja
- [ ] **Optimizacija performansi**: Ugađane su performanse AI aplikacije

#### ⚙️ Poglavlje 3: Konfiguracija i autentikacija
- [ ] **Postavljanje više okruženja**: Konfigurirana su okruženja dev, staging i prod
- [ ] **Implementacija sigurnosti**: Postavljena je autentikacija upravljanim identitetom
- [ ] **Upravljanje tajnama**: Azure Key Vault integriran je za osjetljive podatke
- [ ] **Upravljanje parametrima**: Izrađene su konfiguracije za pojedina okruženja
- [ ] **Ovladavanje autentikacijom**: Implementirani su sigurni obrasci pristupa

#### 🏗️ Poglavlje 4: Infrastruktura kao kod i implementacija
- [ ] **Izrada prilagođenog predloška**: Izrađen je predložak aplikacije s više usluga
- [ ] **Ovladavanje Bicepom**: Izrađene su modularne komponente infrastrukture za višekratnu uporabu
- [ ] **Automatizacija implementacije**: Implementirane su kuke prije/i nakon implementacije
- [ ] **Dizajn arhitekture**: Implementirana je složena arhitektura mikrousluga
- [ ] **Optimizacija predložaka**: Predlošci su optimizirani za performanse i troškove

#### 🎯 Poglavlje 5: AI rješenja s više agenata
- [ ] **Pregled maloprodajne arhitekture**: Uočene su komponente aplikacije koje nedostaju te je isplanirana njihova implementacija i provjera valjanosti
- [ ] **Prilagodba agenata**: Izmijenjeno je ponašanje agenata Customer i Inventory
- [ ] **Skaliranje arhitekture**: Implementirano je uravnoteženje opterećenja i automatsko skaliranje
- [ ] **Nadzor produkcije**: Postavljen je sveobuhvatan nadzor i upozoravanje
- [ ] **Ugađanje performansi**: Optimizirane su performanse sustava s više agenata

#### 🔍 Poglavlje 6: Provjera valjanosti i planiranje prije implementacije
- [ ] **Analiza kapaciteta**: Analizirani zahtjevi aplikacija za resursima
- [ ] **Optimizacija SKU-ova**: Odabrane isplative razine usluga
- [ ] **Automatizacija validacije**: Implementirane skripte za provjeru prije implementacije
- [ ] **Planiranje troškova**: Izrađene procjene troškova implementacije i proračuni
- [ ] **Procjena rizika**: Identificirani i ublaženi rizici implementacije

#### 🚨 Poglavlje 7: Otklanjanje poteškoća i uklanjanje pogrešaka
- [ ] **Dijagnostičke vještine**: Uspješno otklonjene pogreške u namjerno pokvarenim implementacijama
- [ ] **Analiza zapisnika**: Učinkovito korištenje servisa Azure Monitor i Application Insights
- [ ] **Ugađanje performansi**: Optimizirane aplikacije sa sporim performansama
- [ ] **Postupci oporavka**: Implementirane sigurnosne kopije i oporavak od katastrofe
- [ ] **Postavljanje nadzora**: Uspostavljen proaktivni nadzor i upozoravanje

#### 🏢 Poglavlje 8: Obrasci za produkciju i poduzeća
- [ ] **Sigurnost poduzeća**: Implementirani sveobuhvatni sigurnosni obrasci
- [ ] **Okvir upravljanja**: Postavljeni Azure Policy i upravljanje resursima
- [ ] **Napredni nadzor**: Izrađene nadzorne ploče i automatizirano upozoravanje
- [ ] **CI/CD integracija**: Izrađeni automatizirani cjevovodi za implementaciju
- [ ] **Usklađenost**: Ispunjeni zahtjevi poduzeća za usklađenost

### Vremenski plan učenja i ključne prekretnice

#### 1.–2. tjedan: Izgradnja temelja
- **Ključna prekretnica**: Implementacija prve AI aplikacije pomoću AZD-a
- **Validacija**: Funkcionalna aplikacija dostupna putem javnog URL-a
- **Vještine**: Osnovni tijekovi rada AZD-a i integracija AI servisa

#### 3.–4. tjedan: Ovladavanje konfiguracijom
- **Ključna prekretnica**: Implementacija u više okruženja uz sigurnu provjeru autentičnosti
- **Validacija**: Ista aplikacija implementirana u razvojno/pripremno/produkcijsko okruženje
- **Vještine**: Upravljanje okruženjima i implementacija sigurnosnih mjera

#### 5.–6. tjedan: Stručnost za infrastrukturu
- **Ključna prekretnica**: Prilagođeni predložak za složenu aplikaciju s više servisa
- **Validacija**: Predložak za višekratnu upotrebu koji je implementirao član drugog tima
- **Vještine**: Napredno poznavanje Bicepa i automatizacija infrastrukture

#### 7.–8. tjedan: Napredna implementacija AI-ja
- **Ključna prekretnica**: Produkcijsko rješenje s više AI agenata
- **Validacija**: Sustav koji obrađuje stvarno opterećenje uz nadzor
- **Vještine**: Orkestracija više agenata i optimizacija performansi

#### 9.–10. tjedan: Priprema za produkciju
- **Ključna prekretnica**: Implementacija na razini poduzeća uz potpunu usklađenost
- **Validacija**: Uspješno prolazi sigurnosnu provjeru i reviziju optimizacije troškova
- **Vještine**: Upravljanje, nadzor i CI/CD integracija

### Procjena i certifikacija

#### Metode provjere znanja
1. **Praktične implementacije**: Funkcionalne aplikacije za svako poglavlje
2. **Pregledi koda**: Procjena kvalitete predložaka i konfiguracije
3. **Rješavanje problema**: Scenariji otklanjanja poteškoća i rješenja
4. **Podučavanje kolega**: Objašnjavanje koncepata drugim polaznicima
5. **Doprinos zajednici**: Dijeljenje predložaka ili poboljšanja

#### Ishodi profesionalnog razvoja
- **Projekti za portfelj**: Implementacije za učenje i vježbe arhitekture; za produkcijsku spremnost potrebni su zasebna implementacija i pregled
- **Tehničke vještine**: Stručno znanje o implementaciji AZD-a i AI-ja prema industrijskim standardima
- **Sposobnosti rješavanja problema**: Samostalno otklanjanje poteškoća i optimizacija
- **Priznanje zajednice**: Aktivno sudjelovanje u zajednici razvojnih inženjera za Azure
- **Napredovanje u karijeri**: Vještine izravno primjenjive na uloge u oblaku i području AI-ja

#### Pokazatelji uspjeha
- **Stopa uspješnosti implementacije**: >95 % uspješnih implementacija
- **Vrijeme potrebno za otklanjanje poteškoća**: <30 minuta za uobičajene probleme
- **Optimizacija performansi**: Dokaziva poboljšanja troškova i performansi
- **Sigurnosna provjera**: Dokumentirajte kontrole i preostale nedostatke u odnosu na zahtjeve svoje organizacije; završetak tečaja ne potvrđuje usklađenost
- **Prijenos znanja**: Sposobnost mentoriranja drugih razvojnih inženjera

### Kontinuirano učenje i angažman u zajednici

#### Budite u tijeku
- **Novosti za Azure**: Pratite bilješke o izdanjima alata Azure Developer CLI
- **Događaji zajednice**: Sudjelujte na događajima za razvojne inženjere za Azure i AI
- **Dokumentacija**: Doprinosite dokumentaciji i primjerima zajednice
- **Povratne informacije**: Dajte povratne informacije o sadržaju tečaja i servisima Azure

#### Razvoj karijere
- **Profesionalna mreža**: Povežite se sa stručnjacima za Azure i AI
- **Mogućnosti javnog nastupa**: Predstavite stečena znanja na konferencijama ili okupljanjima
- **Doprinos otvorenom kodu**: Doprinosite predlošcima i alatima AZD-a
- **Mentorstvo**: Usmjeravajte druge razvojne inženjere na njihovu putu učenja AZD-a

---

**Navigacija kroz poglavlja:**
- **📚 Početna stranica tečaja**: [AZD za početnike](../README.md)
- **📖 Započnite učenje**: [Poglavlje 1: Temelji i brzi početak](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Praćenje napretka**: Pratite svoj napredak kroz sveobuhvatan sustav učenja u 8 poglavlja
- **🤝 Zajednica**: [Azure Discord](https://discord.gg/microsoft-azure) za podršku i raspravu

**Praćenje napretka u učenju**: Koristite ovaj strukturirani vodič za svladavanje alata Azure Developer CLI kroz postupno, praktično učenje s mjerljivim ishodima i koristima za profesionalni razvoj.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->