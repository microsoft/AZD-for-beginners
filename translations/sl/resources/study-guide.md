# Učni priročnik – celoviti učni cilji

**Navigacija po učni poti**
- **📚 Domača stran tečaja**: [AZD za začetnike](../README.md)
- **📖 Začnite se učiti**: [Poglavje 1: Osnove in hitri začetek](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Spremljanje napredka**: [Zaključek tečaja](../README.md#-course-completion--certification)

## Uvod

Ta celoviti učni priročnik vsebuje strukturirane učne cilje, ključne koncepte, praktične vaje in gradivo za preverjanje znanja, ki vam bodo pomagali osvojiti Azure Developer CLI (azd). S tem priročnikom spremljajte svoj napredek in preverite, ali ste obravnavali vse bistvene teme.

## Učni cilji

Po zaključku tega učnega priročnika boste:
- obvladali vse temeljne in napredne koncepte orodja Azure Developer CLI
- razvili praktične spretnosti za uvajanje aplikacij Azure in njihovo upravljanje
- pridobili samozavest pri odpravljanju težav z uvajanjem in optimizaciji uvajanj
- razumeli prakse uvajanja, pripravljene za produkcijo, in varnostne vidike

## Učni izidi

Po zaključku vseh razdelkov tega učnega priročnika boste znali:
- načrtovati, uvajati in upravljati celovite arhitekture aplikacij z orodjem azd
- izvajati celovite strategije za spremljanje, varnost in optimizacijo stroškov
- samostojno odpravljati zapletene težave pri uvajanju
- ustvarjati predloge po meri in prispevati k skupnosti azd

## Učna struktura v 8 poglavjih

Uporabite [datirani vzorčni zapis preverjanja](../examples/VALIDATION.md) skupaj s
tem priročnikom. Decembrska osnovna različica je **azd 1.40.2**; najmanjša zahtevana različica paketa Foundry pa je
**1.37.0** in ne trditev o najnovejši različici. Preizkus delovanja je kratko preverjanje
resnične delujoče storitve, na primer njenega zdravstvenega odziva. Uspešna gradnja
sama po sebi ne dokazuje, da je bila storitev uvedena ali da deluje.

Začnite z [učno potjo za lokalno aplikacijo](../examples/README.md#recommended-learning-path).
Uporabljajte ustvarjene vhodne podatke in preverjanje pristnosti z identiteto Microsoft Entra, ne shranjenih ključev API
ali resničnih podatkov strank. Maloprodajni ogrodni projekt in zunanji projekti imajo
ločene omejitve glede izvedbe, omrežnih paketov in uvajanja; pri izbiri vaje se opirajte na
zabeležene dokaze in ne predpostavljajte, da je vsak primer mogoče
brez sprememb zagnati.

### Poglavje 1: Osnove in hitri začetek (1. teden)
**Trajanje**: 75–120 minut, vključno s prvim uvajanjem | **Zahtevnost**: ⭐

#### Učni cilji
- Razumeti temeljne koncepte in izrazje orodja Azure Developer CLI
- Uspešno namestiti in konfigurirati AZD na svoji razvojni platformi
- Uvesti prvo aplikacijo z obstoječo predlogo
- Učinkovito uporabljati vmesnik ukazne vrstice AZD

#### Ključni koncepti, ki jih morate osvojiti
- Struktura in komponente projekta AZD (azure.yaml, infra/, src/)
- Poteki uvajanja na podlagi predlog
- Osnove konfiguracije okolja
- Upravljanje skupin virov in naročnin

#### Praktične vaje
1. **Preverjanje namestitve**: Namestite AZD in preverite z ukazom `azd version`
2. **Prvo uvajanje**: Uvedite [lokalni API Flask](../../../examples/container-app/simple-flask-api) ter preverite njegove odzive za stanje in operacije CRUD; ne začnite z arhiviranimi predlogami opravil
3. **Nastavitev okolja**: Konfigurirajte prve spremenljivke okolja
4. **Raziskovanje virov**: V portalu Azure si oglejte uvedene vire
5. **Razvojno okolje**: Preverite `azd version` v [razvojnem vsebniku](../docs/chapter-01-foundation/dev-containers.md); razlikujte med uspešno gradnjo slike ter nastavitvijo po ustvarjanju in interaktivnim zagonom
6. **Preverjanje čiščenja**: Preglejte `azd down` za izbrano okolje in potrdite, da so njegovi viri odstranjeni; projektov, ki jih ponovno uporabljate, ne izbrišite ali izpraznite samodejno

#### Vprašanja za preverjanje znanja
- Katere so temeljne komponente projekta AZD?
- Kako na podlagi predloge inicializirate nov projekt?
- Kakšna je razlika med `azd up` in `azd deploy`?
- Kako z orodjem AZD upravljate več okolij?

---

### Poglavje 2: Razvoj z umetno inteligenco na prvem mestu (2. teden)
**Trajanje**: 4–5 ur, vključno z delavnico | **Zahtevnost**: ⭐⭐

#### Učni cilji
- Integrirati storitve Microsoft Foundry v poteke dela AZD
- Uporabiti splošno razpoložljivi paket `microsoft.foundry` z orodjem AZD 1.37.0 ali novejšim za razvoj gostujočega agenta
- Uvesti in konfigurirati aplikacije z umetno inteligenco
- Razumeti RAG (generiranje z dopolnjevanjem z iskanjem) in vzorce implementacije
- Upravljati uvajanje modelov umetne inteligence in njihovo prilagajanje

#### Ključni koncepti, ki jih morate osvojiti
- Integracija storitve Microsoft Foundry Models in upravljanje API-jev
- Konfiguracija AI Search in vektorsko indeksiranje
- Strategije uvajanja modelov in načrtovanje zmogljivosti
- Spremljanje aplikacij z umetno inteligenco in optimizacija zmogljivosti
- Local Agent Inspector v primerjavi z oblačnimi sledmi, uvajanjem izvorne kode in sredstvi za vrednotenje v nadzoru različic

#### Praktične vaje
1. **Klepet brez gesla**: Upoštevajte navodila za [lokalni vmesnik CLI za klepet](../../../examples/azure-openai-chat) za zagotovitev namenskih virov ter preverjanje sintetičnega odgovora in zgodovine pogovorov
2. **Izbirni projekt RAG**: Pred indeksiranjem ustvarjenih dokumentov preglejte [načrt uvajanja za Search + OpenAI](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) ; gradnja slike zaledja ne potrjuje delovanja celotne aplikacije
3. **Konfiguracija modelov**: Nastavite več modelov umetne inteligence za različne namene
4. **Spremljanje umetne inteligence**: Za delovne obremenitve umetne inteligence uvedite Application Insights
5. **Gostujoči agent v splošni razpoložljivosti**: Upoštevajte navodila v [vodiču za gostujočega agenta](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); primerjajte lokalne in oblačne odzive, preglejte rezultat vrednotenja ter preverite, kdo je odgovoren za čiščenje

#### Vprašanja za preverjanje znanja
- Kako v predlogi AZD konfigurirate storitve Microsoft Foundry Models?
- Katere so ključne komponente arhitekture RAG?
- Kako upravljate zmogljivost in prilagajanje modelov umetne inteligence?
- Katere metrike spremljanja so pomembne za aplikacije z umetno inteligenco?
- Katere razširitve so vključene v `microsoft.foundry`, in zakaj se vrednotenja namestijo ločeno?
- Zakaj lokalni preizkusi agentov še vedno povzročajo stroške za modele Azure?
- Kaj za seboj pusti ukaz `azd down` , ko ponovno uporabite obstoječi projekt Foundry?
- Zakaj delujoč lokalni vmesnik CLI za klepet ne dokazuje, da je bila uvedena aplikacija z gostujočim agentom ali RAG?

---

### Poglavje 3: Konfiguracija in preverjanje pristnosti (3. teden)
**Trajanje**: 90–150 minut, vključno z integracijsko vajo | **Zahtevnost**: ⭐⭐

#### Učni cilji
- Obvladati strategije konfiguriranja in upravljanja okolij
- Izvajati varne vzorce preverjanja pristnosti in upravljano identiteto
- Organizirati vire z ustreznimi pravili poimenovanja
- Konfigurirati uvajanje v več okoljih (dev, staging, prod)

#### Ključni koncepti, ki jih morate osvojiti
- Hierarhija okolij in prednostni vrstni red konfiguracij
- Upravljana identiteta in preverjanje pristnosti z glavnim imenom storitve
- Integracija storitve Key Vault za upravljanje skrivnosti
- Upravljanje parametrov, specifičnih za okolje

#### Praktične vaje
1. **Nastavitev več okolij**: Konfigurirajte okolja dev, staging in prod
2. **Konfiguracija varnosti**: Uvedite preverjanje pristnosti z upravljano identiteto
3. **Upravljanje skrivnosti**: Za občutljive podatke integrirajte Azure Key Vault
4. **Upravljanje parametrov**: Ustvarite konfiguracije, specifične za okolje

#### Vprašanja za preverjanje znanja
- Kako z orodjem AZD konfigurirate različna okolja?
- Katere so prednosti uporabe upravljane identitete namesto glavnih imen storitev?
- Kako varno upravljate skrivnosti aplikacije?
- Kakšna je hierarhija konfiguracij v orodju AZD?

---

### Poglavje 4: Infrastruktura kot koda in uvajanje (4.–5. teden)
**Trajanje**: 2–3 ure branja; za uvajanje namenite dodaten čas | **Zahtevnost**: ⭐⭐⭐

#### Učni cilji
- Ustvarjati in prilagajati infrastrukturne predloge Bicep
- Izvajati napredne vzorce uvajanja in poteke dela
- Razumeti strategije zagotavljanja virov
- Načrtovati razširljive arhitekture z več storitvami

- Uvajati vsebniške aplikacije z orodjema Azure Container Apps in AZD


#### Ključni koncepti, ki jih morate osvojiti
- Struktura predlog Bicep in najboljše prakse
- Odvisnosti med viri in vrstni red uvajanja
- Datoteke parametrov in modularnost predlog
- Kavlji po meri in avtomatizacija uvajanja
- Vzorci uvajanja aplikacij v vsebnikih (hitri začetek, produkcija, mikrostoritve)

#### Praktične vaje
1. **Ustvarjanje predloge po meri**: Izdelajte predlogo za aplikacijo z več storitvami
2. **Obvladovanje Bicep**: Ustvarite modularne infrastrukturne komponente za večkratno uporabo
3. **Avtomatizacija uvajanja**: Izvajajte kavlje pred uvajanjem/in po njem
4. **Načrtovanje arhitekture**: Uvedite zapleteno arhitekturo mikrostoritev
5. **Uvajanje aplikacije v vsebniku**: Uvedite primere [preprostega API-ja Flask](../../../examples/container-app/simple-flask-api) in [arhitekture mikrostoritev](../../../examples/container-app/microservices) z orodjem AZD

#### Vprašanja za preverjanje znanja
- Kako ustvarite predloge Bicep po meri za AZD?
- Katere so najboljše prakse za organizacijo infrastrukturne kode?
- Kako v predlogah obravnavate odvisnosti med viri?
- Kateri vzorci uvajanja podpirajo posodobitve brez izpada delovanja?

---

### Poglavje 5: Rešitve z več agenti umetne inteligence (6.–7. teden)
**Trajanje**: 2–3 ure | **Zahtevnost**: ⭐⭐⭐⭐

#### Učni cilji
- Načrtovati in izvajati arhitekture umetne inteligence z več agenti
- Usklajevati sodelovanje in komunikacijo agentov
- Ugotoviti, kaj je treba izvesti in spremljati pred uporabo v produkciji
- Razumeti specializacijo agentov in vzorce potekov dela
- Kot del rešitev z več agenti integrirati vsebniške mikrostoritve

#### Ključni koncepti, ki jih morate osvojiti
- Vzorci arhitekture z več agenti in načela načrtovanja
- Komunikacijski protokoli agentov in pretok podatkov
- Strategije uravnoteženja obremenitve in prilagajanja agentov umetne inteligence
- Spremljanje sistemov z več agenti v produkciji
- Komunikacija med storitvami v vsebniških okoljih

#### Praktične vaje
1. **Pregled maloprodajne arhitekture**: Analizirajte maloprodajni načrt in ugotovite, katere komponente aplikacije je treba implementirati pred uvajanjem
2. **Načrtovanje agentov**: Določite vedenje agentov Customer in Inventory kot delo, ki ga je treba implementirati; maloprodajni vsebniki ne vsebujejo kode agentov
3. **Prilagajanje arhitekture**: Pripravite preizkuse za uravnoteženje obremenitve in preklop ob odpovedi, namesto da predpostavljate, da so že pripravljeni
4. **Spremljanje v produkciji**: Opredelite zahteve za spremljanje in opozarjanje; zagotovitev storitve Application Insights ne pomeni, da je aplikacija instrumentirana
5. **Integracija mikrostoritev**: Razširite primer [arhitekture mikrostoritev](../../../examples/container-app/microservices) za podporo potekom dela, ki temeljijo na agentih
6. **Izbirni preizkus modela**: Preglejte maloprodajni [preverjevalnik sintetičnega sklepanja](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) po ločeno odobrenem zagotavljanju virov; potrebne so vse štiri uvedbe, sklepanje modela pa ni preizkus delovanja agenta od začetka do konca

#### Vprašanja za preverjanje znanja
- Kako načrtujete učinkovite vzorce komunikacije med več agenti?
- Kaj je treba upoštevati pri prilagajanju delovnih obremenitev agentov umetne inteligence?
- Kako spremljate in odpravljate napake v sistemih z več agenti umetne inteligence?
- Kateri produkcijski vzorci zagotavljajo zanesljivost agentov umetne inteligence?

---

### Poglavje 6: Preverjanje pred uvajanjem in načrtovanje (8. teden)
**Trajanje**: 2–4 ure branja; za prilagojeno laboratorijsko vajo namenite dodaten čas | **Zahtevnost**: ⭐⭐

#### Učni cilji
- Izvesti celovito načrtovanje zmogljivosti in preverjanje virov
- Izbrati optimalne SKU-je Azure za stroškovno učinkovitost
- Uvesti avtomatizirana preverjanja in validacije pred zagonom
- Načrtovati uvajanja s strategijami za optimizacijo stroškov

#### Ključni koncepti, ki jih morate osvojiti
- Kvote virov Azure in omejitve zmogljivosti
- Merila za izbiro SKU-jev in optimizacija stroškov
- Avtomatizirani skripti za preverjanje in testiranje
- Načrtovanje uvajanja in ocena tveganja

#### Praktične vaje
1. **Analiza zmogljivosti**: Analizirajte zahteve glede virov za svoje aplikacije
2. **Optimizacija SKU-jev**: Primerjajte in izberite cenovno ugodne storitvene pakete
3. **Avtomatizacija preverjanja**: Uvedite skripte za preverjanje pred uvajanjem
4. **Načrtovanje stroškov**: Pripravite ocene stroškov uvajanja in proračune

#### Vprašanja za preverjanje znanja
- Kako pred uvajanjem preverite zmogljivost Azure?
- Kateri dejavniki vplivajo na izbiro SKU-ja?
- Kako avtomatizirate preverjanje pred uvajanjem?
- Katere strategije pomagajo optimizirati stroške uvajanja?
- Zakaj lahko preverjanje ARM in razpoložljiva kvota za modele uspeta, storitev pa kljub temu zavrne zagotavljanje virov?
- Kaj storite, ko Azure prijavi omejitev zagotavljanja virov na ravni računa in ne pomanjkanja zmogljivosti?

---

### Poglavje 7: Odpravljanje težav in razhroščevanje (9. teden)
**Trajanje**: 1–1,5 ure | **Zahtevnost**: ⭐⭐

#### Učni cilji
- Razviti sistematične pristope k razhroščevanju uvajanj AZD
- Odpravljati pogoste težave pri uvajanju in konfiguraciji
- Odpravljati težave, specifične za umetno inteligenco, in težave z zmogljivostjo
- Uvesti spremljanje in opozarjanje za proaktivno zaznavanje težav

#### Ključni koncepti, ki jih morate osvojiti
- Diagnostične tehnike in strategije beleženja
- Pogosti vzorci napak in njihove rešitve
- Spremljanje in optimizacija zmogljivosti
- Postopki odzivanja na incidente in obnovitve

#### Praktične vaje
1. **Diagnostične spretnosti**: Vadite na namerno pokvarjenih uvajanjih
2. **Analiza dnevnikov**: Učinkovito uporabljajte Azure Monitor in Application Insights
3. **Prilagajanje zmogljivosti**: Optimizirajte aplikacije s počasnim delovanjem
4. **Postopki obnovitve**: Uvedite varnostno kopiranje in obnovitev po nesreči
5. **Varno obravnavanje napak**: Odstranite osebne podatke iz diagnostičnih podatkov; če storitev zaradi omejitve na strani storitve ne zagotovi virov, prekinite postopek in se obrnite na podporo Azure, namesto da bi to omejitev obšli s spremembo identitet, regij ali API-jev

#### Vprašanja za preverjanje znanja
- Katere so najpogostejše napake pri uvajanju z AZD?
- Kako odpravljate težave s preverjanjem pristnosti in dovoljenji?
- Katere strategije spremljanja pomagajo preprečiti težave v produkciji?
- Kako optimizirate zmogljivost aplikacij v Azure?

---

### Poglavje 8: Produkcijski in poslovni vzorci (10.–11. teden)
**Trajanje**: 2–3 ure | **Zahtevnost**: ⭐⭐⭐⭐

#### Učni cilji
- Uvesti strategije uvajanja na ravni podjetja
- Načrtovati varnostne vzorce in okvire skladnosti
- Vzpostaviti spremljanje, upravljanje in nadzor stroškov
- Ustvariti razširljive cevovode CI/CD z integracijo AZD
- Uporabljati najboljše prakse za uvajanje aplikacij v vsebnikih v produkciji (varnost, spremljanje, stroški, CI/CD)

#### Ključni koncepti, ki jih morate osvojiti
- Zahteve za varnost in skladnost na ravni podjetja
- Okviri upravljanja in izvajanje pravilnikov
- Napredno spremljanje in upravljanje stroškov
- CI/CD-integracija in avtomatizirani cevovodi uvajanja
- Strategije uvajanja modro-zelene različice in kanarčka za vsebniške delovne obremenitve

#### Praktične vaje
1. **Varnost na ravni podjetja**: Uvedite celovite varnostne vzorce
2. **Okvir upravljanja**: Nastavite Azure Policy in upravljanje virov
3. **Napredno spremljanje**: Ustvarite nadzorne plošče in avtomatizirano opozarjanje
4. **CI/Integracija CD**: Ustvarite avtomatizirane cevovode uvajanja
5. **Produkcijske Container Apps**: Uporabite varnostne prakse, spremljanje in optimizacijo stroškov za [Mikrostoritvena arhitektura](../../../examples/container-app/microservices) primer

#### Vprašanja za preverjanje znanja
- Kako v uvedbah AZD izvajate varnost na ravni podjetja?
- Kateri vzorci upravljanja zagotavljajo skladnost in nadzor stroškov?
- Kako zasnujete razširljivo spremljanje za produkcijske sisteme?
- Kateri vzorci CI/CD so najprimernejši za poteke dela AZD?

#### Učni cilji
- Razumeti osnove in ključne koncepte Azure Developer CLI
- Uspešno namestiti in konfigurirati azd v razvojnem okolju
- Dokončati prvo uvedbo z obstoječo predlogo
- Spoznati strukturo projekta azd in razumeti ključne komponente

#### Ključni koncepti, ki jih morate osvojiti
- Predloge, okolja in storitve
- Struktura konfiguracije azure.yaml
- Osnovni ukazi azd (init, up, down, deploy)
- Načela infrastrukture kot kode
- Preverjanje pristnosti in avtorizacija v Azure

#### Praktične vaje

**Vaja 1.1: Namestitev in nastavitev**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**Vaja 1.2: Prva uvedba**
```text
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
```

**Vaja 1.3: Analiza strukture projekta**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Vprašanja za samooceno
1. Kateri so trije temeljni koncepti arhitekture azd?
2. Kakšen je namen datoteke azure.yaml?
3. Kako okolja pomagajo pri upravljanju različnih ciljnih okolij za uvedbo?
4. Katere načine preverjanja pristnosti je mogoče uporabiti z azd?
5. Kaj se zgodi, ko prvič zaženete `azd up` ?

---

## Spremljanje napredka in okvir za preverjanje znanja
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**Vaja 2.2: Napredna konfiguracija**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**Vaja 2.3: Varnostna konfiguracija**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Vprašanja za samooceno
1. Kako azd določa prednost okoljskih spremenljivk?
2. Kaj so kljuke za uvedbo in kdaj jih uporabite?
3. Kako konfigurirate različne SKU-je za različna okolja?
4. Kakšne so varnostne posledice različnih načinov preverjanja pristnosti?
5. Kako upravljate skrivnosti in občutljive konfiguracijske podatke?

### Modul 3: Uvajanje in zagotavljanje virov (4. teden)

#### Učni cilji
- Obvladati poteke dela za uvajanje in najboljše prakse
- Razumeti infrastrukturo kot kodo s predlogami Bicep
- Izvesti kompleksne arhitekture z več storitvami
- Optimizirati zmogljivost in zanesljivost uvajanja

#### Ključni koncepti, ki jih morate osvojiti
- Struktura predlog Bicep in moduli
- Odvisnosti med viri in vrstni red
- Strategije uvajanja (blue-green, postopne posodobitve)
- Uvajanje v več regijah
- Selitve podatkovnih baz in upravljanje podatkov

#### Praktične vaje

**Vaja 3.1: Infrastruktura po meri**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Vaja 3.2: Aplikacija z več storitvami**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Vaja 3.3: Integracija podatkovne baze**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Vprašanja za samooceno
1. Katere so prednosti uporabe Bicep v primerjavi s predlogami ARM?
2. Kako v uvedbah azd obravnavate selitve podatkovnih baz?
3. Katere strategije omogočajo uvedbo brez izpada?
4. Kako upravljate odvisnosti med storitvami?
5. Kaj je treba upoštevati pri uvedbah v več regijah?

### Modul 4: Preverjanje pred uvedbo (5. teden)

#### Učni cilji
- Izvesti celovita preverjanja pred uvedbo
- Obvladati načrtovanje zmogljivosti in preverjanje virov
- Razumeti izbiro SKU-jev in optimizacijo stroškov
- Zgraditi avtomatizirane cevovode za preverjanje

#### Ključni koncepti, ki jih morate osvojiti
- Kvote in omejitve virov Azure
- Merila za izbiro SKU-jev in vpliv na stroške
- Avtomatizirani skripti in orodja za preverjanje
- Metodologije načrtovanja zmogljivosti
- Testiranje in optimizacija zmogljivosti

#### Praktične vaje

**Vaja 4.1: Načrtovanje zmogljivosti**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**Vaja 4.2: Preverjanje pred uvedbo**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**Vaja 4.3: Optimizacija SKU-jev**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Vprašanja za samooceno
1. Kateri dejavniki naj vplivajo na izbiro SKU-jev?
2. Kako pred uvedbo preverite razpoložljivost virov Azure?
3. Katere so ključne sestavine sistema preverjanja pred uvedbo?
4. Kako ocenjujete in nadzorujete stroške uvajanja?
5. Katero spremljanje je bistveno za načrtovanje zmogljivosti?

### Modul 5: Odpravljanje težav in razhroščevanje (6. teden)

#### Učni cilji
- Obvladati sistematične metode odpravljanja težav
- Razviti strokovno znanje za razhroščevanje kompleksnih težav pri uvajanju
- Izvesti celovito spremljanje in opozarjanje
- Vzpostaviti postopke za odzivanje na incidente in obnovitev

#### Ključni koncepti, ki jih morate osvojiti
- Pogosti vzorci napak pri uvajanju
- Tehnike analize in povezovanja dnevnikov
- Spremljanje in optimizacija zmogljivosti
- Zaznavanje varnostnih incidentov in odzivanje nanje
- Obnovitev po katastrofi in neprekinjeno poslovanje

#### Praktične vaje

**Vaja 5.1: Scenariji odpravljanja težav**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Vaja 5.2: Izvedba spremljanja**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**Vaja 5.3: Odzivanje na incidente**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Vprašanja za samooceno
1. Kakšen je sistematičen pristop k odpravljanju težav pri uvedbah azd?
2. Kako povežete dnevnike iz več storitev in virov?
3. Katere metrike spremljanja so najpomembnejše za zgodnje zaznavanje težav?
4. Kako izvedete učinkovite postopke za obnovitev po katastrofi?
5. Katere so ključne sestavine načrta odzivanja na incidente?

### Modul 6: Napredne teme in najboljše prakse (7.–8. teden)

#### Učni cilji
- Izvesti vzorce uvajanja za uporabo v podjetjih
- Obvladati integracijo CI/CD in avtomatizacijo
- Razvijati predloge po meri in prispevati k skupnosti
- Razumeti napredne zahteve glede varnosti in skladnosti

#### Ključni koncepti, ki jih morate osvojiti
- CI/Vzorci integracije cevovodov CD
- Razvoj in distribucija predlog po meri
- Upravljanje in skladnost na ravni podjetja
- Napredne konfiguracije omrežij in varnosti
- Optimizacija zmogljivosti in upravljanje stroškov

#### Praktične vaje

**Vaja 6.1: Integracija CI/CD**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Vaja 6.2: Razvoj predloge po meri**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Vaja 6.3: Izvedba za podjetja**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Vprašanja za samooceno
1. Kako vključite azd v obstoječe poteke dela CI/CD?
2. Kaj je treba upoštevati pri razvoju predlog po meri?
3. Kako v uvedbah azd izvajate upravljanje in zagotavljanje skladnosti?
4. Katere so najboljše prakse za uvedbe v velikem obsegu v podjetjih?
5. Kako lahko učinkovito prispevate k skupnosti azd?

## Praktični projekti

### Projekt 1: Osebno portfeljsko spletno mesto
**Zahtevnost**: Začetna  
**Trajanje**: 1–2 tedna

Zgradite in uvedite osebno portfeljsko spletno mesto z uporabo:
- Gostovanja statičnega spletnega mesta v storitvi Azure Storage
- Konfiguracije domene po meri
- Integracije CDN za globalno zmogljivost
- Avtomatiziranega cevovoda za uvajanje

**Rezultati**:
- Delujoče spletno mesto, uvedeno v Azure
- Predloge azd po meri za uvajanje portfeljskih spletnih mest
- Dokumentacije postopka uvajanja
- Analize stroškov in priporočil za optimizacijo

### Projekt 2: Aplikacija za upravljanje opravil
**Zahtevnost**: Srednja  
**Trajanje**: 2–3 tedne

Ustvarite celovito aplikacijo za upravljanje opravil z naslednjimi elementi:
- Uporabniški vmesnik React, uveden v App Service
- Zaledni API Node.js s preverjanjem pristnosti
- Podatkovna baza PostgreSQL s selitvami
- Spremljanje z Application Insights

**Rezultati**:
- Celovita aplikacija s preverjanjem pristnosti uporabnikov
- Shema podatkovne baze in skripti za selitve
- Nadzorne plošče za spremljanje in pravila za opozarjanje
- Konfiguracija uvedbe za več okolij

### Projekt 3: Mikroservisna platforma za e-trgovino
**Zahtevnost**: Napredna  
**Trajanje**: 4–6 tednov

Zasnujte in izdelajte platformo za e-trgovino, ki temelji na mikrostoritvah:
- Več storitev API (katalog, naročila, plačila, uporabniki)
- Integracija čakalnih vrst sporočil s storitvijo Service Bus
- Predpomnilnik Redis za optimizacijo zmogljivosti
- Celovito beleženje in spremljanje

**Referenčni primer**: Oglejte si [Mikrostoritvena arhitektura](../../../examples/container-app/microservices) za učni primer z dvema storitvama in vodnik za uvajanje. Čakalne vrste, trajno shranjevanje, preverjanje pristnosti, obdelava plačil in utrjevanje za produkcijsko okolje so ločene projektne naloge.

**Rezultati**:
- Celovita mikroservisna arhitektura
- Vzorci komunikacije med storitvami
- Testiranje in optimizacija zmogljivosti
- Varnostna izvedba, pripravljena za produkcijsko okolje

## Preverjanje znanja in certificiranje

### Preverjanja znanja

Po vsakem modulu opravite naslednja preverjanja:

**Preverjanje znanja iz 1. modula**: Osnovni koncepti in namestitev
- Vprašanja z več možnimi odgovori o ključnih konceptih
- Praktične naloge za namestitev in konfiguracijo
- Preprosta vaja za uvajanje

**Preverjanje znanja iz 2. modula**: Konfiguracija in okolja
- Scenariji upravljanja okolij
- Vaje za odpravljanje težav s konfiguracijo
- Izvedba varnostne konfiguracije

**Preverjanje znanja iz 3. modula**: Uvajanje in zagotavljanje virov
- Izzivi pri zasnovi infrastrukture
- Scenariji uvajanja več storitev
- Vaje za optimizacijo zmogljivosti

**Preverjanje znanja iz 4. modula**: Preverjanje pred uvedbo
- Študije primerov načrtovanja zmogljivosti
- Scenariji optimizacije stroškov
- Izvedba cevovoda za preverjanje

**Preverjanje znanja iz 5. modula**: Odpravljanje težav in razhroščevanje
- Vaje za diagnosticiranje težav
- Naloge za izvedbo spremljanja
- Simulacije odzivanja na incidente

**Preverjanje znanja iz 6. modula**: Napredne teme
- CI/Zasnova cevovoda CD
- Razvoj predlog po meri
- Scenariji arhitekture za podjetja

### Zaključni projekt

Zasnujte in izvedite celovito rešitev, ki dokazuje obvladovanje vseh konceptov:

**Zahteve**:
- Večnivojska arhitektura aplikacije
- Več okolij za uvajanje
- Celovito spremljanje in opozarjanje
- Izvedba varnosti in zagotavljanja skladnosti
- Optimizacija stroškov in prilagajanje zmogljivosti
- Celovita dokumentacija in operativni priročniki

**Merila ocenjevanja**:
- Kakovost tehnične izvedbe
- Celovitost dokumentacije
- Upoštevanje varnosti in najboljših praks
- Optimizacija zmogljivosti in stroškov
- Učinkovitost odpravljanja težav in spremljanja

## Učni viri in reference

### Uradna dokumentacija
- [Dokumentacija za Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Dokumentacija za Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)

### Viri skupnosti
- [Galerija predlog AZD](https://azure.github.io/awesome-azd/)
- [Organizacija Azure-Samples na GitHubu](https://github.com/Azure-Samples)
- [Repozitorij Azure Developer CLI na GitHubu](https://github.com/Azure/azure-dev)

### Okolja za vajo
- [Brezplačni račun Azure](https://azure.microsoft.com/free/)
- [Brezplačna raven Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Dodatna orodja
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Paket razširitev Azure Tools](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Priporočila za urnik učenja

### Redno učenje (8 tednov)
- **1.–2. teden**: Modula 1–2 (Uvod, konfiguracija)
- **3.–4. teden**: Modula 3–4 (Uvajanje, preverjanje pred uvedbo)
- **5.–6. teden**: Modula 5–6 (Odpravljanje težav, napredne teme)
- **7.–8. teden**: Praktični projekti in končno preverjanje znanja

### Učenje ob delu (16 tednov)
- **1.–4. teden**: Modul 1 (Uvod)
- **5.–7. teden**: Modul 2 (Konfiguracija in okolja)
- **8.–10. teden**: Modul 3 (Uvajanje in zagotavljanje virov)
- **11.–12. teden**: Modul 4 (Preverjanje pred uvedbo)
- **13.–14. teden**: Modul 5 (Odpravljanje težav in razhroščevanje)
- **15.–16. teden**: Modul 6 (Napredne teme in preverjanje znanja)

---

## Spremljanje napredka in okvir za preverjanje znanja

### Kontrolni seznam za zaključek poglavij

Spremljajte svoj napredek v vsakem poglavju s temi merljivimi rezultati:

#### 📚 Poglavje 1: Osnove in hiter začetek
- [ ] **Namestitev dokončana**: AZD je nameščen in preverjen na vaši platformi
- [ ] **Prva uvedba**: Uspešno uvedena predloga todo-nodejs-mongo
- [ ] **Nastavitev okolja**: Konfigurirane prve okoljske spremenljivke
- [ ] **Pregled virov**: Pregledani uvedeni viri v portalu Azure
- [ ] **Obvladovanje ukazov**: Zanesljiva uporaba osnovnih ukazov AZD

#### 🤖 Poglavje 2: Razvoj z umetno inteligenco na prvem mestu  
- [ ] **Uvedba predloge AI**: Uspešno uvedena predloga azure-search-openai-demo
- [ ] **Izvedba RAG**: Konfigurirano indeksiranje in pridobivanje dokumentov
- [ ] **Konfiguracija modelov**: Nastavljenih je več modelov AI za različne namene
- [ ] **Spremljanje AI**: Za delovne obremenitve AI je bil uveden Application Insights
- [ ] **Optimizacija zmogljivosti**: Prilagojena je zmogljivost aplikacije AI

#### ⚙️ Poglavje 3: Konfiguracija in preverjanje pristnosti
- [ ] **Nastavitev več okolij**: Konfigurirana so razvojna, testna in produkcijska okolja
- [ ] **Izvedba varnosti**: Nastavljeno preverjanje pristnosti z upravljano identiteto
- [ ] **Upravljanje skrivnosti**: Azure Key Vault je integriran za občutljive podatke
- [ ] **Upravljanje parametrov**: Ustvarjene so konfiguracije za posamezna okolja
- [ ] **Obvladovanje preverjanja pristnosti**: Izvedeni so vzorci varnega dostopa

#### 🏗️ Poglavje 4: Infrastruktura kot koda in uvajanje
- [ ] **Ustvarjanje predloge po meri**: Izdelana je predloga aplikacije z več storitvami
- [ ] **Obvladovanje Bicep**: Ustvarjene so modularne in večkrat uporabne infrastrukturne komponente
- [ ] **Avtomatizacija uvajanja**: Izvedene so kljuke pred uvedbo/in po uvedbi
- [ ] **Zasnova arhitekture**: Uvedena je kompleksna mikroservisna arhitektura
- [ ] **Optimizacija predlog**: Predloge so optimizirane za zmogljivost in stroške

#### 🎯 Poglavje 5: Rešitve AI z več agenti
- [ ] **Pregled maloprodajne arhitekture**: Manjkajoče komponente aplikacije so prepoznane, njihova izvedba in preverjanje pa načrtovana
- [ ] **Prilagajanje agentov**: Spremenjeno je delovanje agentov Customer in Inventory
- [ ] **Širjenje arhitekture**: Izvedeno je uravnoteženje obremenitve in samodejno prilagajanje velikosti
- [ ] **Spremljanje produkcijskega okolja**: Nastavljeno je celovito spremljanje in opozarjanje
- [ ] **Prilagajanje zmogljivosti**: Optimizirana je zmogljivost sistema z več agenti

#### 🔍 Poglavje 6: Preverjanje in načrtovanje pred uvedbo
- [ ] **Analiza zmogljivosti**: Analizirane zahteve aplikacij po virih
- [ ] **Optimizacija SKU**: Izbrane stroškovno učinkovite ravni storitev
- [ ] **Avtomatizacija preverjanja**: Izvedeni skripti za preverjanje pred uvedbo
- [ ] **Načrtovanje stroškov**: Pripravljene ocene stroškov in proračuni za uvedbo
- [ ] **Ocena tveganj**: Prepoznana in ublažena tveganja pri uvajanju

#### 🚨 7. poglavje: Odpravljanje težav in razhroščevanje
- [ ] **Diagnostične spretnosti**: Uspešno odpravljene težave v namerno pokvarjenih uvedbah
- [ ] **Analiza dnevnikov**: Učinkovita uporaba Azure Monitor in Application Insights
- [ ] **Prilagajanje zmogljivosti**: Optimizirane aplikacije s počasnim delovanjem
- [ ] **Postopki obnovitve**: Izvedeno varnostno kopiranje in obnovitev po nesreči
- [ ] **Nastavitev spremljanja**: Vzpostavljeno proaktivno spremljanje in opozarjanje

#### 🏢 8. poglavje: Vzorci za produkcijo in podjetja
- [ ] **Varnost za podjetja**: Izvedeni celoviti varnostni vzorci
- [ ] **Okvir upravljanja**: Nastavljena Azure Policy in upravljanje virov
- [ ] **Napredno spremljanje**: Ustvarjene nadzorne plošče in avtomatizirano opozarjanje
- [ ] **Integracija CI/CD**: Ustvarjeni avtomatizirani cevovodi za uvajanje
- [ ] **Izvajanje skladnosti**: Izpolnjene zahteve podjetja glede skladnosti

### Časovnica učenja in mejniki

#### 1.–2. teden: Gradnja temeljev
- **Mejnik**: Uvedba prve aplikacije umetne inteligence z AZD
- **Preverjanje**: Delujoča aplikacija, dostopna prek javnega URL-ja
- **Spretnosti**: Osnovni delovni postopki AZD in integracija storitev umetne inteligence

#### 3.–4. teden: Obvladovanje konfiguracije
- **Mejnik**: Uvajanje v več okoljih z varno avtentikacijo
- **Preverjanje**: Ista aplikacija, uvedena v razvojno okolje/predprodukcijsko okolje/produkcijsko okolje
- **Spretnosti**: Upravljanje okolij in izvajanje varnostnih ukrepov

#### 5.–6. teden: Strokovno znanje o infrastrukturi
- **Mejnik**: Predloga po meri za kompleksno aplikacijo z več storitvami
- **Preverjanje**: Drug član ekipe uvede ponovno uporabno predlogo
- **Spretnosti**: Obvladovanje Bicepa in avtomatizacija infrastrukture

#### 7.–8. teden: Napredna uvedba umetne inteligence
- **Mejnik**: Večagentska rešitev umetne inteligence, pripravljena za produkcijo
- **Preverjanje**: Sistem, ki obvladuje obremenitve iz resničnega sveta in vključuje spremljanje
- **Spretnosti**: Orkestracija več agentov in optimizacija zmogljivosti

#### 9.–10. teden: Pripravljenost na produkcijo
- **Mejnik**: Uvedba za podjetja, skladna z vsemi zahtevami
- **Preverjanje**: Uspešno prestan varnostni pregled in revizija optimizacije stroškov
- **Spretnosti**: Upravljanje, spremljanje in CI/integracija CD

### Ocenjevanje in certificiranje

#### Metode preverjanja znanja
1. **Praktične uvedbe**: Delujoče aplikacije za vsako poglavje
2. **Pregledi kode**: Ocenjevanje kakovosti predlog in konfiguracij
3. **Reševanje težav**: Scenariji odpravljanja težav in njihove rešitve
4. **Učenje vrstnikov**: Razlaga konceptov drugim udeležencem
5. **Prispevek skupnosti**: Deljenje predlog ali izboljšav

#### Rezultati strokovnega razvoja
- **Projekti za portfelj**: Učne uvedbe in vaje iz arhitekture; pripravljenost za produkcijo zahteva ločeno izvedbo in pregled
- **Tehnične spretnosti**: Strokovno znanje o AZD in uvajanju umetne inteligence po industrijskih standardih
- **Sposobnosti reševanja težav**: Samostojno odpravljanje težav in optimizacija
- **Priznanje skupnosti**: Aktivno sodelovanje v skupnosti razvijalcev Azure
- **Napredovanje v karieri**: Spretnosti, neposredno uporabne pri delu v oblaku in na področju umetne inteligence

#### Merila uspeha
- **Stopnja uspešnosti uvedb**: >95 % uspešnih uvedb
- **Čas odpravljanja težav**: <30 minut za pogoste težave
- **Optimizacija zmogljivosti**: Dokazljive izboljšave stroškov in zmogljivosti
- **Varnostni pregled**: Dokumentirajte nadzorne ukrepe in preostale vrzeli glede na zahteve svoje organizacije; zaključek tečaja ne potrjuje skladnosti
- **Prenos znanja**: Sposobnost mentoriranja drugih razvijalcev

### Nenehno učenje in sodelovanje v skupnosti

#### Bodite na tekočem
- **Posodobitve Azure**: Spremljajte opombe ob izdajah Azure Developer CLI
- **Dogodki skupnosti**: Udeležujte se dogodkov za razvijalce Azure in umetne inteligence
- **Dokumentacija**: Prispevajte k dokumentaciji in primerom skupnosti
- **Povratne informacije**: Posredujte povratne informacije o vsebini tečaja in storitvah Azure

#### Razvoj kariere
- **Poklicna mreža**: Povežite se s strokovnjaki za Azure in umetno inteligenco
- **Priložnosti za nastopanje**: Predstavite pridobljeno znanje na konferencah ali srečanjih
- **Prispevanje k odprtokodnim projektom**: Prispevajte predloge in orodja AZD
- **Mentorstvo**: Usmerjajte druge razvijalce na njihovi učni poti z AZD

---

**Krmarjenje po poglavjih:**
- **📚 Začetna stran tečaja**: [AZD za začetnike](../README.md)
- **📖 Začnite se učiti**: [1. poglavje: Temelji in hiter začetek](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Spremljanje napredka**: Spremljajte svoj napredek skozi celovit učni sistem z 8 poglavji
- **🤝 Skupnost**: [Azure Discord](https://discord.gg/microsoft-azure) za podporo in razpravo

**Spremljanje učnega napredka**: S tem strukturiranim vodnikom obvladajte Azure Developer CLI z naprednim, praktičnim učenjem, merljivimi rezultati in koristmi za strokovni razvoj.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->