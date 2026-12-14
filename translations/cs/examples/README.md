# Příklady — anglický zdroj a ukázky Azure

Toto jsou učební ukázky, ne aplikace certifikované pro produkci. Před spuštěním
příkazů si přečtěte požadavky, omezení, náklady a pokyny pro úklid každého příkladu.
Dostupnost a kvóty Azure musí být ověřeny ve vašem předplatném.

- [Domovská stránka kurzu](../README.md)
- [Instalace](../docs/chapter-01-foundation/installation.md)
- [Řešení problémů](../docs/chapter-07-troubleshooting/common-issues.md)

## Co vlastně existuje lokálně

Existují **čtyři příklady aplikací** a **jedna infrastruktura scaffold**:

| Příklad | Lokální implementace | Zaměření na učení | Úroveň |
|---|---|---|---|
| [Jednoduché Flask API](../../../examples/container-app/simple-flask-api) | Flask CRUD API, Dockerfile, Bicep, `azure.yaml` | Nasazení kontejneru, sondy, protokoly | Začátečník |
| [Mikroslužby se dvěma službami](../../../examples/container-app/microservices) | Brána Node.js a služba produktů v Pythonu pouze pro čtení, Dockerfile, Bicep, `azure.yaml` | Interní komunikace přes HTTPS, nezávislé škálování | Pokročilý |
| [Databázová aplikace](../../../examples/database-app) | Rozhraní API Flask pro čtení, Azure SQL, App Service, Bicep, `azure.yaml` | Připojení k SQL, inicializace, protokoly | Pokročilý |
| [Chat Azure OpenAI](../../../examples/azure-openai-chat) | Lokální Python CLI, účet Foundry bez hesla/projekt/model Bicep, pouze infrastruktura `azure.yaml` | Ověřování Entra, v1 Responses, historie chatu | Pokročilý |
| [Maloobchodní infrastruktura](../../../examples/retail-multiagent-arm-template) | Šablona ARM, parametry, skript nasazení v Bash; **pouze kontejnery hello-world** | Infrastruktura pro budoucí aplikaci s více agenty | Pokročilý |

Scénář [maloobchodu](retail-scenario.md) je **architektonický plán**, nikoli
kompletní implementace multi-agentního systému. Neobsahuje žádný kód maloobchodního agenta, chat frontend, router
API, datový pipeline vyhledávání, CLI pro hodnocení, automatický failover nebo produkční
zabezpečení. Tyto musí být navrženy, postaveny a otestovány samostatně.

Přehled [mikroslužeb](microservices/README.md) odkazuje na spustitelný
dvouslužbový příklad; není to další adresář nasazení.

## Co bylo ověřeno

Tento [validační záznam z 10. prosince 2026](VALIDATION.md) uvádí přesné kontroly
pro každou místní aplikaci s azd 1.40.2. Patří sem skutečné kontroly HTTP,
volání modelů bez hesla, ukládání dat v SQL a kontroly spravované identity a
telemetrie mezi službami tam, kde je implementována. Chatovací aplikace zůstává
místním klientem CLI volajícím Azure, nikoli hostovanou webovou aplikací.

Retail má doložené úspěšné inferování inventáře a embeddingů, ale jeho
kompletní víceregionální kostra zůstává zablokovaná a není k dispozici žádná funkční aplikace agenta
Projde také úplné sestavení obrazu dev-containeru, přičemž je zdokumentováno
výchozí omezení síťového přístupu k balíčkům po vytvoření. Sestavení ze zdrojového kódu, sestavení obrazu
kontrolu spuštěné služby a úplné nasazení v Azure považujte za různé výsledky.

## Doporučená cesta učení

1. Nasazení Flask API a ověření `/health` a CRUD operací.
2. Nasazení databázové aplikace a ověření jejích pěti přednastavených produktů.
3. Nasazení dvouslužbového příkladu a ověření požadavků z brány na produkty.
4. Zajištění prostředků pro chat a spuštění interaktivního CLI **lokálně**.
5. Studium maloobchodního plánu po dokončení funkčních příkladů.

Vyhraďte přibližně 30–60 minut na každý ukázkový příklad včetně předpokladů a
ověření. Maloobchodní implementace je samostatný vývojový projekt, nikoli
30minutový workshop. Čtení jeho architektury zabere asi 2–3 hodiny; implementace
a připravenost pro produkci může trvat podstatně déle než ilustrativních
80–120 hodin vývoje v příručce.

## Rychlý start

Ze základního adresáře repozitáře, pro první ukázku kontejneru:

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Očekává se: HTTP 200 a JSON obsahující `"status": "healthy"`.
Pro lokální sestavení kontejneru musíte mít spuštěný Docker.

Pro chat postupujte podle [souboru README k chatu](azure-openai-chat/README.md): použijte
`azd provision`, načtěte endpoint bez tajných údajů/výstupy nasazení, přihlaste se pomocí
Azure CLI, nainstalujte `src/requirements.txt`a spusťte `python src/chat.py`.
Neexistuje žádná hostovaná chatovací služba ani žádný API klíč, který by bylo možné získat.

