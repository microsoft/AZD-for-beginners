# Guia de estudo - objetivos de aprendizagem abrangentes

**Navegação pelo percurso de aprendizagem**
- **📚 Página inicial do curso**: [AZD para principiantes](../README.md)
- **📖 Começar a aprender**: [Capítulo 1: Fundamentos e início rápido](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Acompanhamento do progresso**: [Conclusão do curso](../README.md#-course-completion--certification)

## Introdução

Este guia de estudo abrangente apresenta objetivos de aprendizagem estruturados, conceitos fundamentais, exercícios práticos e materiais de avaliação para ajudar a dominar o Azure Developer CLI (azd). Utilize este guia para acompanhar o seu progresso e garantir que abordou todos os tópicos essenciais.

## Objetivos de aprendizagem

Ao concluir este guia de estudo, irá:
- Dominar todos os conceitos fundamentais e avançados do Azure Developer CLI
- Desenvolver competências práticas na implementação e gestão de aplicações do Azure
- Ganhar confiança na resolução de problemas e na otimização de implementações
- Compreender as práticas de implementação prontas para produção e as considerações de segurança

## Resultados de aprendizagem

Após concluir todas as secções deste guia de estudo, será capaz de:
- Conceber, implementar e gerir arquiteturas de aplicações completas com o azd
- Implementar estratégias abrangentes de monitorização, segurança e otimização de custos
- Resolver problemas complexos de implementação de forma autónoma
- Criar modelos personalizados e contribuir para a comunidade azd

## Estrutura de aprendizagem em 8 capítulos

Utilize o [registo de validação de exemplo datado](../examples/VALIDATION.md) em conjunto com
este guia. A referência de dezembro é **azd 1.40.2**; o mínimo do pacote Foundry,
**1.37.0,** não é uma afirmação de que se trata da versão mais recente. Um teste rápido é uma verificação simples
de um serviço real em execução, como a resposta de estado de funcionamento. Uma compilação bem-sucedida
por si só não prova que o serviço foi implementado ou funciona.

Comece pelo [percurso de aprendizagem da aplicação local](../examples/README.md#recommended-learning-path).
Utilize entradas geradas e autenticação de identidade Microsoft Entra, não chaves de API
guardadas nem dados reais de clientes. O esqueleto de retalho e os projetos externos têm
limites distintos de implementação, rede de pacotes e implementação; utilize as
evidências registadas para escolher um exercício, em vez de presumir que todos os exemplos estão
prontos a executar sem alterações.

### Capítulo 1: Fundamentos e início rápido (Semana 1)
**Duração**: 75 a 120 minutos, incluindo a primeira implementação | **Complexidade**: ⭐

#### Objetivos de aprendizagem
- Compreender os conceitos e a terminologia fundamentais do Azure Developer CLI
- Instalar e configurar o AZD com êxito na sua plataforma de desenvolvimento
- Implementar a primeira aplicação com um modelo existente
- Navegar eficazmente na interface de linha de comandos do AZD

#### Conceitos fundamentais a dominar
- Estrutura e componentes de um projeto AZD (azure.yaml, infra/, src/)
- Fluxos de trabalho de implementação baseados em modelos
- Noções básicas de configuração do ambiente
- Gestão de grupos de recursos e subscrições

#### Exercícios práticos
1. **Verificação da instalação**: Instale o AZD e verifique com `azd version`
2. **Primeira implementação**: Implemente a [API Flask local](../../../examples/container-app/simple-flask-api) e verifique o estado de funcionamento e as respostas CRUD; não comece pelos modelos de tarefas arquivados
3. **Configuração do ambiente**: Configure as primeiras variáveis de ambiente
4. **Exploração de recursos**: Navegue pelos recursos implementados no Portal do Azure
5. **Ambiente de desenvolvimento**: Verifique `azd version` no [contentor de desenvolvimento](../docs/chapter-01-foundation/dev-containers.md); distinga o êxito da compilação da imagem da configuração pós-criação e do arranque interativo
6. **Verificação da limpeza**: Reveja `azd down` para o ambiente selecionado e confirme que os respetivos recursos desaparecem; não purgue nem elimine automaticamente projetos reutilizados

#### Perguntas de avaliação
- Quais são os componentes fundamentais de um projeto AZD?
- Como inicializa um novo projeto a partir de um modelo?
- Qual é a diferença entre `azd up` e `azd deploy`?
- Como gere vários ambientes com o AZD?

---

### Capítulo 2: Desenvolvimento centrado em IA (Semana 2)
**Duração**: 4 a 5 horas, incluindo o workshop | **Complexidade**: ⭐⭐

#### Objetivos de aprendizagem
- Integrar serviços Microsoft Foundry em fluxos de trabalho AZD
- Utilizar o pacote `microsoft.foundry` GA com AZD 1.37.0 ou posterior para o desenvolvimento de agentes alojados
- Implementar e configurar aplicações baseadas em IA
- Compreender padrões de implementação RAG (Geração Aumentada por Recuperação) Gerir implementações e dimensionamento de modelos de IA
- Gerir implementações e dimensionamento de modelos de IA

#### Conceitos fundamentais a dominar
- Integração do serviço Microsoft Foundry Models e gestão de API
- Configuração do AI Search e indexação vetorial
- Estratégias de implementação de modelos e planeamento de capacidade
- Monitorização de aplicações de IA e otimização do desempenho
- Local Agent Inspector versus rastreios na cloud, implementação do código-fonte e recursos de avaliação no controlo de versões

#### Exercícios práticos
1. **Chat sem palavra-passe**: Siga o [CLI de chat local](../../../examples/azure-openai-chat) para aprovisionar os recursos dedicados e verificar uma resposta sintética e o histórico da conversa
2. **Projeto RAG opcional**: Reveja o [plano de implementação do Search + OpenAI](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) antes de indexar documentos gerados; a compilação da imagem de back-end não certifica a aplicação completa
3. **Configuração de modelos**: Configure vários modelos de IA para diferentes finalidades
4. **Monitorização de IA**: Implemente o Application Insights para cargas de trabalho de IA
5. **Agente alojado GA**: Siga o [guia passo a passo do agente alojado](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); compare as respostas locais e na cloud, reveja um resultado de avaliação e verifique quem é responsável pela limpeza

#### Perguntas de avaliação
- Como configura serviços Microsoft Foundry Models num modelo AZD?
- Quais são os componentes fundamentais de uma arquitetura RAG?
- Como gere a capacidade e o dimensionamento de modelos de IA?
- Que métricas de monitorização são importantes para aplicações de IA?
- Que extensões estão incluídas no `microsoft.foundry`, e por que motivo as avaliações são instaladas separadamente?
- Porque é que os testes locais de agentes continuam a gerar custos de modelos do Azure?
- O que é que `azd down` deixa para trás quando reutiliza um projeto Foundry existente?
- Porque é que um CLI de chat local funcional não demonstra que foi implementada uma aplicação de agente alojado ou RAG?

---

### Capítulo 3: Configuração e autenticação (Semana 3)
**Duração**: 90 a 150 minutos, incluindo a prática de integração | **Complexidade**: ⭐⭐

#### Objetivos de aprendizagem
- Dominar estratégias de configuração e gestão de ambientes
- Implementar padrões de autenticação seguros e identidade gerida
- Organizar recursos com convenções de nomenclatura adequadas
- Configurar implementações em vários ambientes (dev, staging, prod)

#### Conceitos fundamentais a dominar
- Hierarquia de ambientes e precedência da configuração
- Autenticação de identidade gerida e entidade de serviço
- Integração do Key Vault para gestão de segredos
- Gestão de parâmetros específicos de cada ambiente

#### Exercícios práticos
1. **Configuração de vários ambientes**: Configure os ambientes dev, staging e prod
2. **Configuração de segurança**: Implemente a autenticação de identidade gerida
3. **Gestão de segredos**: Integre o Azure Key Vault para dados confidenciais
4. **Gestão de parâmetros**: Crie configurações específicas de cada ambiente

#### Perguntas de avaliação
- Como configura diferentes ambientes com o AZD?
- Quais são as vantagens de utilizar identidade gerida em vez de entidades de serviço?
- Como gere os segredos das aplicações de forma segura?
- Qual é a hierarquia de configuração no AZD?

---

### Capítulo 4: Infraestrutura como código e implementação (Semanas 4–5)
**Duração**: 2 a 3 horas de leitura; reserve tempo adicional para a implementação | **Complexidade**: ⭐⭐⭐

#### Objetivos de aprendizagem
- Criar e personalizar modelos de infraestrutura Bicep
- Implementar padrões e fluxos de trabalho avançados de implementação
- Compreender estratégias de aprovisionamento de recursos
- Conceber arquiteturas escaláveis com vários serviços

- Implementar aplicações em contentores com o Azure Container Apps e o AZD


#### Conceitos fundamentais a dominar
- Estrutura dos modelos Bicep e boas práticas
- Dependências de recursos e ordem de implementação
- Ficheiros de parâmetros e modularidade dos modelos
- Hooks personalizados e automatização da implementação
- Padrões de implementação de aplicações em contentores (início rápido, produção, microsserviços)

#### Exercícios práticos
1. **Criação de modelos personalizados**: Crie um modelo de aplicação com vários serviços
2. **Domínio de Bicep**: Crie componentes de infraestrutura modulares e reutilizáveis
3. **Automatização da implementação**: Implemente hooks de pré/e pós-implementação
4. **Conceção da arquitetura**: Implemente uma arquitetura complexa de microsserviços
5. **Implementação de aplicações em contentores**: Implemente os exemplos da [API Flask simples](../../../examples/container-app/simple-flask-api) e da [Arquitetura de microsserviços](../../../examples/container-app/microservices) com o AZD

#### Perguntas de avaliação
- Como cria modelos Bicep personalizados para o AZD?
- Quais são as boas práticas para organizar o código de infraestrutura?
- Como gere as dependências de recursos nos modelos?
- Que padrões de implementação permitem atualizações sem tempo de inatividade?

---

### Capítulo 5: Soluções de IA multiagente (Semanas 6–7)
**Duração**: 2 a 3 horas | **Complexidade**: ⭐⭐⭐⭐

#### Objetivos de aprendizagem
- Conceber e implementar arquiteturas de IA multiagente
- Orquestrar a coordenação e a comunicação entre agentes
- Identificar o trabalho de implementação e monitorização necessário antes da produção
- Compreender padrões de especialização de agentes e fluxos de trabalho
- Integrar microsserviços em contentores como parte de soluções multiagente

#### Conceitos fundamentais a dominar
- Padrões de arquitetura multiagente e princípios de conceção
- Protocolos de comunicação entre agentes e fluxo de dados
- Estratégias de balanceamento de carga e dimensionamento para agentes de IA
- Monitorização de produção para sistemas multiagente
- Comunicação entre serviços em ambientes de contentores

#### Exercícios práticos
1. **Análise da arquitetura de retalho**: Analise o modelo de referência de retalho e identifique os componentes da aplicação que têm de ser implementados antes da implementação
2. **Conceção de agentes**: Especifique o comportamento dos agentes Customer e Inventory como trabalho de implementação; os contentores de retalho não contêm código de agente
3. **Dimensionamento da arquitetura**: Elabore testes de balanceamento de carga e tolerância a falhas, em vez de presumir que estão incluídos
4. **Monitorização de produção**: Defina os requisitos de monitorização e alertas; aprovisionar o Application Insights não instrumenta uma aplicação
5. **Integração de microsserviços**: Amplie o exemplo de [Arquitetura de microsserviços](../../../examples/container-app/microservices) para suportar fluxos de trabalho baseados em agentes
6. **Teste rápido opcional do modelo**: Reveja o [verificador de inferência sintética](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) de retalho após aprovisionamento aprovado separadamente; são necessárias as quatro implementações e a inferência do modelo não é um teste integral de agente

#### Perguntas de avaliação
- Como concebe padrões eficazes de comunicação multiagente?
- Quais são as principais considerações para dimensionar cargas de trabalho de agentes de IA?
- Como monitoriza e depura sistemas de IA multiagente?
- Que padrões de produção garantem a fiabilidade dos agentes de IA?

---

### Capítulo 6: Validação e planeamento pré-implementação (Semana 8)
**Duração**: 2 a 4 horas de leitura; reserve tempo adicional para adaptar o laboratório | **Complexidade**: ⭐⭐

#### Objetivos de aprendizagem
- Efetuar um planeamento abrangente da capacidade e validação de recursos
- Selecionar SKUs do Azure ideais em termos de rentabilidade
- Implementar verificações e validações automatizadas antes da execução
- Planear implementações com estratégias de otimização de custos

#### Conceitos fundamentais a dominar
- Quotas de recursos do Azure e limitações de capacidade
- Critérios de seleção de SKU e otimização de custos
- Scripts de validação automatizados e testes
- Planeamento da implementação e avaliação de riscos

#### Exercícios práticos
1. **Análise de capacidade**: Analise os requisitos de recursos das suas aplicações
2. **Otimização de SKU**: Compare e selecione escalões de serviço económicos
3. **Automatização da validação**: Implemente scripts de verificação pré-implementação
4. **Planeamento de custos**: Crie estimativas de custos e orçamentos de implementação

#### Perguntas de avaliação
- Como valida a capacidade do Azure antes da implementação?
- Que fatores influenciam as decisões de seleção de SKU?
- Como automatiza a validação pré-implementação?
- Que estratégias ajudam a otimizar os custos de implementação?
- Porque é que a validação ARM e a quota de modelos disponível podem ser aprovadas, apesar de um serviço continuar a rejeitar o aprovisionamento?
- O que deve fazer quando o Azure comunica uma restrição de aprovisionamento ao nível da conta, em vez de uma falta de capacidade?

---

### Capítulo 7: Resolução de problemas e depuração (Semana 9)
**Duração**: 1 a 1,5 horas | **Complexidade**: ⭐⭐

#### Objetivos de aprendizagem
- Desenvolver abordagens sistemáticas de depuração para implementações AZD
- Resolver problemas comuns de implementação e configuração
- Depurar problemas específicos de IA e problemas de desempenho
- Implementar monitorização e alertas para detetar problemas proativamente

#### Conceitos fundamentais a dominar
- Técnicas de diagnóstico e estratégias de registo
- Padrões de falha comuns e respetivas soluções
- Monitorização e otimização do desempenho
- Procedimentos de resposta a incidentes e recuperação

#### Exercícios práticos
1. **Competências de diagnóstico**: Pratique com implementações deliberadamente avariadas
2. **Análise de registos**: Utilize eficazmente o Azure Monitor e o Application Insights
3. **Afinação do desempenho**: Otimize aplicações com desempenho lento
4. **Procedimentos de recuperação**: Implemente cópias de segurança e recuperação após desastre
5. **Gestão segura de falhas**: Remova informações privadas dos diagnósticos; interrompa e contacte o suporte do Azure perante uma restrição de aprovisionamento do lado do serviço, em vez de alterar identidades, regiões ou APIs para a contornar

#### Perguntas de avaliação
- Quais são as falhas de implementação AZD mais comuns?
- Como depura problemas de autenticação e permissões?
- Que estratégias de monitorização ajudam a prevenir problemas em produção?
- Como otimiza o desempenho de aplicações no Azure?

---

### Capítulo 8: Padrões empresariais e de produção (Semanas 10–11)
**Duração**: 2 a 3 horas | **Complexidade**: ⭐⭐⭐⭐

#### Objetivos de aprendizagem
- Implementar estratégias de implementação de nível empresarial
- Conceber padrões de segurança e estruturas de conformidade
- Estabelecer monitorização, governação e gestão de custos
- Criar pipelines de CI/e CD com integração AZD
- Aplicar boas práticas para implementações de aplicações em contentores em produção (segurança, monitorização, custos, CI/CD)

#### Conceitos fundamentais a dominar
- Requisitos empresariais de segurança e conformidade
- Estruturas de governação e implementação de políticas
- Monitorização avançada e gestão de custos
- CI/integração de CD e pipelines de implementação automatizados
- Estratégias de implementação blue-green e canary para cargas de trabalho em contentores

#### Exercícios práticos
1. **Segurança empresarial**: Implemente padrões de segurança abrangentes
2. **Estrutura de governação**: Configure o Azure Policy e a gestão de recursos
3. **Monitorização avançada**: Crie dashboards e alertas automatizados
4. **CI/Integração de CD**: Crie pipelines de implementação automatizados
5. **Aplicações de contentores em produção**: Aplique segurança, monitorização e otimização de custos à [Arquitetura de microsserviços](../../../examples/container-app/microservices) de exemplo

#### Perguntas de avaliação
- Como implementar segurança empresarial em implementações com AZD?
- Que padrões de governação garantem a conformidade e o controlo de custos?
- Como conceber uma monitorização escalável para sistemas de produção?
- Que padrões de CI/CD funcionam melhor com os fluxos de trabalho do AZD?

#### Objetivos de aprendizagem
- Compreender os fundamentos e os conceitos principais da Azure Developer CLI
- Instalar e configurar o azd com êxito no seu ambiente de desenvolvimento
- Concluir a primeira implementação utilizando um modelo existente
- Navegar pela estrutura do projeto azd e compreender os componentes principais

#### Conceitos-chave a dominar
- Modelos, ambientes e serviços
- Estrutura de configuração de azure.yaml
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

**Exercício 1.2: Primeira implementação**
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
1. Quais são os três conceitos fundamentais da arquitetura do azd?
2. Qual é a finalidade do ficheiro azure.yaml?
3. Como é que os ambientes ajudam a gerir diferentes destinos de implementação?
4. Que métodos de autenticação podem ser utilizados com o azd?
5. O que acontece quando executa `azd up` pela primeira vez?

---

## Acompanhamento do progresso e quadro de avaliação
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
1. Como gere o azd a precedência das variáveis de ambiente?
2. O que são hooks de implementação e quando os deve utilizar?
3. Como configurar SKUs diferentes para ambientes diferentes?
4. Quais são as implicações de segurança dos diferentes métodos de autenticação?
5. Como gerir segredos e dados de configuração confidenciais?

### Módulo 3: Implementação e aprovisionamento (Semana 4)

#### Objetivos de aprendizagem
- Dominar fluxos de trabalho de implementação e práticas recomendadas
- Compreender a Infraestrutura como Código com modelos Bicep
- Implementar arquiteturas complexas com vários serviços
- Otimizar o desempenho e a fiabilidade da implementação

#### Conceitos-chave a dominar
- Estrutura e módulos dos modelos Bicep
- Dependências e ordenação de recursos
- Estratégias de implementação (azul-verde, atualizações contínuas)
- Implementações em várias regiões
- Migrações de bases de dados e gestão de dados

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

**Exercício 3.2: Aplicação com vários serviços**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Exercício 3.3: Integração de bases de dados**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Perguntas de autoavaliação
1. Quais são as vantagens de utilizar Bicep em vez de modelos ARM?
2. Como gerir migrações de bases de dados em implementações com azd?
3. Que estratégias existem para implementações sem tempo de inatividade?
4. Como gerir dependências entre serviços?
5. Quais são as considerações para implementações em várias regiões?

### Módulo 4: Validação pré-implementação (Semana 5)

#### Objetivos de aprendizagem
- Implementar verificações pré-implementação abrangentes
- Dominar o planeamento da capacidade e a validação de recursos
- Compreender a seleção de SKUs e a otimização de custos
- Criar pipelines de validação automatizados

#### Conceitos-chave a dominar
- Quotas e limites dos recursos do Azure
- Critérios de seleção de SKUs e implicações nos custos
- Scripts e ferramentas de validação automatizados
- Metodologias de planeamento da capacidade
- Testes e otimização do desempenho

#### Exercícios práticos

**Exercício 4.1: Planeamento da capacidade**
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

**Exercício 4.3: Otimização de SKUs**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Perguntas de autoavaliação
1. Que fatores devem influenciar as decisões de seleção de SKUs?
2. Como validar a disponibilidade dos recursos do Azure antes da implementação?
3. Quais são os componentes-chave de um sistema de verificação prévia?
4. Como estimar e controlar os custos da implementação?
5. Que monitorização é essencial para o planeamento da capacidade?

### Módulo 5: Resolução de problemas e depuração (Semana 6)

#### Objetivos de aprendizagem
- Dominar metodologias sistemáticas de resolução de problemas
- Desenvolver conhecimentos especializados na depuração de problemas complexos de implementação
- Implementar monitorização e alertas abrangentes
- Criar procedimentos de resposta e recuperação de incidentes

#### Conceitos-chave a dominar
- Padrões comuns de falhas de implementação
- Técnicas de análise e correlação de registos
- Monitorização e otimização do desempenho
- Deteção e resposta a incidentes de segurança
- Recuperação após desastre e continuidade do negócio

#### Exercícios práticos

**Exercício 5.1: Cenários de resolução de problemas**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Exercício 5.2: Implementação da monitorização**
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
1. Qual é a abordagem sistemática para resolver problemas em implementações com azd?
2. Como correlacionar registos em vários serviços e recursos?
3. Que métricas de monitorização são mais importantes para detetar problemas precocemente?
4. Como implementar procedimentos eficazes de recuperação após desastre?
5. Quais são os componentes-chave de um plano de resposta a incidentes?

### Módulo 6: Tópicos avançados e práticas recomendadas (Semanas 7–8)

#### Objetivos de aprendizagem
- Implementar padrões de implementação de nível empresarial
- Dominar a integração e a automatização de CI/CD
- Desenvolver modelos personalizados e contribuir para a comunidade
- Compreender os requisitos avançados de segurança e conformidade

#### Conceitos-chave a dominar
- Integração de pipelines de CI/CD
- Desenvolvimento e distribuição de modelos personalizados
- Governação e conformidade empresarial
- Configurações avançadas de rede e segurança
- Otimização do desempenho e gestão de custos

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
1. Como integrar o azd nos fluxos de trabalho de CI/CD existentes?
2. Quais são as considerações principais para o desenvolvimento de modelos personalizados?
3. Como implementar a governação e a conformidade em implementações com azd?
4. Quais são as práticas recomendadas para implementações à escala empresarial?
5. Como contribuir eficazmente para a comunidade azd?

## Projetos práticos

### Projeto 1: Site de portefólio pessoal
**Complexidade**: Iniciante  
**Duração**: 1–2 semanas

Crie e implemente um site de portefólio pessoal utilizando:
- Alojamento de sites estáticos no Azure Storage
- Configuração de domínio personalizado
- Integração de CDN para desempenho global
- Pipeline de implementação automatizado

**Resultados a entregar**:
- Site funcional implementado no Azure
- Modelo azd personalizado para implementações de portefólios
- Documentação do processo de implementação
- Análise de custos e recomendações de otimização

### Projeto 2: Aplicação de gestão de tarefas
**Complexidade**: Intermédio  
**Duração**: 2–3 semanas

Crie uma aplicação de gestão de tarefas full-stack com:
- Front-end React implementado no App Service
- Back-end de API Node.js com autenticação
- Base de dados PostgreSQL com migrações
- Monitorização do Application Insights

**Resultados a entregar**:
- Aplicação completa com autenticação de utilizadores
- Esquema da base de dados e scripts de migração
- Painéis de monitorização e regras de alerta
- Configuração de implementação em vários ambientes

### Projeto 3: Plataforma de comércio eletrónico baseada em microsserviços
**Complexidade**: Avançado  
**Duração**: 4–6 semanas

Conceba e implemente uma plataforma de comércio eletrónico baseada em microsserviços:
- Vários serviços de API (catálogo, encomendas, pagamentos, utilizadores)
- Integração de filas de mensagens com o Service Bus
- Cache Redis para otimização do desempenho
- Registo e monitorização abrangentes

**Exemplo de referência**: Consulte [Arquitetura de microsserviços](../../../examples/container-app/microservices) para obter um exemplo didático de dois serviços e um guia de implementação. Filas, persistência, autenticação, processamento de pagamentos e reforço para produção são trabalho adicional do projeto.

**Resultados a entregar**:
- Arquitetura completa de microsserviços
- Padrões de comunicação entre serviços
- Testes e otimização do desempenho
- Implementação de segurança pronta para produção

## Avaliação e certificação

### Verificações de conhecimentos

Conclua estas avaliações após cada módulo:

**Avaliação do módulo 1**: Conceitos básicos e instalação
- Perguntas de escolha múltipla sobre os conceitos principais
- Tarefas práticas de instalação e configuração
- Exercício de implementação simples

**Avaliação do módulo 2**: Configuração e ambientes
- Cenários de gestão de ambientes
- Exercícios de resolução de problemas de configuração
- Implementação da configuração de segurança

**Avaliação do módulo 3**: Implementação e aprovisionamento
- Desafios de conceção de infraestrutura
- Cenários de implementação de vários serviços
- Exercícios de otimização do desempenho

**Avaliação do módulo 4**: Validação pré-implementação
- Estudos de caso de planeamento da capacidade
- Cenários de otimização de custos
- Implementação de pipelines de validação

**Avaliação do módulo 5**: Resolução de problemas e depuração
- Exercícios de diagnóstico de problemas
- Tarefas de implementação da monitorização
- Simulações de resposta a incidentes

**Avaliação do módulo 6**: Tópicos avançados
- CI/Conceção de pipelines de CD
- Desenvolvimento de modelos personalizados
- Cenários de arquitetura empresarial

### Projeto final integrador

Conceba e implemente uma solução completa que demonstre o domínio de todos os conceitos:

**Requisitos**:
- Arquitetura de aplicação multicamada
- Vários ambientes de implementação
- Monitorização e alertas abrangentes
- Implementação de segurança e conformidade
- Otimização de custos e afinação do desempenho
- Documentação e manuais de operações completos

**Critérios de avaliação**:
- Qualidade da implementação técnica
- Completude da documentação
- Cumprimento das práticas recomendadas e de segurança
- Otimização do desempenho e dos custos
- Eficácia da resolução de problemas e da monitorização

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
- [Escalão gratuito do Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Ferramentas adicionais
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Pacote de extensões do Azure Tools](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Recomendações para o plano de estudo

### Estudo a tempo inteiro (8 semanas)
- **Semanas 1–2**: Módulos 1–2 (Introdução, configuração)
- **Semanas 3–4**: Módulos 3–4 (Implementação, pré-implementação)
- **Semanas 5–6**: Módulos 5–6 (Resolução de problemas, tópicos avançados)
- **Semanas 7–8**: Projetos práticos e avaliação final

### Estudo a tempo parcial (16 semanas)
- **Semanas 1–4**: Módulo 1 (Introdução)
- **Semanas 5–7**: Módulo 2 (Configuração e ambientes)
- **Semanas 8–10**: Módulo 3 (Implementação e aprovisionamento)
- **Semanas 11–12**: Módulo 4 (Validação pré-implementação)
- **Semanas 13–14**: Módulo 5 (Resolução de problemas e depuração)
- **Semanas 15–16**: Módulo 6 (Tópicos avançados e avaliação)

---

## Acompanhamento do progresso e quadro de avaliação

### Lista de verificação de conclusão dos capítulos

Acompanhe o seu progresso em cada capítulo com estes resultados mensuráveis:

#### 📚 Capítulo 1: Fundamentos e início rápido
- [ ] **Instalação concluída**: AZD instalado e verificado na sua plataforma
- [ ] **Primeira implementação**: Modelo todo-nodejs-mongo implementado com êxito
- [ ] **Configuração do ambiente**: Primeiras variáveis de ambiente configuradas
- [ ] **Navegação pelos recursos**: Recursos implementados explorados no Portal do Azure
- [ ] **Domínio dos comandos**: À vontade com os comandos básicos do AZD

#### 🤖 Capítulo 2: Desenvolvimento centrado na IA  
- [ ] **Implementação de modelo de IA**: azure-search-openai-demo implementado com êxito
- [ ] **Implementação de RAG**: Indexação e recuperação de documentos configuradas
- [ ] **Configuração de modelos**: Vários modelos de IA configurados para diferentes finalidades
- [ ] **Monitorização de IA**: Application Insights implementado para cargas de trabalho de IA
- [ ] **Otimização do desempenho**: Desempenho da aplicação de IA afinado

#### ⚙️ Capítulo 3: Configuração e autenticação
- [ ] **Configuração de vários ambientes**: Ambientes de desenvolvimento, teste e produção configurados
- [ ] **Implementação da segurança**: Autenticação com identidade gerida configurada
- [ ] **Gestão de segredos**: Azure Key Vault integrado para dados confidenciais
- [ ] **Gestão de parâmetros**: Configurações específicas de cada ambiente criadas
- [ ] **Domínio da autenticação**: Padrões de acesso seguro implementados

#### 🏗️ Capítulo 4: Infraestrutura como Código e implementação
- [ ] **Criação de modelos personalizados**: Modelo de aplicação com vários serviços criado
- [ ] **Domínio do Bicep**: Componentes de infraestrutura modulares e reutilizáveis criados
- [ ] **Automatização da implementação**: Hooks pré-/e pós-implementação implementados
- [ ] **Conceção da arquitetura**: Arquitetura complexa de microsserviços implementada
- [ ] **Otimização de modelos**: Modelos otimizados para desempenho e custos

#### 🎯 Capítulo 5: Soluções de IA multiagente
- [ ] **Revisão da arquitetura de retalho**: Componentes em falta na aplicação identificados e respetiva implementação e validação planeadas
- [ ] **Personalização de agentes**: Comportamentos dos agentes Customer e Inventory modificados
- [ ] **Escalabilidade da arquitetura**: Balanceamento de carga e dimensionamento automático implementados
- [ ] **Monitorização de produção**: Monitorização abrangente e alertas configurados
- [ ] **Afinação do desempenho**: Desempenho do sistema multiagente otimizado

#### 🔍 Capítulo 6: Validação e planeamento pré-implementação
- [ ] **Análise de capacidade**: Analisou os requisitos de recursos das aplicações
- [ ] **Otimização de SKUs**: Selecionou níveis de serviço económicos
- [ ] **Automatização da validação**: Implementou scripts de verificação antes da implementação
- [ ] **Planeamento de custos**: Criou estimativas de custos e orçamentos de implementação
- [ ] **Avaliação de riscos**: Identificou e mitigou riscos de implementação

#### 🚨 Capítulo 7: Resolução de problemas e depuração
- [ ] **Competências de diagnóstico**: Depurou com êxito implementações deliberadamente avariadas
- [ ] **Análise de registos**: Utilizou eficazmente o Azure Monitor e o Application Insights
- [ ] **Otimização do desempenho**: Otimizou aplicações com baixo desempenho
- [ ] **Procedimentos de recuperação**: Implementou cópias de segurança e recuperação após desastre
- [ ] **Configuração da monitorização**: Criou monitorização proativa e alertas

#### 🏢 Capítulo 8: Padrões de produção e empresariais
- [ ] **Segurança empresarial**: Implementou padrões de segurança abrangentes
- [ ] **Estrutura de governação**: Configurou o Azure Policy e a gestão de recursos
- [ ] **Monitorização avançada**: Criou dashboards e alertas automatizados
- [ ] **CI/Integração CD**: Criou pipelines de implementação automatizados
- [ ] **Implementação da conformidade**: Cumpriu os requisitos de conformidade empresarial

### Cronograma de aprendizagem e marcos

#### Semana 1-2: Construção de bases
- **Marco**: Implementar a primeira aplicação de IA com AZD
- **Validação**: Aplicação funcional acessível através de um URL público
- **Competências**: Fluxos de trabalho básicos de AZD e integração de serviços de IA

#### Semana 3-4: Domínio da configuração
- **Marco**: Implementação em vários ambientes com autenticação segura
- **Validação**: A mesma aplicação implementada em desenvolvimento/pré-produção/produção
- **Competências**: Gestão de ambientes e implementação de segurança

#### Semana 5-6: Especialização em infraestrutura
- **Marco**: Modelo personalizado para uma aplicação complexa com vários serviços
- **Validação**: Modelo reutilizável implementado por outro membro da equipa
- **Competências**: Domínio do Bicep e automatização da infraestrutura

#### Semana 7-8: Implementação avançada de IA
- **Marco**: Solução de IA multiagente pronta para produção
- **Validação**: Sistema capaz de suportar carga real com monitorização
- **Competências**: Orquestração multiagente e otimização do desempenho

#### Semana 9-10: Preparação para produção
- **Marco**: Implementação de nível empresarial com conformidade integral
- **Validação**: Aprovada na revisão de segurança e na auditoria de otimização de custos
- **Competências**: Governação, monitorização e CI/Integração CD

### Avaliação e certificação

#### Métodos de validação de conhecimentos
1. **Implementações práticas**: Aplicações funcionais para cada capítulo
2. **Revisões de código**: Avaliação da qualidade dos modelos e da configuração
3. **Resolução de problemas**: Cenários e soluções de resolução de problemas
4. **Ensino entre pares**: Explicar conceitos a outros aprendentes
5. **Contributo para a comunidade**: Partilhar modelos ou melhorias

#### Resultados do desenvolvimento profissional
- **Projetos para o portefólio**: Implementações de aprendizagem e exercícios de arquitetura; a preparação para produção requer implementação e revisão separadas
- **Competências técnicas**: Conhecimentos especializados em AZD e implementação de IA, segundo os padrões do setor
- **Capacidades de resolução de problemas**: Resolução de problemas e otimização de forma autónoma
- **Reconhecimento da comunidade**: Participação ativa na comunidade de programadores do Azure
- **Progressão na carreira**: Competências diretamente aplicáveis a funções na cloud e em IA

#### Métricas de sucesso
- **Taxa de sucesso das implementações**: >95% de implementações bem-sucedidas
- **Tempo de resolução de problemas**: <30 minutos para problemas comuns
- **Otimização do desempenho**: Melhorias demonstráveis nos custos e no desempenho
- **Revisão de segurança**: Documente os controlos e as lacunas ainda existentes face aos requisitos da sua organização; a conclusão do curso não certifica a conformidade
- **Transferência de conhecimentos**: Capacidade de orientar outros programadores

### Aprendizagem contínua e envolvimento na comunidade

#### Manter-se a par das novidades
- **Atualizações do Azure**: Acompanhar as notas de versão da Azure Developer CLI
- **Eventos da comunidade**: Participar em eventos para programadores de Azure e IA
- **Documentação**: Contribuir para a documentação e os exemplos da comunidade
- **Ciclo de feedback**: Dar feedback sobre os conteúdos do curso e os serviços do Azure

#### Desenvolvimento da carreira
- **Rede profissional**: Estabelecer contacto com especialistas em Azure e IA
- **Oportunidades para palestrar**: Apresentar aprendizagens em conferências ou encontros
- **Contributo para código aberto**: Contribuir para modelos e ferramentas AZD
- **Mentoria**: Orientar outros programadores no seu percurso de aprendizagem de AZD

---

**Navegação dos capítulos:**
- **📚 Página inicial do curso**: [AZD para principiantes](../README.md)
- **📖 Começar a aprender**: [Capítulo 1: Fundamentos e início rápido](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Acompanhamento do progresso**: Acompanhe a sua evolução ao longo do sistema de aprendizagem abrangente de 8 capítulos
- **🤝 Comunidade**: [Discord do Azure](https://discord.gg/microsoft-azure) para apoio e debate

**Acompanhamento do progresso dos estudos**: Utilize este guia estruturado para dominar a Azure Developer CLI através de uma aprendizagem progressiva e prática, com resultados mensuráveis e benefícios para o desenvolvimento profissional.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->