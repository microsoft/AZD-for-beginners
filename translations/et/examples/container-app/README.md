# Konteinerirakenduse juurutamise näited AZD-ga

See kataloog sisaldab kahte õppuseksamit koos lähtekoodi, Dockerfile'ide,
Bicep infrastruktuuri ja `azure.yaml`-ga. Mõlemad ei ole tootmiskõlblikud.

## Vali näide

| Näidis | Mis on rakendatud | Eeldused |
|---|---|---|
| [Lihtne Flask API](../../../../examples/container-app/simple-flask-api) | Üksik Python CRUD API, mälus esemed, tervisekontrollid, HTTP skaleerimine | Põhilised CLI ja HTTP teadmised |
| [Kahe teenusega mikroteenused](../../../../examples/container-app/microservices) | Node.js värav, sisemine ainult lugemiseks mõeldud Python tooteteenus, telemeetria ja skaleerimine | Esiteks vali üherealise teenuse näidis |

Võta aega 30–60 minutit koos seadistamise ja kontrolliga. Azure'i kasutuselevõtu aeg võib varieeruda.

## Eeldused

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) kontrollkäskude jaoks
- Docker koos oma daemoniga tööle, et ehitada konteineripilte
- Azure tellimus, millel on õigused ressursside loomiseks ja piisav piirkondlik limiit
- Bash kestanäidete jaoks või vastavad PowerShell käsud

```bash
azd version
az version
docker info
azd auth login
az login
```

Kaks tööriista kasutavad eraldi sisselogimisessioone. Kasuta praegust stabiilset azd; hetkel
avaldatud versioon ülevaatuse ajal on 1.37.2. Vanemad minimaalversiooni nõudmised ei ole
ühilduvuse garantii.

## Kiire algus

Repositooriumi juurest:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Oodatav: HTTP 200 koos `"status": "healthy"`. Järgige näidise README-d, et luua,
lugeda, uuendada ja kustutada üksust ning logisid uurida.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

Algne juurutus kasutab avalikku hello-world pilti pordil 80. Teenusspetsiifilised
Bicep parameetrifailid lubavad `azd deploy` selle asendada ehitatud rakenduse pildiga
ja õige rakenduse pordi/kontrollidega (8000 Flask/toode, 8080 värav).
Hoidke neid faile nende `azure.yaml` `module` seadistustega.

## Seadistus: mis muudab mida

`azure.yaml` valib lähtekataloogid, keeled, hostid ja juurutusmoodulid.
Konteineri CPU/mälu, ingress, kontrollid, koopiate arv ja skaleerimisreeglid on määratletud
ainult **Bicep**-is, mitte suvalised `resources`, `scale` või `regions` teenuse omadused.

`azd env set SOME_VALUE ...` salvestab väärtuse lokaalselt. See muudab juurutatud
ressursi ainult siis, kui parameeter, keskkonnakaart või hook seda väärtust otseselt kasutab.
Need näited ei kasuta `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE` ega kohandatud kanarilindu seadeid azd keskkonna väärtustest.
Muuda vastavat Bicepit ja käivita `azd up`, et uuesti ette näha ja juurutada.

Ärge pange rakenduse lähtekoodi kausta `infra/` alla. `project` peab osutama lähtekoodi
kataloogile, mis sisaldab Dockerfile'i ja sõltuvuste manifesti.

## Jälgimine ja kulud

- `azd monitor --logs` avab portaali vaate; see ei ole terminali logivoo.
  Kasutage `az containerapp logs show --follow` koos tegeliku ressursi nimega.
- Lihtne API kirjutab konteinerirakenduste/Log Analytics'i kaudu kogutud stdout logisid.
  Selle varustatud Application Insights ressursi ei instrumendita automaatselt.
- Mikroteenuste väravkasutus kasutab Node.js Application Insights SDK-d; Python
  teenus ekspordib rakenduse logide jälgi. Täielik Python päringu/sõltuvuse jälgimine
  ei ole konfigureeritud.
- Skaalumine nulli suunas võib vähendada arvutuskulusid, kuid register ja logide tarbimine/salvestus
  võib siiski maksta raha. Mikroteenuste vaikeväärtused hoiavad koopiad tööle.
  Hinnake oma piirkonda ja kasutust
  [Azure hinnakalkulaatoris](https://azure.microsoft.com/pricing/calculator/).

## Täpsemad mustrid — mitte kaasatud implementeeringud

Need on disainisuunised, mitte täiendavad kohalikud projektid või kopeeri-ja-käivita koodilõigud:

- **Püsivad andmed ja autentimine:** asenda mälu-põhised salvestused ja lisa
  Microsoft Entra ID autentimine/volitamine enne tootmisse minekut.
- **Sinine-roheline/kanaria:** kasuta Container Apps mitme versiooni režiimi, versiooni
  silte, liiklusmassi jaotust, tervisekontrolli ning tagasipööramise protseduure.
  Nendes näidetes puudub `deploymentStrategy: canary` azd konfiguratsioon.
  Vaata [revision management](https://learn.microsoft.com/azure/container-apps/revisions).
- **Mitmeregionaalne:** loo Bicep failis eraldi keskkonnad ja rakendused ning kujunda
  globaalse marsruuting ja andmete järjepidevus. Teenuse `regions` nimekiri
  EI OLE azd juurutusmehhanism.
- **Jõutöötlus:** lisa töötaja lähtekood, sõltuvused, järjekorra ressursid, hallatud
  identiteet andmetaseme rollidega ning autentitud skaleerimisreegel. Ära kopeeri tühja
  `src/worker` rada ja oota, et projekt jookseks.
- **Dapr:** provision komponentideks, seadista külgkaaslane, paigalda sobiv SDK ja
  implementeeri oleku/pub-sub vigade käsitlemine.
- **Saladused:** kasuta võimalusel hallatud identiteeti ja rollimäärajaid. Ainult
  Key Vaulti loomine ei anna rakendustele juurdepääsu ega lae saladusi.

## Puhastamine

Näidiskaustast:

```bash
azd down
```

Vaata kustutamise kinnitusi üle ja kinnita et pühendatud ressursigrupp on eemaldatud.
Ära kasuta neid näiteid tootmisbaasina ilma täiendava disaini ja testideta.

[Näidiste indeks](../README.md) · [Kursuse avaleht](../../README.md) ·
[Container Apps dokumentatsioon](https://learn.microsoft.com/azure/container-apps/) ·
[Teata probleemist](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->