Pro maloobchod použijte [ARM příručku](retail-multiagent-arm-template/README.md).
Nemá `azure.yaml` a **není** nasazována ani odstraňována pomocí `azd up`/`azd down`.

## Náklady a omezení

- Všechna nasazení vytvářejí účtovatelné zdroje Azure. Scale-to-zero se vztahuje pouze na
  výpočet aplikace; neeliminuje náklady za registry, databáze, úložiště, vyhledávání nebo protokoly.
- Přesné ceny závisí na regionu, měně, provozu, modelu/SKU a uchování dat.
  Použijte [Azure kalkulačku cen](https://azure.microsoft.com/pricing/calculator/)
  před nasazením a nastavte rozpočet v Azure Cost Management.
- Flask CRUD data jsou v paměti, omezená na jednoho pracovníka a maximálně jednu repliku
  ve výchozím nastavení. Při restartu nebo scale-to-zero data zmizí. Nejedná se o trvalé úložiště.
- Mikroslužba produktu zpřístupňuje pouze GET endpointy. Neobsahuje službu objednávek, uživatelskou
  službu, databázi, Service Bus, implementaci v C# nebo Go.
- Prostředky Application Insights automaticky neinstrumentují každou aplikaci.
  Pro skutečně emitovanou telemetrii konzultujte každý příklad.
- Ukázky neimplementují ověřování aplikace. Přidejte identitu, autorizaci,
  trvalé úložiště, řízení sítě, testy a provozní postupy před nasazením do produkce.

## Externí Azure ukázky — klonujte zvlášť

Tyto odkazy odkazují na samostatné repozitáře, **ne lokální příklady**.
Jejich správci zodpovídají za instalační instrukce, implementaci, závislosti a náklady.

| Ukázka | Zaměření |
|---|---|
| [Node.js + MongoDB todo](https://github.com/Azure-Samples/todo-nodejs-mongo) | Node.js aplikace s databází |
| [C# + SQL todo](https://github.com/Azure-Samples/todo-csharp-sql) | C# a Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | Statický frontend s C# Functions a SQL |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Serverless aplikace v Pythonu |
| [Container Apps store API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | Kontejnerizované backend pro obchod |
| [AI chat quickstart](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI chat aplikace |
| [AI agents quickstart](https://github.com/Azure-Samples/get-started-with-ai-agents) | Agentní aplikace |
| [Search + OpenAI demo](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG s vyhledáváním a citacemi |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | Ukázka konverzační AI |
| [Java on Container Apps](https://github.com/Azure-Samples/java-on-aca) | Java mikroservisy |

**Stav upstreamu ověřen 10. prosince 2026:** čtyři `todo-*` repozitáře
a `contoso-chat` v této tabulce jsou **archivovány**. Ponechte je pouze jako historické
reference, nikoli jako aktuální výchozí body pro nasazení. Zbývajících pět repozitářů
nebylo archivováno. Následující [připnutý následný záznam](VALIDATION.md#external-source-pins-and-validation-scope)
zaznamenává 11 dokončených kontrol sestavení komponent/kontrol testů z 20, včetně alternativních
veřejných způsobů distribuce balíčků. Devět jednotek zůstává blokováno; žádná z těchto externích
aplikací v rámci tohoto auditu nedostala nové nasazení v Azure.

Objevte více projektů v [galerii šablon AZD](https://azure.github.io/awesome-azd/).
Nepředpokládejte, že externí projekt podporuje `azd` bez ověření v aktuálním README.

## Struktura repozitáře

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

Tento index neslibuje žádný sdílený adresář `configurations/`, `scripts/` ani testovací složku.
Skutečné soubory a možnosti rozšíření jsou uvedeny v každém průvodci.

## Vyčištění

Pro čtyři ukázky AZD spusťte toto **z vybraného adresáře ukázky**:

```bash
azd down
```

Zkontrolujte výzvu k odstranění. V maloobchodním prostředí odstraňte pouze vyhrazenou skupinu prostředků
kterou jste vytvořili, podle pokynů v její příručce ARM. Po vyčištění zkontrolujte Azure Cost Management
; údaje o fakturaci mohou dorazit později. Ověřte, že odstranění bylo dokončeno,
nikoli pouze odesláno. Neodstraňujte znovu používané projekty Foundry ani trvale nemažte
položky odstraněné s možností obnovení bez samostatného posouzení vlastnictví a výslovného schválení.

## Přispívání

K každému vzoru aplikace přidejte zdrojový kód, infrastrukturu, konfiguraci nasazení, 
kroky nastavení a ověření, omezení a instrukce pro vyčištění. Označte materiály týkající se 
pouze architektury a neúplné ukázky explicitně.
Nehlaste připravenost do produkce bez nasazovacích, funkčních a provozních testů.

[FAQ](../resources/faq.md) · [Studijní příručka](../resources/study-guide.md) ·
[Nahlásit problém](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->