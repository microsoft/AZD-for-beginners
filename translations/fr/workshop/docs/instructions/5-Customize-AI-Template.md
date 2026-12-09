# 5. Personnaliser un modèle

[!TIP]
> **À LA FIN DE CE MODULE, VOUS SAUREZ :**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Établir une référence

Utilisez le dépôt initialisé [Démarrer avec des agents IA](https://github.com/Azure-Samples/get-started-with-ai-agents) des modules précédents. Notez la révision du modèle, la version d’AZD, l’environnement sélectionné, le déploiement du modèle et les questions d’exemple qui fonctionnent avant d’apporter des modifications.

L’exemple implémente une application de clavardage reposant sur un agent. Il ne devient **pas** un système de vente au détail à deux agents simplement en définissant des variables d’environnement ou en enregistrant des fichiers d’instructions supplémentaires. L’ajout d’agents, de gestionnaires d’outils, du routage, de l’autorisation et de l’accès aux données nécessite du code applicatif.

Dans Foundry, inspectez les instructions et les outils de l’agent actuellement déployé. Testez une question factuelle, une question de recherche d’informations et une question à laquelle les données d’exemple ne permettent pas de répondre. Vérifiez les citations par rapport aux documents sources réels plutôt que de supposer qu’une réponse fluide est correcte.

## 5.2 Personnaliser la recherche d’informations

Le modèle prend en charge la recherche basée sur des fichiers et l’intégration facultative d’Azure AI Search. Suivez le [guide actuel d’AI Search](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) pour l’indexation et la configuration des outils.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

L’activation du service n’est qu’une étape de la recherche d’informations. Avant de charger vos propres données :

1. Vérifiez que vous avez l’autorisation d’utiliser les documents et supprimez les informations sensibles.
2. Sélectionnez un modèle d’incorporation pris en charge dans votre région et définissez sa version compatible, son type de déploiement et ses dimensions vectorielles.
3. Créez/remplissez l’index en suivant le processus documenté de l’exemple.
4. Configurez l’outil de recherche d’informations de l’agent pour qu’il utilise cet index.
5. Testez la recherche d’informations, les citations, l’autorisation et le comportement lorsqu’aucun document pertinent n’existe.

Ne passez pas de `text-embedding-3-small` à un autre modèle d’incorporation sans vérifier les dimensions et reconstruire/réindexer les vecteurs si nécessaire. Un nom tel que `retail-products` ne constitue ni un catalogue implémenté ni une stratégie de contrôle d’accès.

## 5.3 Traçage et surveillance

Suivez le [guide d’observabilité de l’exemple](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Assurez-vous que la ressource et la connexion Application Insights requises existent déjà ; si vous modifiez les paramètres de l’infrastructure, utilisez `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Envoyez une requête de test, puis inspectez les journaux d’application de Container App et la vue de traçage de l’agent dans Foundry. Vérifiez la latence, les appels d’outils, les erreurs et la corrélation entre la requête et la trace. Ne supposez pas que la télémétrie est connectée uniquement parce que le déploiement a réussi.

Laissez `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` désactivé, sauf si vous avez explicitement examiné le consentement, la rédaction, la rétention et les contrôles d’accès. Les traces peuvent contenir des arguments d’outils ou le contenu de documents sensibles, même lorsque les journaux d’application ordinaires semblent inoffensifs.

## 5.4 Évaluation de l’agent

Le point d’entrée d’évaluation de l’exemple est maintenant [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), et non un répertoire `evals/`. À partir de la racine de l’exemple, utilisez un environnement Python qui répond aux exigences documentées :

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Avant de lancer l’exécution, remplissez les [conditions préalables à l’évaluation](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). Les tests chargent la configuration à partir de `.azure/<environment>/.env` sélectionné ; vérifiez que l’environnement souhaité est sélectionné. Les entrées importantes comprennent :

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, au format exigé par l’exemple actuel (la version examinée utilise `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, utilisé comme déploiement du modèle juge

Examinez les tests pour comprendre le choix de l’évaluateur, les seuils, les rôles requis et les coûts des modèles. Une exécution terminée ne constitue pas automatiquement un contrôle qualité réussi ; examinez les scores, les cas en échec/en erreur et les résultats Foundry associés.

### Extension d’évaluations AZD distincte

Le test Python ci-dessus est un **flux de travail propre à l’exemple**. L’extension facultative `azure.ai.evaluations` est un flux de travail différent, avec sa propre configuration `evals/azure.eval.yaml`. Elle s’installe séparément et n’est pas incluse dans le bundle `microsoft.foundry` 1.0 généralement disponible :

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

Pour une configuration complète de l’extension, consultez [les flux de travail d’évaluation et la migration](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). Depuis agents extension beta.22, n’utilisez pas les commandes `azd ai agent eval` supprimées. L’installation de l’extension d’évaluations ne convertit pas les tests Python de l’exemple et ne crée pas automatiquement de configuration d’évaluation.

Pour un **exercice distinct sur un agent hébergé en disponibilité générale**, utilisez un dossier vide en dehors de l’exemple de cet atelier et suivez le [parcours guidé Foundry du local au cloud](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Il nécessite AZD 1.37.0+, le bundle `microsoft.foundry`, Python 3.13+ et la version actuelle d’uv. Vous examinerez `azure.yaml`, effectuerez des tests localement avec Agent Inspector, déploierez le code source pour une compilation Foundry à distance et générerez/examinerez un jeu de données et un barème avant de configurer `azd ai eval init --name quality`. Ne remplacez pas les tests de cet exemple et ne supposez pas que l’installation du bundle modifie son modèle d’hébergement.

## 5.5 Tests d’intrusion IA et évaluation continue

L’exemple actuel fournit [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Remplissez ses conditions préalables et examinez la cible prévue et les coûts avant de lancer l’exécution :

```bash
pytest tests/test_red_teaming.py -s
```

Utilisez un déploiement de test autorisé et des données synthétiques. Examinez les attaques et les résultats générés ; cette analyse ne prouve pas qu’une application est sécurisée ou conforme.

Le [guide d’observabilité](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) décrit également l’évaluation continue configurée au démarrage du conteneur. Elle évalue les interactions réelles des utilisateurs, et non le trafic de test généré, et la prise en charge des évaluateurs varie selon la région. Sans interaction, aucune entrée d’évaluation n’est créée. Vérifiez la version installée de l’exemple et la configuration de l’évaluateur au lieu de supposer que tous les déploiements ont les mêmes paramètres par défaut.

L’authentification est distincte de l’évaluation. Suivez la configuration d’identité/d’accès documentée pour l’exemple. Aucun « mécanisme d’authentification de base de secours » documenté ne permet de protéger un point de terminaison public.

## 5.6 Exercice de conception : personnalisation pour le commerce de détail

> [!WARNING]
> **Exercice de conception, pas un déploiement terminé**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Rédigez un court plan qui aborde les points suivants :

| Domaine | Décision et éléments à recueillir |
|------|----------------------------------|
| Responsabilités de l’agent | Commencez avec un seul agent, ou justifiez la séparation entre les agents Shopper et Loyalty et la logique de routage |
| Données | Définissez un jeu de données synthétiques de catalogue/récompenses et la responsabilité des mises à jour |
| Outils | Implémentez d’abord des gestionnaires en lecture seule ; précisez l’autorisation et la validation pour toute écriture |
| Modèles | Choisissez des combinaisons de modèles/versions/SKU disponibles et vérifiez le quota ; évitez de provisionner des modèles inutilisés |
| Recherche d’informations | Définissez l’indexation, les dimensions d’incorporation, les citations et les contrôles d’accès au niveau du document |
| Évaluation | Ajoutez des cas de réponse attendue, de question non prise en charge, d’utilisation d’outils et de sécurité, avec des seuils explicites |
| Exploitation | Définissez la télémétrie, les budgets de latence/d’erreurs, les limites de coûts et la responsabilité du nettoyage |

L’enregistrement de `custom-agents/shopper-agent-instructions.md` ne fait pas en sorte que l’exemple le charge. Trouvez le code de l’application qui crée/met à jour l’agent, reliez-y les instructions que vous avez examinées et vérifiez la version d’agent obtenue avant les tests. Les instructions ne peuvent pas accorder l’accès à des données ou à des outils que vous n’avez pas implémentés.

Appliquez une modification à la fois, redéployez les composants concernés et relancez vos questions de référence et vos évaluations. Conservez une révision fonctionnelle à des fins de comparaison. Pour trouver de l’inspiration architecturale, consultez le [modèle d’architecture pour le commerce de détail](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), qui n’est pas non plus une application complète pour le commerce de détail.

> [!NOTE]
> **À LA FIN DE CE LABORATOIRE, VOUS DEVRIEZ AVOIR**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Continuez vers [Démanteler l’infrastructure](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->