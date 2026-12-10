# Workshop AZD para programadores de IA

> Orientações de origem revistas com base no AZD 1.37.2 em 4 de novembro de 2026. As capturas de ecrã são ilustrativas; a disponibilidade dos serviços, os nomes apresentados no portal e as predefinições dos modelos podem mudar.

> [!IMPORTANT]  
> **Este workshop inclui um guia que pode pré-visualizar no seu navegador local. Para começar, abra o repositório no GitHub Codespaces, num contentor de desenvolvimento ou num clone local com o MkDocs instalado — depois, aguarde até ver um terminal ativo do VS Code e escreva:**  
> Na raiz do repositório do curso, instale `requirements-dev.txt` e, em seguida, execute `python -m mkdocs serve --config-file workshop/mkdocs.yml` em primeiro plano.
> **Deverá ser apresentada uma janela de pop-up a perguntar se pretende abrir a página de pré-visualização num navegador.**

Bem-vindo ao workshop prático para aprender a Azure Developer CLI (AZD), com foco na implementação de aplicações de IA. Este workshop ajuda-o a adquirir conhecimentos práticos sobre os modelos AZD em 3 passos:

1. **Exploração** - encontre o modelo certo para si.
1. **Implementação** - implemente e valide se funciona
1. **Personalização** - modifique e itere para o tornar seu!

Ao longo deste workshop, também ficará a conhecer ferramentas e fluxos de trabalho essenciais para programadores, que o ajudarão a simplificar o seu percurso de desenvolvimento de ponta a ponta.

| | | 
|:---|:---|
| **📚 Página inicial do curso**| [AZD para principiantes](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md)|
| **📖 Documentação** | [Introdução aos modelos de IA](https://learn.microsoft.com/en-us/azure/ai-foundry/how-to/develop/ai-template-get-started)|
| **🛠️Modelos de IA** | [Modelos do Microsoft Foundry](https://ai.azure.com/templates) |
|**🚀 Próximos passos** | [Aceite o desafio](instructions/7-Wrap-up.md#4-workshop-challenge) |
| | |

## Visão geral do workshop

**Duração:** 3-4 horas  
**Nível:** Principiante a intermédio  
**Pré-requisitos:** Familiaridade com o Azure, conceitos de IA, VS Code e ferramentas de linha de comandos.

Este é um workshop prático em que aprende fazendo. Depois de concluir os exercícios, recomendamos que consulte o currículo AZD para principiantes para continuar o seu percurso de aprendizagem sobre as melhores práticas de segurança e produtividade.

| Tempo| Módulo  | Objetivo |
|:---|:---|:---|
| 15 min | Introdução | Apresentar o tema e compreender os objetivos |
| 30 min | Selecionar um modelo de IA | Explorar as opções e escolher um ponto de partida | 
| 30 min | Validar o modelo de IA | Implementar a solução predefinida no Azure |
| 30 min | Analisar a estrutura do modelo de IA | Explorar a estrutura e a configuração |
| 30 min | Configurar o modelo de IA | Ativar e experimentar as funcionalidades disponíveis |
| 30 min | Personalizar o modelo de IA | Adaptar o modelo às suas necessidades |
| 30 min | Remover a infraestrutura | Limpar e libertar recursos |
| 15 min | Conclusão e próximos passos | Recursos de aprendizagem, desafio do workshop |
| | |

## O que vai aprender

Pense no modelo AZD como um ambiente de aprendizagem para explorar várias capacidades e ferramentas de desenvolvimento de ponta a ponta no Microsoft Foundry. No final deste workshop, deverá ter uma noção intuitiva das várias ferramentas e conceitos neste contexto.

| Conceito  | Objetivo |
|:---|:---|
| **Azure Developer CLI** | Compreender os comandos e os fluxos de trabalho da ferramenta|
| **Modelos AZD**| Compreender a estrutura e a configuração do projeto|
| **Agente de IA do Azure**| Aprovisionar e implementar um projeto do Microsoft Foundry  |
| **Azure AI Search**| Ativar a engenharia de contexto com agentes |
| **Observabilidade**| Explorar o rastreio, a monitorização e as avaliações |
| **Testes de equipa vermelha**| Explorar testes adversariais e medidas de mitigação |
| | |

## Módulos do workshop

Pronto para começar? Percorra os módulos do workshop:

- [Módulo 1: Selecionar um modelo de IA](instructions/1-Select-AI-Template.md)
- [Módulo 2: Validar o modelo de IA](instructions/2-Validate-AI-Template.md) 
- [Módulo 3: Analisar a estrutura do modelo de IA](instructions/3-Deconstruct-AI-Template.md)
- [Módulo 4: Configurar o modelo de IA](instructions/4-Configure-AI-Template.md)
- [Módulo 5: Personalizar o modelo de IA](instructions/5-Customize-AI-Template.md)
- [Módulo 6: Remover a infraestrutura](instructions/6-Teardown-Infrastructure.md)
- [Módulo 7: Conclusão e próximos passos](instructions/7-Wrap-up.md)

## Tem comentários?

Abra uma issue neste repositório (identifique-a com `Workshop`) ou junte-se a nós no [Discord](https://aka.ms/foundry/discord) e publique no nosso canal `#get-help`

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->