# Workshop AZD pro vývojáře AI

> Pokyny ke zdrojům byly ověřeny podle AZD 1.37.2 dne 4. listopadu 2026. Snímky obrazovky jsou pouze ilustrativní; dostupnost služeb, popisky na portálu a výchozí nastavení šablon se mohou změnit.

> [!IMPORTANT]  
> **Tento workshop obsahuje průvodce, jehož náhled si můžete zobrazit v místním prohlížeči. Začněte otevřením repozitáře v GitHub Codespaces, vývojovém kontejneru nebo místní kopii s nainstalovaným MkDocs – počkejte, až se zobrazí aktivní terminál VS Code, a zadejte:**  
> V kořenovém adresáři repozitáře kurzu nainstalujte `requirements-dev.txt`, potom spusťte `python -m mkdocs serve --config-file workshop/mkdocs.yml` v popředí.
> **Mělo by se zobrazit vyskakovací dialogové okno s možností otevřít stránku s náhledem v prohlížeči..**

Vítejte na praktickém workshopu, kde se naučíte používat Azure Developer CLI (AZD) se zaměřením na nasazování aplikací AI. Tento workshop vám ve 3 krocích pomůže získat praktické znalosti o šablonách AZD:

1. **Objevování** – najděte šablonu, která vám vyhovuje.
1. **Nasazení** – nasaďte řešení a ověřte, že funguje
1. **Úpravy** – upravte si šablonu a postupně ji přizpůsobte svým potřebám!

Během tohoto workshopu se také seznámíte se základními vývojářskými nástroji a pracovními postupy, které vám pomohou zefektivnit celý vývojový proces.

| | | 
|:---|:---|
| **📚 Domovská stránka kurzu**| [AZD pro začátečníky](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md)|
| **📖 Dokumentace** | [Začněte se šablonami AI](https://learn.microsoft.com/en-us/azure/ai-foundry/how-to/develop/ai-template-get-started)|
| **🛠️Šablony AI** | [Šablony Microsoft Foundry](https://ai.azure.com/templates) |
|**🚀 Další kroky** | [Přijměte výzvu](instructions/7-Wrap-up.md#4-workshop-challenge) |
| | |

## Přehled workshopu

**Délka:** 3–4 hodiny  
**Úroveň:** Od začátečníků po středně pokročilé  
**Předpoklady:** Základní znalost Azure, konceptů AI, VS Code a nástrojů příkazového řádku.

Jde o praktický workshop, při kterém se učíte vlastní činností. Po dokončení cvičení doporučujeme projít si kurikulum AZD pro začátečníky a pokračovat v učení o osvědčených postupech zabezpečení a produktivity.

| Čas| Modul  | Cíl |
|:---|:---|:---|
| 15 min | Úvod | Ujasnění kontextu a pochopení cílů |
| 30 min | Výběr šablony AI | Prozkoumání možností a výběr výchozí šablony | 
| 30 min | Ověření šablony AI | Nasazení výchozího řešení do Azure |
| 30 min | Rozbor šablony AI | Prozkoumání struktury a konfigurace |
| 30 min | Konfigurace šablony AI | Aktivace a vyzkoušení dostupných funkcí |
| 30 min | Přizpůsobení šablony AI | Přizpůsobení šablony vašim potřebám |
| 30 min | Odstranění infrastruktury | Vyčištění a uvolnění prostředků |
| 15 min | Závěr a další kroky | Výukové zdroje, výzva workshopu |
| | |

## Co se naučíte

Představte si šablonu AZD jako výukové prostředí, ve kterém můžete prozkoumat různé možnosti a nástroje pro vývoj od začátku do konce v Microsoft Foundry. Na konci tohoto workshopu byste měli mít intuitivní představu o různých nástrojích a konceptech v této oblasti.

| Koncept  | Cíl |
|:---|:---|
| **Azure Developer CLI** | Seznámení s příkazy nástroje a pracovními postupy|
| **Šablony AZD**| Seznámení se strukturou projektu a konfigurací|
| **Agent Azure AI**| Zřízení a nasazení projektu Microsoft Foundry  |
| **Azure AI Search**| Povolení kontextového inženýrství pomocí agentů |
| **Pozorovatelnost**| Prozkoumání trasování, monitorování a vyhodnocování |
| **Red teaming**| Prozkoumání adversariálního testování a opatření ke zmírnění rizik |
| | |

## Moduly workshopu

Jste připraveni začít? Projděte si moduly workshopu:

- [Modul 1: Výběr šablony AI](instructions/1-Select-AI-Template.md)
- [Modul 2: Ověření šablony AI](instructions/2-Validate-AI-Template.md) 
- [Modul 3: Rozbor šablony AI](instructions/3-Deconstruct-AI-Template.md)
- [Modul 4: Konfigurace šablony AI](instructions/4-Configure-AI-Template.md)
- [Modul 5: Přizpůsobení šablony AI](instructions/5-Customize-AI-Template.md)
- [Modul 6: Odstranění infrastruktury](instructions/6-Teardown-Infrastructure.md)
- [Modul 7: Závěr a další kroky](instructions/7-Wrap-up.md)

## Máte připomínky?

Vytvořte issue v tomto repozitáři (označte ho štítkem `Workshop`) nebo se k nám připojte na [Discordu](https://aka.ms/foundry/discord) a napište do našeho kanálu `#get-help` .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->