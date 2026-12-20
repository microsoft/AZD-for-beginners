# Guia de estudos — objetivos de aprendizagem abrangentes

**Navegação pelo percurso de aprendizagem**
- **📚 Página inicial do curso**: [AZD para iniciantes](../README.md)
- **📖 Comece a aprender**: [Capítulo 1: Fundamentos e início rápido](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Acompanhamento do progresso**: [Conclusão do curso](../README.md#-course-completion--certification)

## Introdução

Este guia de estudos abrangente apresenta objetivos de aprendizagem estruturados, conceitos-chave, exercícios práticos e materiais de avaliação para ajudar você a dominar o Azure Developer CLI (azd). Use este guia para acompanhar seu progresso e garantir que abordou todos os tópicos essenciais.

## Objetivos de aprendizagem

Ao concluir este guia de estudos, você será capaz de:
- Dominar todos os conceitos fundamentais e avançados do Azure Developer CLI
- Desenvolver habilidades práticas para implantar e gerenciar aplicativos do Azure
- Ganhar confiança para solucionar problemas e otimizar implantações
- Entender práticas de implantação prontas para produção e considerações de segurança

## Resultados de aprendizagem

Após concluir todas as seções deste guia de estudos, você será capaz de:
- Projetar, implantar e gerenciar arquiteturas completas de aplicativos usando azd
- Implementar estratégias abrangentes de monitoramento, segurança e otimização de custos
- Solucionar problemas complexos de implantação de forma independente
- Criar modelos personalizados e contribuir com a comunidade azd

## Estrutura de aprendizagem em 8 capítulos

Use o [registro de validação de amostra datado](../examples/VALIDATION.md) junto com
este guia. A referência de dezembro é **azd 1.40.2**; o mínimo do pacote Foundry,
**1.37.0,** não é uma afirmação de que essa seja a versão mais recente. Um teste básico é uma verificação simples
de um serviço real em execução, como sua resposta de integridade. Uma compilação bem-sucedida
por si só não comprova que o serviço foi implantado ou funciona.

Comece pelo [percurso de aprendizagem de aplicativos locais](../examples/README.md#recommended-learning-path).
Use entradas geradas e autenticação de identidade do Microsoft Entra, não chaves de API salvas
nem dados reais de clientes. O scaffold de varejo e os projetos externos têm limites
distintos de implementação, rede de pacotes e implantação; use as evidências
registradas para escolher um exercício, em vez de presumir que todos os exemplos estão
prontos para serem executados sem alterações.

### Capítulo 1: Fundamentos e início rápido (Semana 1)
**Duração**: 75 a 120 minutos, incluindo a primeira implantação | **Complexidade**: ⭐

#### Objetivos de aprendizagem
- Entender os principais conceitos e a terminologia do Azure Developer CLI
- Instalar e configurar o AZD com sucesso na sua plataforma de desenvolvimento
- Implantar seu primeiro aplicativo usando um modelo existente
- Navegar com eficiência pela interface de linha de comando do AZD

#### Conceitos-chave a dominar
- Estrutura e componentes de projetos AZD (azure.yaml, infra/, src/)
- Fluxos de trabalho de implantação baseados em modelos
- Noções básicas de configuração de ambiente
- Gerenciamento de grupos de recursos e assinaturas

#### Exercícios práticos
1. **Verificação da instalação**: Instale o AZD e verifique com `azd version`
2. **Primeira implantação**: Implante a [API Flask local](../../../examples/container-app/simple-flask-api) e verifique suas respostas de integridade e CRUD; não comece pelos modelos de tarefas arquivados
3. **Configuração do ambiente**: Configure as variáveis do seu primeiro ambiente
4. **Exploração de recursos**: Navegue pelos recursos implantados no Portal do Azure
5. **Ambiente de desenvolvimento**: Verifique `azd version` no [contêiner de desenvolvimento](../docs/chapter-01-foundation/dev-containers.md); diferencie o sucesso da compilação da imagem da configuração pós-criação e da inicialização interativa
6. **Verificação da limpeza**: Revise `azd down` para o ambiente selecionado e confirme que seus recursos desapareceram; não limpe nem exclua automaticamente projetos reutilizados

#### Perguntas de avaliação
- Quais são os componentes principais de um projeto AZD?
- Como inicializar um novo projeto a partir de um modelo?
- Qual é a diferença entre `azd up` e `azd deploy`?
- Como gerenciar vários ambientes com o AZD?

---

### Capítulo 2: Desenvolvimento com IA em primeiro lugar (Semana 2)
**Duração**: 4 a 5 horas, incluindo o workshop | **Complexidade**: ⭐⭐

#### Objetivos de aprendizagem
- Integrar os serviços do Microsoft Foundry aos fluxos de trabalho do AZD
- Usar o pacote GA `microsoft.foundry` com AZD 1.37.0 ou posterior para desenvolver agentes hospedados
- Implantar e configurar aplicativos com tecnologia de IA
- Entender RAG (Geração aumentada por recuperação) padrões de implementação
- Gerenciar implantações e escalabilidade de modelos de IA

#### Conceitos-chave a dominar
- Integração do serviço Microsoft Foundry Models e gerenciamento de API
- Configuração do AI Search e indexação vetorial
- Estratégias de implantação de modelos e planejamento de capacidade
- Monitoramento de aplicativos de IA e otimização de desempenho
- Agent Inspector local versus rastreamentos na nuvem, implantação do código-fonte e ativos de avaliação no controle de versão

#### Exercícios práticos
1. **Chat sem senha**: Siga a [CLI de chat local](../../../examples/azure-openai-chat) para provisionar os recursos dedicados e verificar uma resposta sintética e o histórico da conversa
2. **Projeto opcional de RAG**: Revise o [plano de implantação de Search + OpenAI](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) antes de indexar documentos gerados; a compilação da imagem de backend não certifica o aplicativo completo
3. **Configuração de modelos**: Configure vários modelos de IA com finalidades diferentes
4. **Monitoramento de IA**: Implemente o Application Insights para cargas de trabalho de IA
5. **Agente hospedado GA**: Siga o [tutorial de agente hospedado](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); compare as respostas locais e na nuvem, revise um resultado de avaliação e verifique a responsabilidade pela limpeza

#### Perguntas de avaliação
- Como configurar os serviços do Microsoft Foundry Models em um modelo AZD?
- Quais são os principais componentes de uma arquitetura RAG?
- Como gerenciar a capacidade e a escalabilidade dos modelos de IA?
- Quais métricas de monitoramento são importantes para aplicativos de IA?
- Quais extensões estão incluídas em `microsoft.foundry`, e por que as avaliações são instaladas separadamente?
- Por que os testes locais de agentes ainda geram cobranças de modelos do Azure?
- O que `azd down` deixa para trás quando você reutiliza um projeto Foundry existente?
- Por que um CLI de chat local funcional não comprova que um aplicativo de agente hospedado ou RAG foi implantado?

---

### Capítulo 3: Configuração e autenticação (Semana 3)
**Duração**: 90 a 150 minutos, incluindo a prática de integração | **Complexidade**: ⭐⭐

#### Objetivos de aprendizagem
- Dominar estratégias de configuração e gerenciamento de ambientes
- Implementar padrões de autenticação segura e identidade gerenciada
- Organizar recursos com convenções de nomenclatura adequadas
- Configurar implantações em vários ambientes (dev, staging, prod)

#### Conceitos-chave a dominar
- Hierarquia de ambientes e precedência de configuração
- Identidade gerenciada e autenticação de entidade de serviço
- Integração do Key Vault para gerenciamento de segredos
- Gerenciamento de parâmetros específicos de cada ambiente

#### Exercícios práticos
1. **Configuração de vários ambientes**: Configure ambientes dev, staging e prod
2. **Configuração de segurança**: Implemente autenticação com identidade gerenciada
3. **Gerenciamento de segredos**: Integre o Azure Key Vault para dados confidenciais
4. **Gerenciamento de parâmetros**: Crie configurações específicas para cada ambiente

#### Perguntas de avaliação
- Como configurar diferentes ambientes com o AZD?
- Quais são as vantagens de usar identidade gerenciada em vez de entidades de serviço?
- Como gerenciar segredos de aplicativos com segurança?
- Qual é a hierarquia de configuração no AZD?

---

### Capítulo 4: Infraestrutura como código e implantação (Semanas 4 a 5)
**Duração**: 2 a 3 horas de leitura; reserve mais tempo para a implantação | **Complexidade**: ⭐⭐⭐

#### Objetivos de aprendizagem
- Criar e personalizar modelos de infraestrutura Bicep
- Implementar padrões e fluxos de trabalho avançados de implantação
- Entender estratégias de provisionamento de recursos
- Projetar arquiteturas escaláveis com vários serviços

- Implantar aplicativos em contêineres usando o Azure Container Apps e o AZD


#### Conceitos-chave a dominar
- Estrutura de modelos Bicep e práticas recomendadas
- Dependências de recursos e ordenação da implantação
- Arquivos de parâmetros e modularidade de modelos
- Hooks personalizados e automação de implantação
- Padrões de implantação de aplicativos em contêineres (início rápido, produção, microsserviços)

#### Exercícios práticos
1. **Criação de modelos personalizados**: Crie um modelo de aplicativo com vários serviços
2. **Domínio do Bicep**: Crie componentes de infraestrutura modulares e reutilizáveis
3. **Automação da implantação**: Implemente hooks pré/e pós-implantação
4. **Projeto de arquitetura**: Implante uma arquitetura complexa de microsserviços
5. **Implantação de aplicativos em contêineres**: Implante os exemplos de [API Flask simples](../../../examples/container-app/simple-flask-api) e [Arquitetura de microsserviços](../../../examples/container-app/microservices) usando o AZD

#### Perguntas de avaliação
- Como criar modelos Bicep personalizados para o AZD?
- Quais são as práticas recomendadas para organizar o código de infraestrutura?
- Como lidar com dependências de recursos nos modelos?
- Quais padrões de implantação permitem atualizações sem tempo de inatividade?

---

### Capítulo 5: Soluções de IA multiagente (Semanas 6 a 7)
**Duração**: 2 a 3 horas | **Complexidade**: ⭐⭐⭐⭐

#### Objetivos de aprendizagem
- Projetar e implementar arquiteturas de IA multiagente
- Orquestrar a coordenação e a comunicação entre agentes
- Identificar o trabalho de implementação e monitoramento necessário antes da produção
- Entender a especialização de agentes e os padrões de fluxo de trabalho
- Integrar microsserviços em contêineres como parte de soluções multiagente

#### Conceitos-chave a dominar
- Padrões de arquitetura multiagente e princípios de projeto
- Protocolos de comunicação entre agentes e fluxo de dados
- Estratégias de balanceamento de carga e escalabilidade para agentes de IA
- Monitoramento de produção para sistemas multiagente
- Comunicação entre serviços em ambientes conteinerizados

#### Exercícios práticos
1. **Análise da arquitetura de varejo**: Analise o blueprint de varejo e identifique quais componentes do aplicativo precisam ser implementados antes da implantação
2. **Projeto de agentes**: Especifique o comportamento dos agentes de Cliente e Inventário como trabalho de implementação; os contêineres de varejo não contêm código de agente
3. **Escalabilidade da arquitetura**: Elabore testes de balanceamento de carga e failover, em vez de presumir que eles já estão disponíveis
4. **Monitoramento de produção**: Defina os requisitos de monitoramento e alertas; provisionar o Application Insights não instrumenta um aplicativo
5. **Integração de microsserviços**: Amplie o exemplo de [Arquitetura de microsserviços](../../../examples/container-app/microservices) para oferecer suporte a fluxos de trabalho baseados em agentes
6. **Teste básico opcional de modelo**: Revise o [verificador de inferência sintética](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) de varejo após o provisionamento aprovado separadamente; as quatro implantações são necessárias, e a inferência do modelo não é um teste de ponta a ponta do agente

#### Perguntas de avaliação
- Como projetar padrões eficazes de comunicação multiagente?
- Quais são as principais considerações para escalar cargas de trabalho de agentes de IA?
- Como monitorar e depurar sistemas de IA multiagente?
- Quais padrões de produção garantem a confiabilidade dos agentes de IA?

---

### Capítulo 6: Validação e planejamento pré-implantação (Semana 8)
**Duração**: 2 a 4 horas de leitura; reserve tempo extra para adaptar o laboratório | **Complexidade**: ⭐⭐

#### Objetivos de aprendizagem
- Realizar planejamento abrangente de capacidade e validação de recursos
- Selecionar SKUs ideais do Azure para obter eficiência de custos
- Implementar verificações e validações automatizadas prévias à implantação
- Planejar implantações com estratégias de otimização de custos

#### Conceitos-chave a dominar
- Cotas de recursos do Azure e limitações de capacidade
- Critérios de seleção de SKUs e otimização de custos
- Scripts de validação e testes automatizados
- Planejamento de implantação e avaliação de riscos

#### Exercícios práticos
1. **Análise de capacidade**: Analise os requisitos de recursos dos seus aplicativos
2. **Otimização de SKUs**: Compare e selecione camadas de serviço econômicas
3. **Automação da validação**: Implemente scripts de verificação pré-implantação
4. **Planejamento de custos**: Crie estimativas de custos e orçamentos de implantação

#### Perguntas de avaliação
- Como validar a capacidade do Azure antes da implantação?
- Quais fatores influenciam as decisões de seleção de SKUs?
- Como automatizar a validação pré-implantação?
- Quais estratégias ajudam a otimizar os custos de implantação?
- Por que a validação do ARM e a cota de modelos disponível podem ser aprovadas enquanto um serviço ainda rejeita o provisionamento?
- O que fazer quando o Azure informa uma restrição de provisionamento no nível da conta, em vez de falta de capacidade?

---

### Capítulo 7: Solução de problemas e depuração (Semana 9)
**Duração**: 1 a 1,5 hora | **Complexidade**: ⭐⭐

#### Objetivos de aprendizagem
- Desenvolver abordagens sistemáticas para depurar implantações AZD
- Resolver problemas comuns de implantação e configuração
- Depurar problemas específicos de IA e de desempenho
- Implementar monitoramento e alertas para detectar problemas proativamente

#### Conceitos-chave a dominar
- Técnicas de diagnóstico e estratégias de registro em log
- Padrões comuns de falha e suas soluções
- Monitoramento e otimização de desempenho
- Procedimentos de resposta a incidentes e recuperação

#### Exercícios práticos
1. **Habilidades de diagnóstico**: Pratique com implantações intencionalmente interrompidas
2. **Análise de logs**: Use o Azure Monitor e o Application Insights com eficiência
3. **Ajuste de desempenho**: Otimize aplicativos com desempenho lento
4. **Procedimentos de recuperação**: Implemente backup e recuperação de desastres
5. **Tratamento seguro de falhas**: Remova informações privadas dos dados de diagnóstico; interrompa o processo e entre em contato com o suporte do Azure diante de uma restrição de provisionamento do lado do serviço, em vez de alterar identidades, regiões ou APIs para contorná-la

#### Perguntas de avaliação
- Quais são as falhas mais comuns em implantações AZD?
- Como depurar problemas de autenticação e permissões?
- Quais estratégias de monitoramento ajudam a evitar problemas em produção?
- Como otimizar o desempenho de aplicativos no Azure?

---

### Capítulo 8: Padrões empresariais e de produção (Semanas 10 a 11)
**Duração**: 2 a 3 horas | **Complexidade**: ⭐⭐⭐⭐

#### Objetivos de aprendizagem
- Implementar estratégias de implantação de nível empresarial
- Projetar padrões de segurança e estruturas de conformidade
- Estabelecer monitoramento, governança e gerenciamento de custos
- Criar pipelines escaláveis de CI/e CD com integração do AZD
- Aplicar práticas recomendadas para implantações de aplicativos em contêineres em produção (segurança, monitoramento, custos, CI/e CD)

#### Conceitos-chave a dominar
- Requisitos empresariais de segurança e conformidade
- Estruturas de governança e implementação de políticas
- Monitoramento avançado e gerenciamento de custos
- Integração de CI/e CD e pipelines automatizados de implantação
- Estratégias de implantação blue-green e canário para cargas de trabalho conteinerizadas

#### Exercícios práticos
1. **Segurança empresarial**: Implemente padrões abrangentes de segurança
2. **Estrutura de governança**: Configure o Azure Policy e o gerenciamento de recursos
3. **Monitoramento avançado**: Crie painéis e alertas automatizados
4. **Integração de CI/e CD**: Crie pipelines automatizados de implantação
5. **Aplicativos de Contêiner em Produção**: Aplique segurança, monitoramento e otimização de custos à [Arquitetura de microsserviços](../../../examples/container-app/microservices) de exemplo

#### Perguntas de avaliação
- Como implementar segurança empresarial em implantações do AZD?
- Quais padrões de governança garantem conformidade e controle de custos?
- Como projetar monitoramento escalável para sistemas de produção?
- Quais padrões de CI/CD funcionam melhor com fluxos de trabalho do AZD?

#### Objetivos de aprendizagem
- Entender os fundamentos e os conceitos principais da Azure Developer CLI
- Instalar e configurar o azd com sucesso no seu ambiente de desenvolvimento
- Concluir sua primeira implantação usando um modelo existente
- Navegar pela estrutura do projeto azd e entender seus componentes principais

#### Principais conceitos a dominar
- Modelos, ambientes e serviços
- Estrutura de configuração do azure.yaml
- Comandos básicos do azd (init, up, down, deploy)
- Princípios de Infraestrutura como Código
- Autenticação e autorização do Azure

#### Exercícios práticos

**Exercício 1.1: Instalação e configuração**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**Exercício 1.2: Primeira implantação**
```text
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
```

**Exercício 1.3: Análise da estrutura do projeto**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Perguntas de autoavaliação
1. Quais são os três conceitos principais da arquitetura do azd?
2. Qual é a finalidade do arquivo azure.yaml?
3. Como os ambientes ajudam a gerenciar diferentes destinos de implantação?
4. Quais métodos de autenticação podem ser usados com o azd?
5. O que acontece quando você executa `azd up` pela primeira vez?

---

## Estrutura de acompanhamento do progresso e avaliação
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**Exercício 2.2: Configuração avançada**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**Exercício 2.3: Configuração de segurança**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Perguntas de autoavaliação
1. Como o azd lida com a precedência de variáveis de ambiente?
2. O que são ganchos de implantação e quando você deve usá-los?
3. Como configurar SKUs diferentes para ambientes diferentes?
4. Quais são as implicações de segurança dos diferentes métodos de autenticação?
5. Como gerenciar segredos e dados de configuração confidenciais?

### Módulo 3: Implantação e provisionamento (Semana 4)

#### Objetivos de aprendizagem
- Dominar fluxos de trabalho de implantação e práticas recomendadas
- Entender a Infraestrutura como Código com modelos Bicep
- Implementar arquiteturas complexas com vários serviços
- Otimizar o desempenho e a confiabilidade da implantação

#### Principais conceitos a dominar
- Estrutura e módulos de modelos Bicep
- Dependências e ordem dos recursos
- Estratégias de implantação (blue-green, atualizações contínuas)
- Implantações em várias regiões
- Migrações de banco de dados e gerenciamento de dados

#### Exercícios práticos

**Exercício 3.1: Infraestrutura personalizada**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Exercício 3.2: Aplicativo com vários serviços**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Exercício 3.3: Integração com banco de dados**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Perguntas de autoavaliação
1. Quais são as vantagens de usar Bicep em vez de modelos ARM?
2. Como lidar com migrações de banco de dados em implantações do azd?
3. Quais estratégias existem para implantações sem tempo de inatividade?
4. Como gerenciar dependências entre serviços?
5. Quais aspectos devem ser considerados em implantações em várias regiões?

### Módulo 4: Validação pré-implantação (Semana 5)

#### Objetivos de aprendizagem
- Implementar verificações abrangentes antes da implantação
- Dominar o planejamento de capacidade e a validação de recursos
- Entender a seleção de SKU e a otimização de custos
- Criar pipelines de validação automatizados

#### Principais conceitos a dominar
- Cotas e limites de recursos do Azure
- Critérios de seleção de SKU e implicações de custo
- Scripts e ferramentas de validação automatizados
- Metodologias de planejamento de capacidade
- Testes de desempenho e otimização

#### Exercícios práticos

**Exercício 4.1: Planejamento de capacidade**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**Exercício 4.2: Validação prévia**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**Exercício 4.3: Otimização de SKU**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Perguntas de autoavaliação
1. Quais fatores devem influenciar as decisões de seleção de SKU?
2. Como validar a disponibilidade de recursos do Azure antes da implantação?
3. Quais são os principais componentes de um sistema de verificação prévia?
4. Como estimar e controlar os custos de implantação?
5. Qual monitoramento é essencial para o planejamento de capacidade?

### Módulo 5: Solução de problemas e depuração (Semana 6)

#### Objetivos de aprendizagem
- Dominar metodologias sistemáticas de solução de problemas
- Desenvolver especialização na depuração de problemas complexos de implantação
- Implementar monitoramento e alertas abrangentes
- Criar procedimentos de resposta a incidentes e recuperação

#### Principais conceitos a dominar
- Padrões comuns de falha de implantação
- Técnicas de análise e correlação de logs
- Monitoramento e otimização de desempenho
- Detecção e resposta a incidentes de segurança
- Recuperação de desastres e continuidade dos negócios

#### Exercícios práticos

**Exercício 5.1: Cenários de solução de problemas**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Exercício 5.2: Implementação de monitoramento**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**Exercício 5.3: Resposta a incidentes**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Perguntas de autoavaliação
1. Qual é a abordagem sistemática para solucionar problemas em implantações do azd?
2. Como correlacionar logs em vários serviços e recursos?
3. Quais métricas de monitoramento são mais importantes para detectar problemas antecipadamente?
4. Como implementar procedimentos eficazes de recuperação de desastres?
5. Quais são os principais componentes de um plano de resposta a incidentes?

### Módulo 6: Tópicos avançados e práticas recomendadas (Semanas 7 a 8)

#### Objetivos de aprendizagem
- Implementar padrões de implantação de nível empresarial
- Dominar a integração de CI/CD e a automação
- Desenvolver modelos personalizados e contribuir com a comunidade
- Entender os requisitos avançados de segurança e conformidade

#### Principais conceitos a dominar
- CI/Padrões de integração de pipeline de CD
- Desenvolvimento e distribuição de modelos personalizados
- Governança e conformidade empresarial
- Configurações avançadas de rede e segurança
- Otimização de desempenho e gerenciamento de custos

#### Exercícios práticos

**Exercício 6.1: Integração de CI/CD**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Exercício 6.2: Desenvolvimento de modelos personalizados**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Exercício 6.3: Implementação empresarial**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Perguntas de autoavaliação
1. Como integrar o azd aos fluxos de trabalho de CI/CD existentes?
2. Quais são os principais aspectos a considerar no desenvolvimento de modelos personalizados?
3. Como implementar governança e conformidade em implantações do azd?
4. Quais são as práticas recomendadas para implantações em escala empresarial?
5. Como contribuir efetivamente com a comunidade azd?

## Projetos práticos

### Projeto 1: Site de portfólio pessoal
**Complexidade**: Iniciante  
**Duração**: 1 a 2 semanas

Crie e implante um site de portfólio pessoal usando:
- Hospedagem de site estático no Azure Storage
- Configuração de domínio personalizado
- Integração com CDN para desempenho global
- Pipeline de implantação automatizado

**Entregáveis**:
- Site funcional implantado no Azure
- Modelo azd personalizado para implantações de portfólio
- Documentação do processo de implantação
- Análise de custos e recomendações de otimização

### Projeto 2: Aplicativo de gerenciamento de tarefas
**Complexidade**: Intermediário  
**Duração**: 2 a 3 semanas

Crie um aplicativo de gerenciamento de tarefas full stack com:
- Front-end React implantado no App Service
- Back-end de API Node.js com autenticação
- Banco de dados PostgreSQL com migrações
- Monitoramento do Application Insights

**Entregáveis**:
- Aplicativo completo com autenticação de usuários
- Esquema de banco de dados e scripts de migração
- Painéis de monitoramento e regras de alerta
- Configuração de implantação para vários ambientes

### Projeto 3: Plataforma de comércio eletrônico com microsserviços
**Complexidade**: Avançado  
**Duração**: 4 a 6 semanas

Projete e implemente uma plataforma de comércio eletrônico baseada em microsserviços:
- Vários serviços de API (catálogo, pedidos, pagamentos, usuários)
- Integração de fila de mensagens com o Service Bus
- Cache Redis para otimização de desempenho
- Registro em log e monitoramento abrangentes

**Exemplo de referência**: Consulte [Arquitetura de microsserviços](../../../examples/container-app/microservices) para ver um exemplo didático com dois serviços e um guia de implantação. Filas, persistência, autenticação, processamento de pagamentos e reforço para produção são trabalhos de projeto separados.

**Entregáveis**:
- Arquitetura completa de microsserviços
- Padrões de comunicação entre serviços
- Testes e otimização de desempenho
- Implementação de segurança pronta para produção

## Avaliação e certificação

### Verificações de conhecimento

Conclua estas avaliações após cada módulo:

**Avaliação do módulo 1**: Conceitos básicos e instalação
- Perguntas de múltipla escolha sobre os conceitos principais
- Tarefas práticas de instalação e configuração
- Exercício de implantação simples

**Avaliação do módulo 2**: Configuração e ambientes
- Cenários de gerenciamento de ambientes
- Exercícios de solução de problemas de configuração
- Implementação de configuração de segurança

**Avaliação do módulo 3**: Implantação e provisionamento
- Desafios de projeto de infraestrutura
- Cenários de implantação de vários serviços
- Exercícios de otimização de desempenho

**Avaliação do módulo 4**: Validação pré-implantação
- Estudos de caso de planejamento de capacidade
- Cenários de otimização de custos
- Implementação de pipeline de validação

**Avaliação do módulo 5**: Solução de problemas e depuração
- Exercícios de diagnóstico de problemas
- Tarefas de implementação de monitoramento
- Simulações de resposta a incidentes

**Avaliação do módulo 6**: Tópicos avançados
- CI/Projeto de pipeline de CD
- Desenvolvimento de modelos personalizados
- Cenários de arquitetura empresarial

### Projeto final de conclusão

Projete e implemente uma solução completa que demonstre o domínio de todos os conceitos:

**Requisitos**:
- Arquitetura de aplicativo multicamadas
- Vários ambientes de implantação
- Monitoramento e alertas abrangentes
- Implementação de segurança e conformidade
- Otimização de custos e ajuste de desempenho
- Documentação e manuais de operação completos

**Critérios de avaliação**:
- Qualidade da implementação técnica
- Completude da documentação
- Aderência à segurança e às práticas recomendadas
- Otimização de desempenho e custos
- Eficácia da solução de problemas e do monitoramento

## Recursos de estudo e referências

### Documentação oficial
- [Documentação da Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Documentação do Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Centro de Arquitetura do Azure](https://learn.microsoft.com/en-us/azure/architecture/)

### Recursos da comunidade
- [Galeria de modelos AZD](https://azure.github.io/awesome-azd/)
- [Organização Azure-Samples no GitHub](https://github.com/Azure-Samples)
- [Repositório da Azure Developer CLI no GitHub](https://github.com/Azure/azure-dev)

### Ambientes de prática
- [Conta gratuita do Azure](https://azure.microsoft.com/free/)
- [Camada gratuita do Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Ferramentas adicionais
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Pacote de extensões do Azure Tools](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Recomendações de cronograma de estudos

### Estudo em tempo integral (8 semanas)
- **Semanas 1 a 2**: Módulos 1 e 2 (Introdução, configuração)
- **Semanas 3 a 4**: Módulos 3 e 4 (Implantação, pré-implantação)
- **Semanas 5 a 6**: Módulos 5 e 6 (Solução de problemas, tópicos avançados)
- **Semanas 7 a 8**: Projetos práticos e avaliação final

### Estudo em tempo parcial (16 semanas)
- **Semanas 1 a 4**: Módulo 1 (Introdução)
- **Semanas 5 a 7**: Módulo 2 (Configuração e ambientes)
- **Semanas 8 a 10**: Módulo 3 (Implantação e provisionamento)
- **Semanas 11 a 12**: Módulo 4 (Validação pré-implantação)
- **Semanas 13 a 14**: Módulo 5 (Solução de problemas e depuração)
- **Semanas 15 a 16**: Módulo 6 (Tópicos avançados e avaliação)

---

## Estrutura de acompanhamento do progresso e avaliação

### Lista de verificação de conclusão dos capítulos

Acompanhe seu progresso em cada capítulo com estes resultados mensuráveis:

#### 📚 Capítulo 1: Fundamentos e início rápido
- [ ] **Instalação concluída**: AZD instalado e verificado na sua plataforma
- [ ] **Primeira implantação**: Modelo todo-nodejs-mongo implantado com sucesso
- [ ] **Configuração do ambiente**: Primeiras variáveis de ambiente configuradas
- [ ] **Navegação pelos recursos**: Recursos implantados explorados no Portal do Azure
- [ ] **Domínio dos comandos**: Familiaridade com os comandos básicos do AZD

#### 🤖 Capítulo 2: Desenvolvimento com IA em primeiro lugar  
- [ ] **Implantação de modelo de IA**: azure-search-openai-demo implantado com sucesso
- [ ] **Implementação de RAG**: Indexação e recuperação de documentos configuradas
- [ ] **Configuração de modelos**: Vários modelos de IA configurados para diferentes finalidades
- [ ] **Monitoramento de IA**: Application Insights implementado para cargas de trabalho de IA
- [ ] **Otimização de desempenho**: Desempenho do aplicativo de IA ajustado

#### ⚙️ Capítulo 3: Configuração e autenticação
- [ ] **Configuração de vários ambientes**: Ambientes de desenvolvimento, preparação e produção configurados
- [ ] **Implementação de segurança**: Autenticação por identidade gerenciada configurada
- [ ] **Gerenciamento de segredos**: Azure Key Vault integrado para dados confidenciais
- [ ] **Gerenciamento de parâmetros**: Configurações específicas de cada ambiente criadas
- [ ] **Domínio da autenticação**: Padrões de acesso seguro implementados

#### 🏗️ Capítulo 4: Infraestrutura como Código e implantação
- [ ] **Criação de modelo personalizado**: Modelo de aplicativo com vários serviços criado
- [ ] **Domínio do Bicep**: Componentes de infraestrutura modulares e reutilizáveis criados
- [ ] **Automação da implantação**: Ganchos pré/e pós-implantação implementados
- [ ] **Projeto de arquitetura**: Arquitetura complexa de microsserviços implantada
- [ ] **Otimização de modelos**: Modelos otimizados para desempenho e custos

#### 🎯 Capítulo 5: Soluções de IA multiagente
- [ ] **Revisão da arquitetura de varejo**: Componentes ausentes do aplicativo identificados; implementação e validação planejadas
- [ ] **Personalização de agentes**: Comportamentos dos agentes Customer e Inventory modificados
- [ ] **Escalonamento da arquitetura**: Balanceamento de carga e dimensionamento automático implementados
- [ ] **Monitoramento de produção**: Monitoramento e alertas abrangentes configurados
- [ ] **Ajuste de desempenho**: Desempenho do sistema multiagente otimizado

#### 🔍 Capítulo 6: Validação e planejamento pré-implantação
- [ ] **Análise de capacidade**: Analisou os requisitos de recursos dos aplicativos
- [ ] **Otimização de SKUs**: Selecionou camadas de serviço econômicas
- [ ] **Automação de validação**: Implementou scripts de verificação pré-implantação
- [ ] **Planejamento de custos**: Criou estimativas de custos e orçamentos de implantação
- [ ] **Avaliação de riscos**: Identificou e mitigou riscos de implantação

#### 🚨 Capítulo 7: Solução de problemas e depuração
- [ ] **Habilidades de diagnóstico**: Depurou com sucesso implantações intencionalmente interrompidas
- [ ] **Análise de logs**: Usou o Azure Monitor e o Application Insights de forma eficaz
- [ ] **Ajuste de desempenho**: Otimizou aplicativos com baixo desempenho
- [ ] **Procedimentos de recuperação**: Implementou backup e recuperação de desastres
- [ ] **Configuração do monitoramento**: Criou monitoramento proativo e alertas

#### 🏢 Capítulo 8: Padrões de produção e empresariais
- [ ] **Segurança empresarial**: Implementou padrões de segurança abrangentes
- [ ] **Estrutura de governança**: Configurou o Azure Policy e o gerenciamento de recursos
- [ ] **Monitoramento avançado**: Criou painéis e alertas automatizados
- [ ] **CI/Integração de CD**: Criou pipelines de implantação automatizados
- [ ] **Implementação de conformidade**: Atendeu aos requisitos de conformidade empresarial

### Cronograma de aprendizagem e marcos

#### Semanas 1–2: Construção dos fundamentos
- **Marco**: Implantar o primeiro aplicativo de IA usando AZD
- **Validação**: Aplicativo funcional acessível por URL pública
- **Habilidades**: Fluxos de trabalho básicos do AZD e integração de serviços de IA

#### Semanas 3–4: Domínio da configuração
- **Marco**: Implantação em vários ambientes com autenticação segura
- **Validação**: O mesmo aplicativo implantado em desenvolvimento/homologação/produção
- **Habilidades**: Gerenciamento de ambientes e implementação de segurança

#### Semanas 5–6: Especialização em infraestrutura
- **Marco**: Modelo personalizado para um aplicativo complexo com vários serviços
- **Validação**: Modelo reutilizável implantado por outro membro da equipe
- **Habilidades**: Domínio de Bicep e automação de infraestrutura

#### Semanas 7–8: Implementação avançada de IA
- **Marco**: Solução de IA multiagente pronta para produção
- **Validação**: Sistema que lida com cargas de trabalho reais com monitoramento
- **Habilidades**: Orquestração multiagente e otimização de desempenho

#### Semanas 9–10: Preparação para produção
- **Marco**: Implantação de nível empresarial com conformidade integral
- **Validação**: Aprovação na análise de segurança e na auditoria de otimização de custos
- **Habilidades**: Governança, monitoramento e CI/Integração de CD

### Avaliação e certificação

#### Métodos de validação de conhecimentos
1. **Implantações práticas**: Aplicativos funcionais para cada capítulo
2. **Revisões de código**: Avaliação da qualidade de modelos e configurações
3. **Resolução de problemas**: Cenários de solução de problemas e soluções
4. **Ensino entre colegas**: Explicar conceitos a outros alunos
5. **Contribuição para a comunidade**: Compartilhar modelos ou melhorias

#### Resultados do desenvolvimento profissional
- **Projetos de portfólio**: Implantações de aprendizagem e exercícios de arquitetura; a preparação para produção exige implementação e revisão separadas
- **Habilidades técnicas**: Experiência em AZD e implantação de IA segundo os padrões do setor
- **Capacidade de resolver problemas**: Solução independente de problemas e otimização
- **Reconhecimento da comunidade**: Participação ativa na comunidade de desenvolvedores do Azure
- **Avanço na carreira**: Habilidades diretamente aplicáveis a funções de nuvem e IA

#### Métricas de sucesso
- **Taxa de sucesso das implantações**: >95% das implantações concluídas com sucesso
- **Tempo para solucionar problemas**: <30 minutos para problemas comuns
- **Otimização de desempenho**: Melhorias demonstráveis em custo e desempenho
- **Análise de segurança**: Documente os controles e as lacunas restantes em relação aos requisitos da sua organização; a conclusão do curso não certifica a conformidade
- **Transferência de conhecimento**: Capacidade de orientar outros desenvolvedores

### Aprendizagem contínua e participação na comunidade

#### Mantenha-se atualizado
- **Atualizações do Azure**: Acompanhe as notas de versão da CLI do Azure Developer
- **Eventos da comunidade**: Participe de eventos para desenvolvedores de Azure e IA
- **Documentação**: Contribua com a documentação e exemplos da comunidade
- **Ciclo de feedback**: Envie comentários sobre o conteúdo do curso e os serviços do Azure

#### Desenvolvimento de carreira
- **Rede profissional**: Conecte-se com especialistas em Azure e IA
- **Oportunidades para palestrar**: Apresente o que aprendeu em conferências ou encontros
- **Contribuição para código aberto**: Contribua com modelos e ferramentas do AZD
- **Mentoria**: Oriente outros desenvolvedores em sua jornada de aprendizagem do AZD

---

**Navegação por capítulos:**
- **📚 Página inicial do curso**: [AZD para iniciantes](../README.md)
- **📖 Comece a aprender**: [Capítulo 1: Fundamentos e início rápido](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Acompanhamento do progresso**: Acompanhe seu avanço ao longo do abrangente sistema de aprendizagem de 8 capítulos
- **🤝 Comunidade**: [Discord do Azure](https://discord.gg/microsoft-azure) para suporte e discussão

**Acompanhamento do progresso dos estudos**: Use este guia estruturado para dominar a CLI do Azure Developer por meio de uma aprendizagem progressiva e prática, com resultados mensuráveis e benefícios para o desenvolvimento profissional.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->