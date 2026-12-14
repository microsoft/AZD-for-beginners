# Bezheslový Azure OpenAI chat

Tato ukázka **vytvoří vyhrazený účet Microsoft Foundry, projekt
a nasazení modelu**, a poté spustí Pythonové CLI chatu na vašem počítači. Používá
přihlášení Microsoft Entra a **API Responses v1**. Není potřeba žádný klíč API, heslo,
tajný klíč služby Key Vault ani hostovaná chatovací aplikace.

Výchozí hodnota je `gpt-6.1-sol`, verze `2026-09-29`, `GlobalStandard`, kapacita 10.
Katalog modelů Azure uváděl tuto verzi jako dostupnou `GenerallyAvailable` v oblasti East US 2
k 10. prosinci 2026. Dostupnost a kvóty závisí na vašem předplatném. Před nasazením zkontrolujte
aktuální katalog a [pokyny k životnímu cyklu modelů](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
; nenasazujte zastaralé ani vyřazené verze.

## Co se naučíte

- Zřídit izolovaný projekt Foundry a model pomocí azd/Bicep.
- Udělit přihlášené identitě `Cognitive Services OpenAI User` přístup.
- Používat automatické obnovování tokenů bez ukládání přihlašovacích údajů v aplikaci.
- Uchovávat historii konverzace lokálně a interpretovat využití bez vymýšlení nákladů.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Požadavky

Použijte aktuální stabilní verzi [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(ověřenou verzi: **1.40.2**), Azure CLI a Python **3.11+**. Účet, který provádí
nasazení, musí mít oprávnění vytvářet prostředky Foundry, nasazení modelů a
přiřazení rolí. Inferování používá přihlášenou identitu, nikoli pouze oprávnění ke správě prostředků
.

```bash
azd auth login
az login
azd version
az version
```

Vyberte zamýšlené předplatné pro každý nástroj. Nekopírujte tokeny ani údaje o účtu
do zdrojového kódu, snímků obrazovky, hlášení problémů ani popisů PR.

## Zřízení a spuštění

V kořenovém adresáři úložiště inicializujte prostředí ukázky:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Před potvrzením zkontrolujte změny prostředků a přiřazení rolí. Nejsou zde žádné
aplikační služby v `azure.yaml`; `azd provision` vytváří infrastrukturu.
Projekt se jmenuje `chat-learning` v nově vytvořeném účtu.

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

Očekávaný výstup: zobrazí se název modelu a limit tokenů, následovaný `You:`. Požádejte o
krátký pozdrav. Úspěšná odpověď obsahuje text a nenulový počet tokenů.
SDK používá `DefaultAzureCredential` a automaticky obnovuje tokeny.
Ověřování pomocí místního klíče je v účtu zakázáno.

Příkazy: `stats`, `clear`, a `quit`/`exit`. `clear` odstraní historii konverzace
, ale zachovají součty využití relace. Požadavky nastavují `store=False`; aplikace
uchovává historii pouze v paměti. To nezaručuje, že na straně služby nedochází k
protokolování nebo uchovávání dat: prostudujte zásady nakládání s daty vaší služby.

## Konfigurace a náklady

| Proměnná za běhu | Význam |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Povinný koncový bod prostředku HTTPS bez cesty API |
| `AZURE_OPENAI_MODEL` | Název nasazení; výchozí hodnota `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Limit výstupu včetně uvažování; výchozí hodnota 4096, rozsah 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Volitelná sazba v USD za 1 000 vstupních tokenů |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Volitelná sazba v USD za 1 000 výstupních tokenů |

Nastavte **obě** ceny, nebo žádnou. Bez nich CLI uvádí `not configured`,
nikoli zavádějící odhad nulových nákladů. Sazby se nikdy neodvozují z názvu
nasazení. Odhady nezohledňují slevy za vstupy uložené v mezipaměti, SKU,/oblasti
rozdíly, opakované pokusy ani daně; ověřte [aktuální ceny](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

Chcete-li vybrat jiný aktuální model, změňte `openAIModelName`, `openAIModelVersion`,
a `openAICapacity` v `infra/main.bicep`, ověřte životní cyklus v katalogu/SKU/kvótu
a znovu zřiďte prostředky. Proměnná modelu za běhu pouze vybírá existující nasazení.
Ukázka záměrně vynechává teplotu, kterou nepodporují všechny
uvažovací modely. Používá `max_output_tokens` namísto zastaralého `max_tokens`.

## Ověření a řešení problémů

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Jde o simulované regresní testy, nikoli o důkaz inferování v cloudu. Živé inferování ověřte
spuštěním CLI po zřízení. Otestujte kontext tím, že požádáte model, aby si zapamatoval
`cedar`, a pak se zeptáte, jaké slovo jste uvedli. Přesné znění odpovědi modelu se liší.

- **403:** zkontrolujte přihlášeného tenanta a `Cognitive Services OpenAI User` roli;
  nová přiřazení rolí se mohou projevit až za několik minut.
- **404:** zkontrolujte koncový bod, název nasazení, stav modelu a vybrané prostředí.
- **429:** počkejte a ověřte kvótu v dané oblasti. Neúspěšná kola se nezapisují do místní historie.
- **Neúplná odpověď:** zvyšte rozpočet výstupních tokenů nebo zkontrolujte filtry obsahu.
- **Dlouhá konverzace:** použijte `clear`; ukázka kontext nezkracuje.

Veřejné koncové body jsou povoleny pro účely učení. Před vytvořením hostované služby přidejte ověřování aplikace, síťové
kontroly, vyhodnocování, monitorování a trvalé ukládání dat.
Tento projekt nenasazuje agenty, automatické převzetí služeb při selhání ani produkční zabezpečení.

## Vyčištění

V adresáři této ukázky zkontrolujte přesné prostředky, než potvrdíte odstranění:

```bash
azd down
```

**Migrace:** starší revize vytvořily účet OpenAI založený na klíči API a trezor Key
Vault. Tato revize vytváří odlišnou bezheslovou topologii účtu/projektu
Použijte **nové prostředí**, a poté samostatně zkontrolujte a odstraňte případné staré prostředí;
přírůstkové opětovné nasazení automaticky neodstraní starý trezor/ani tajné klíče.

[API v1 a ověřování](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Přehled příkladů](../README.md) · [Domovská stránka kurzu](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->