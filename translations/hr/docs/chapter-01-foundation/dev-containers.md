# Dev Containers i GitHub Codespaces za azd

**Navigacija kroz poglavlja:**
- **📚 Početna stranica tečaja**: [AZD za početnike](../../README.md)
- **📖 Trenutačno poglavlje**: Poglavlje 1 – Osnove i brzi početak
- **⬅️ Prethodno**: [Upotrijebite vlastitu aplikaciju](bring-your-own-app.md)
- **🚀 Sljedeće poglavlje**: [Poglavlje 2: Razvoj uz AI na prvom mjestu](../chapter-02-ai-development/README.md)

> Cilj pregleda naredbi i konfiguracije: `azd 1.37.2` (studeni 2026.). Izrada spremnika i implementacije u Azure nisu provedene u sklopu ovog pregleda.

## Uvod

Instaliranje azd-a, odgovarajućeg jezičnog okruženja, Dockera i Azure CLI-ja na svaki uređaj naporan je posao — i to je glavni razlog zbog kojeg vodič koji „radi na mom uređaju” ne radi kod nekog drugog. Razvojni **kontejner** rješava taj problem tako što cijeli skup alata opisuje u jednoj datoteci. Svi koji otvore projekt u VS Codeu ili GitHub Codespacesu dobivaju potpuno isto okruženje, s već instaliranim azd-om. U ovoj ćete lekciji naučiti kako ga dodati.

## Ciljevi učenja

Po završetku ove lekcije moći ćete:
- Razumjeti što je razvojni kontejner i zašto je koristan za azd
- Dodati minimalnu `.devcontainer/devcontainer.json` u projekt
- Uključiti azd, Azure CLI i Docker putem značajki Dev Container *značajke*
- Otvoriti projekt u GitHub Codespacesu ili VS Codeu

## Ishodi učenja

Po završetku ove lekcije moći ćete:
- Izraditi `devcontainer.json` za projekt azd
- Dodati azd i alate za Azure bez ručnog instaliranja
- Pokrenuti `azd up` iz spremnika ili Codespacea

---

## Što je razvojni kontejner?

Razvojni kontejner razvojno je okruženje temeljeno na Dockeru, definirano datotekom `.devcontainer/devcontainer.json` u vašem repozitoriju. Kada otvorite projekt:

- **VS Code** (s proširenjem Dev Containers) izrađuje spremnik i povezuje se s njim.
- **GitHub Codespaces** izrađuje isti spremnik u oblaku i pruža vam uređivač dostupan u pregledniku.

U oba slučaja svi suradnici dobivaju iste alate — nema potrebe za rješavanjem problema poput „Jeste li instalirali azd?”.

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## 1. korak: izradite datoteku devcontainer

Izradite `.devcontainer/devcontainer.json` u korijenu projekta:

```json
{
  "name": "azd-project",
  "image": "mcr.microsoft.com/devcontainers/base:bookworm",
  "features": {
    "ghcr.io/devcontainers/features/azure-cli:1": {},
    "ghcr.io/azure/azure-dev/azd:0": { "version": "1.40.2" },
    "ghcr.io/devcontainers/features/docker-in-docker:2": {},
    "ghcr.io/devcontainers/features/node:1": {}
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-azuretools.azure-dev",
        "ms-azuretools.vscode-bicep"
      ]
    }
  },
  "forwardPorts": [3000],
  "postCreateCommand": "azd version"
}
```

Uloga pojedinih dijelova:

| Ključ | Namjena |
|-----|---------|
| `image` | Osnovni OS spremnika |
| `features` | Unaprijed pripremljeni instalacijski programi — ovdje: Azure CLI, **azd**, Docker i Node.js |
| `customizations.vscode.extensions` | Automatski instalira proširenja VS Codea za azd i Bicep |
| `forwardPorts` | Izlaže priključak aplikacije pregledniku |
| `postCreateCommand` | Pokreće se jednom nakon izrade spremnika (ovdje služi za osnovnu provjeru) |

> Verzija značajke (`azd:0`) i instalirana verzija CLI-ja nisu iste. Postavite opciju `version` značajke na `"1.40.2"` kako biste fiksirali verziju CLI-ja; nemojte upotrebljavati verziju CLI-ja kao oznaku značajke. Ova je fiksirana verzija osvježena 10. prosinca 2026.; prethodni pregled iz studenoga i dalje je povijesni zapis.

