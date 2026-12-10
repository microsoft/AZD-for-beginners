# Workshop AZD para desenvolvedores de IA

> Orientações de origem revisadas com base no AZD 1.37.2 em 4 de novembro de 2026. As capturas de tela são ilustrativas; a disponibilidade dos serviços, os rótulos do portal e os padrões dos modelos podem mudar.

> [!IMPORTANT]  
> **Este workshop conta com um guia que você pode visualizar no navegador local. Para começar, abra o repositório no GitHub Codespaces, em um contêiner de desenvolvimento ou em um clone local com o MkDocs instalado — depois, aguarde até ver um terminal ativo do VS Code e digite:**  
> Na raiz do repositório do curso, instale `requirements-dev.txt` e, em seguida, execute `python -m mkdocs serve --config-file workshop/mkdocs.yml` em primeiro plano.
> **Você verá uma janela pop-up para abrir a página de visualização em um navegador.**

Boas-vindas ao workshop prático sobre Azure Developer CLI (AZD), com foco na implantação de aplicativos de IA. Este workshop ajuda você a adquirir uma compreensão prática dos modelos AZD em 3 etapas:

1. **Descoberta** - encontre o modelo ideal para você.
1. **Implantação** - implante e valide se tudo funciona
1. **Personalização** - modifique e itere para deixá-lo com a sua cara!

Ao longo deste workshop, você também conhecerá ferramentas e fluxos de trabalho essenciais para desenvolvedores, que ajudarão a simplificar sua jornada de desenvolvimento de ponta a ponta.

| | | 
|:---|:---|
| **📚 Página inicial do curso**| [AZD para iniciantes](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md)|
| **📖 Documentação** | [Primeiros passos com modelos de IA](https://learn.microsoft.com/en-us/azure/ai-foundry/how-to/develop/ai-template-get-started)|
| **🛠️Modelos de IA** | [Modelos do Microsoft Foundry](https://ai.azure.com/templates) |
|**🚀 Próximas etapas** | [Aceite o desafio](instructions/7-Wrap-up.md#4-workshop-challenge) |
| | |

## Visão geral do workshop

**Duração:** 3-4 horas  
**Nível:** Iniciante a intermediário  
**Pré-requisitos:** Familiaridade com Azure, conceitos de IA, VS Code e ferramentas de linha de comando.

Este é um workshop prático em que você aprende fazendo. Depois de concluir os exercícios, recomendamos que você consulte o currículo AZD para iniciantes para continuar sua jornada de aprendizado sobre as melhores práticas de segurança e produtividade.

| Duração| Módulo  | Objetivo |
|:---|:---|:---|
| 15 min | Introdução | Apresentar o contexto e entender os objetivos |
| 30 min | Selecionar um modelo de IA | Explorar as opções e escolher um modelo inicial | 
| 30 min | Validar o modelo de IA | Implantar a solução padrão no Azure |
| 30 min | Analisar o modelo de IA | Explorar a estrutura e a configuração |
| 30 min | Configurar o modelo de IA | Ativar e experimentar os recursos disponíveis |
| 30 min | Personalizar o modelo de IA | Adaptar o modelo às suas necessidades |
| 30 min | Desmontar a infraestrutura | Limpar e liberar recursos |
| 15 min | Encerramento e próximas etapas | Recursos de aprendizagem, desafio do workshop |
| | |

## O que você aprenderá

Pense no modelo AZD como um ambiente de aprendizagem para explorar vários recursos e ferramentas de desenvolvimento de ponta a ponta no Microsoft Foundry. Ao final deste workshop, você deverá ter uma compreensão intuitiva de várias ferramentas e conceitos nesse contexto.

| Conceito  | Objetivo |
|:---|:---|
| **Azure Developer CLI** | Entender os comandos e fluxos de trabalho da ferramenta|
| **Modelos AZD**| Entender a estrutura e a configuração do projeto|
| **Agente de IA do Azure**| Provisionar e implantar um projeto do Microsoft Foundry  |
| **Azure AI Search**| Habilitar a engenharia de contexto com agentes |
| **Observabilidade**| Explorar rastreamento, monitoramento e avaliações |
| **Red teaming**| Explorar testes adversariais e medidas de mitigação |
| | |

## Módulos do workshop

Pronto para começar? Navegue pelos módulos do workshop:

- [Módulo 1: Selecionar um modelo de IA](instructions/1-Select-AI-Template.md)
- [Módulo 2: Validar o modelo de IA](instructions/2-Validate-AI-Template.md) 
- [Módulo 3: Analisar o modelo de IA](instructions/3-Deconstruct-AI-Template.md)
- [Módulo 4: Configurar o modelo de IA](instructions/4-Configure-AI-Template.md)
- [Módulo 5: Personalizar o modelo de IA](instructions/5-Customize-AI-Template.md)
- [Módulo 6: Desmontar a infraestrutura](instructions/6-Teardown-Infrastructure.md)
- [Módulo 7: Encerramento e próximas etapas](instructions/7-Wrap-up.md)

## Tem comentários?

Abra uma issue neste repositório (marque-a com `Workshop`) ou junte-se a nós no [Discord](https://aka.ms/foundry/discord) e publique no nosso canal `#get-help`

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->