Repozitorij tečaja upotrebljava objavljenu razvojnu/sliku Python 3.15 Debian Bookworm
i Node.js 26 LTS. Slike aplikacije testirane su zasebno;
to ne potvrđuje potpunu izradu za Codespaces ili značajke Dev Containers.

---

## 2. korak: uskladite značajku s jezikom svoje aplikacije

Zamijenite značajku `node` onime koju upotrebljava vaša aplikacija:

```jsonc
// Python project
"ghcr.io/devcontainers/features/python:1": {},

// .NET project
"ghcr.io/devcontainers/features/dotnet:2": {},

// Java project
"ghcr.io/devcontainers/features/java:1": {},

// Go project
"ghcr.io/devcontainers/features/go:1": {}
```

Zadržite `docker-in-docker` pri lokalnoj izradi slika. Konfigurirana udaljena izrada u ACR-u (`docker.remoteBuild: true`) alternativa je; sama vrsta računala domaćina ne zahtijeva uvijek lokalni Docker.

---

## 3. korak: otvorite ga

**U VS Codeu:**
1. Instalirajte proširenje **Dev Containers** .
2. Otvorite mapu projekta.
3. Kliknite **Ponovno otvori u spremniku** kada se prikaže upit (ili pokrenite *Dev Containers: Reopen in Container*).

**U GitHub Codespacesu:**
1. Pošaljite repozitorij na GitHub.
2. Kliknite **Code → Codespaces → Create codespace on main**.
3. Pričekajte da se spremnik izradi — azd će biti spreman u terminalu.

Ako naredba nakon izrade repozitorija ne može preuzeti pakete za Python zbog
neuspješnog TLS rukovanja, najprije provjerite mrežu i smjernice svoje organizacije.
Ako vjerujete javnom zrcalu PyPI-ja Tsinghua i imate dopuštenje za njegovu upotrebu, možete
ponovno pokrenuti naredbu jedanput u terminalu spremnika, bez izmjene konfiguracije
:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Time se zahtjevi za pakete šalju tom zrcalu treće strane, a provjera TLS-a
ostaje uključena. Ovo je zaobilazno rješenje koje se upotrebljava po izboru, a ne obavezno.

---

## 4. korak: implementirajte iz spremnika

azd je unaprijed instaliran u spremniku, pa uobičajeni tijek rada funkcionira bez dodatnih koraka:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **Zašto `--use-device-code`?** U udaljenom spremniku ili Codespaceu nema lokalnog preglednika na koji bi se korisnik mogao preusmjeriti, pa je prijava pomoću koda uređaja pouzdan način. Zalijepit ćete kod u karticu preglednika da biste dovršili prijavu.

---

## Česti problemi

| Problem | Rješenje |
|---------|-----|
| `azd up` ne može izraditi sliku | Dodajte značajku `docker-in-docker` feature |
| Prijava putem preglednika zastaje u Codespacesu | Upotrijebite `azd auth login --use-device-code` |
| Alati se razlikuju među članovima tima | Fiksirajte verziju CLI-ja putem opcije `version` značajke azd te fiksirajte verzije jezičnih okruženja |
| Aplikacija nije dostupna u pregledniku | Dodajte priključak u `forwardPorts` |

---

## Sažetak

- Razvojni kontejner omogućuje svima ponovljivo korištenje istog skupa alata za azd.
- Dodajte azd, Azure CLI i Docker putem značajki Dev Container *značajke*.
- Uskladite jezičnu značajku sa svojom aplikacijom, a za domaćine spremnika zadržite `docker-in-docker` .
- Pri radu u Codespacesu upotrijebite prijavu pomoću koda uređaja.

---

## 🔗 Navigacija

| Smjer | Resurs |
|-----------|----------|
| **Prethodno** | [Upotrijebite vlastitu aplikaciju](bring-your-own-app.md) |
| **Početna stranica poglavlja** | [Poglavlje 1: Osnove i brzi početak](README.md) |
| **Sljedeće poglavlje** | [Poglavlje 2: Razvoj uz AI na prvom mjestu](../chapter-02-ai-development/README.md) |

## 📖 Povezani resursi

- [Instalacija i postavljanje](installation.md)
- [Podsjetnik za naredbe](../../resources/cheat-sheet.md)
- [Službena specifikacija Dev Containers](https://containers.dev/)
- [Značajka azd Dev Container](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->