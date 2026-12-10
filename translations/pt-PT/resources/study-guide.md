# Guia de estudo - Objetivos de aprendizagem abrangentes

**Navegação pelo percurso de aprendizagem**
- **📚 Página inicial do curso**: [AZD para principiantes](../README.md)
- **📖 Começar a aprender**: [Capítulo 1: Fundamentos e início rápido](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Acompanhamento do progresso**: [Conclusão do curso](../README.md#-course-completion--certification)

## Introdução

Este guia de estudo abrangente apresenta objetivos de aprendizagem estruturados, conceitos-chave, exercícios práticos e materiais de avaliação para ajudar a dominar o Azure Developer CLI (azd). Utilize este guia para acompanhar o seu progresso e garantir que abordou todos os tópicos essenciais.

## Objetivos de aprendizagem

Ao concluir este guia de estudo, irá:
- Dominar todos os conceitos fundamentais e avançados do Azure Developer CLI
- Desenvolver competências práticas na implementação e gestão de aplicações do Azure
- Ganhar confiança na resolução de problemas e na otimização de implementações
- Compreender as práticas de implementação prontas para produção e as considerações de segurança

## Resultados de aprendizagem

Após concluir todas as secções deste guia de estudo, será capaz de:
- Conceber, implementar e gerir arquiteturas de aplicações completas utilizando azd
- Implementar estratégias abrangentes de monitorização, segurança e otimização de custos
- Resolver problemas complexos de implementação de forma autónoma
- Criar modelos personalizados e contribuir para a comunidade azd

## Estrutura de aprendizagem em 8 capítulos

### Capítulo 1: Fundamentos e início rápido (Semana 1)
**Duração**: 30-45 minutos | **Complexidade**: ⭐

#### Objetivos de aprendizagem
- Compreender os conceitos fundamentais e a terminologia do Azure Developer CLI
- Instalar e configurar com êxito o AZD na sua plataforma de desenvolvimento
- Implementar a sua primeira aplicação utilizando um modelo existente
- Navegar eficazmente na interface de linha de comandos do AZD

#### Conceitos-chave a dominar
- Estrutura e componentes de um projeto AZD (azure.yaml, infra/, src/)
- Fluxos de trabalho de implementação baseados em modelos
- Noções básicas da configuração de ambientes
- Gestão de grupos de recursos e subscrições

#### Exercícios práticos
1. **Verificação da instalação**: Instale o AZD e verifique com `azd version`
2. **Primeira implementação**: Implemente com êxito o modelo todo-nodejs-mongo
3. **Configuração do ambiente**: Configure as suas primeiras variáveis de ambiente
4. **Exploração de recursos**: Explore os recursos implementados no Portal do Azure

#### Perguntas de avaliação
- Quais são os componentes fundamentais de um projeto AZD?
- Como inicializa um novo projeto a partir de um modelo?
- Qual é a diferença entre `azd up` e `azd deploy`?
- Como gere vários ambientes com o AZD?

---

### Capítulo 2: Desenvolvimento com IA em primeiro lugar (Semana 2)
**Duração**: 4-5 horas, incluindo o workshop | **Complexidade**: ⭐⭐

#### Objetivos de aprendizagem
- Integrar os serviços do Microsoft Foundry com os fluxos de trabalho do AZD
- Utilizar o pacote GA `microsoft.foundry` com o AZD 1.37.0+ para o desenvolvimento de agentes alojados
- Implementar e configurar aplicações com tecnologia de IA
- Compreender os padrões de implementação RAG (Geração Aumentada por Recuperação)
- Gerir implementações e escalabilidade de modelos de IA

#### Conceitos-chave a dominar
- Integração do serviço Microsoft Foundry Models e gestão de API
- Configuração do AI Search e indexação vetorial
- Estratégias de implementação de modelos e planeamento de capacidade
- Monitorização de aplicações de IA e otimização do desempenho
- Local Agent Inspector versus rastreios na cloud, implementação do código-fonte e recursos de avaliação no controlo de versões

#### Exercícios práticos
1. **Implementação de chat com IA**: Implemente o modelo azure-search-openai-demo
2. **Implementação de RAG**: Configure a indexação e a recuperação de documentos
3. **Configuração de modelos**: Configure vários modelos de IA com finalidades diferentes
4. **Monitorização de IA**: Implemente o Application Insights para cargas de trabalho de IA
5. **Agente alojado GA**: Siga o [passo a passo do agente alojado](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); compare as respostas locais e na cloud, reveja um resultado de avaliação e verifique quem é responsável pela limpeza

#### Perguntas de avaliação
- Como configura os serviços Microsoft Foundry Models num modelo AZD?
- Quais são os componentes fundamentais de uma arquitetura RAG?
- Como gere a capacidade e a escalabilidade dos modelos de IA?
- Que métricas de monitorização são importantes para aplicações de IA?
- Que extensões estão incluídas em `microsoft.foundry` e por que razão as avaliações são instaladas em separado?
- Porque é que os testes locais de agentes continuam a gerar custos de modelos do Azure?
- O que é que `azd down` deixa para trás quando reutiliza um projeto Foundry existente?

---

### Capítulo 3: Configuração e autenticação (Semana 3)
**Duração**: 45-60 minutos | **Complexidade**: ⭐⭐

#### Objetivos de aprendizagem
- Dominar as estratégias de configuração e gestão de ambientes
- Implementar padrões de autenticação seguros e identidades geridas
- Organizar recursos com convenções de nomenclatura adequadas
- Configurar implementações em vários ambientes (dev, staging, prod)

#### Conceitos-chave a dominar
- Hierarquia de ambientes e precedência da configuração
- Identidade gerida e autenticação de entidades de serviço
- Integração do Key Vault para gestão de segredos
- Gestão de parâmetros específicos de cada ambiente

#### Exercícios práticos
1. **Configuração de vários ambientes**: Configure os ambientes dev, staging e prod
2. **Configuração de segurança**: Implemente a autenticação por identidade gerida
3. **Gestão de segredos**: Integre o Azure Key Vault para dados confidenciais
4. **Gestão de parâmetros**: Crie configurações específicas de cada ambiente

#### Perguntas de avaliação
- Como configura diferentes ambientes com o AZD?
- Quais são as vantagens de utilizar uma identidade gerida em vez de entidades de serviço?
- Como gere segredos de aplicações de forma segura?
- Qual é a hierarquia de configuração no AZD?

---

### Capítulo 4: Infraestrutura como código e implementação (Semana 4-5)
**Duração**: 1-1.5 horas | **Complexidade**: ⭐⭐⭐

#### Objetivos de aprendizagem
- Criar e personalizar modelos de infraestrutura Bicep
- Implementar padrões e fluxos de trabalho de implementação avançados
- Compreender as estratégias de aprovisionamento de recursos
- Conceber arquiteturas escaláveis com vários serviços

- Implementar aplicações em contentores utilizando o Azure Container Apps e o AZD


#### Conceitos-chave a dominar
- Estrutura dos modelos Bicep e práticas recomendadas
- Dependências entre recursos e ordem de implementação
- Ficheiros de parâmetros e modularidade dos modelos
- Hooks personalizados e automatização da implementação
- Padrões de implementação de aplicações em contentores (início rápido, produção, microsserviços)

#### Exercícios práticos
1. **Criação de modelos personalizados**: Crie um modelo para uma aplicação com vários serviços
2. **Domínio do Bicep**: Crie componentes de infraestrutura modulares e reutilizáveis
3. **Automatização da implementação**: Implemente hooks antes e depois da implementação
4. **Conceção da arquitetura**: Implemente uma arquitetura complexa de microsserviços
5. **Implementação de aplicações em contentores**: Implemente os exemplos [API Flask simples](../../../examples/container-app/simple-flask-api) e [Arquitetura de microsserviços](../../../examples/container-app/microservices) utilizando o AZD

#### Perguntas de avaliação
- Como cria modelos Bicep personalizados para o AZD?
- Quais são as práticas recomendadas para organizar o código de infraestrutura?
- Como gere as dependências entre recursos nos modelos?
- Que padrões de implementação permitem atualizações sem tempo de inatividade?

---

### Capítulo 5: Soluções de IA multiagente (Semana 6-7)
**Duração**: 2-3 horas | **Complexidade**: ⭐⭐⭐⭐

#### Objetivos de aprendizagem
- Conceber e implementar arquiteturas de IA multiagente
- Orquestrar a coordenação e a comunicação entre agentes
- Implementar soluções de IA prontas para produção com monitorização
- Compreender a especialização dos agentes e os padrões de fluxo de trabalho
- Integrar microsserviços em contentores como parte de soluções multiagente

#### Conceitos-chave a dominar
- Padrões de arquitetura multiagente e princípios de conceção
- Protocolos de comunicação entre agentes e fluxo de dados
- Estratégias de balanceamento de carga e escalabilidade para agentes de IA
- Monitorização de produção para sistemas multiagente
- Comunicação entre serviços em ambientes de contentores

#### Exercícios práticos
1. **Análise da arquitetura de retalho**: Analise o esquema de referência de retalho e identifique que componentes da aplicação têm de ser implementados antes da implementação
2. **Personalização de agentes**: Modifique o comportamento dos agentes Customer e Inventory
3. **Escalabilidade da arquitetura**: Implemente o balanceamento de carga e a escalabilidade automática
4. **Monitorização de produção**: Configure a monitorização e os alertas abrangentes
5. **Integração de microsserviços**: Amplie o exemplo [Arquitetura de microsserviços](../../../examples/container-app/microservices) para suportar fluxos de trabalho baseados em agentes

#### Perguntas de avaliação
- Como concebe padrões eficazes de comunicação multiagente?
- Quais são as considerações fundamentais para escalar cargas de trabalho de agentes de IA?
- Como monitoriza e depura sistemas de IA multiagente?
- Que padrões de produção garantem a fiabilidade dos agentes de IA?

---

### Capítulo 6: Validação e planeamento pré-implementação (Semana 8)
**Duração**: 1 hora | **Complexidade**: ⭐⭐

#### Objetivos de aprendizagem
- Efetuar um planeamento abrangente da capacidade e validar os recursos
- Selecionar SKUs do Azure ideais em termos de relação custo-eficácia
- Implementar verificações e validações automatizadas antes da implementação
- Planear implementações com estratégias de otimização de custos

#### Conceitos-chave a dominar
- Quotas e limitações de capacidade dos recursos do Azure
- Critérios de seleção de SKUs e otimização de custos
- Scripts de validação e testes automatizados
- Planeamento da implementação e avaliação de riscos

#### Exercícios práticos
1. **Análise de capacidade**: Analise os requisitos de recursos das suas aplicações
2. **Otimização de SKUs**: Compare e selecione escalões de serviço económicos
3. **Automatização da validação**: Implemente scripts de verificação pré-implementação
4. **Planeamento de custos**: Elabore estimativas de custos e orçamentos de implementação

#### Perguntas de avaliação
- Como valida a capacidade do Azure antes da implementação?
- Que fatores influenciam as decisões de seleção de SKUs?
- Como automatiza a validação pré-implementação?
- Que estratégias ajudam a otimizar os custos de implementação?

---

### Capítulo 7: Resolução de problemas e depuração (Semana 9)
**Duração**: 1-1.5 horas | **Complexidade**: ⭐⭐

#### Objetivos de aprendizagem
- Desenvolver abordagens sistemáticas de depuração para implementações AZD
- Resolver problemas comuns de implementação e configuração
- Depurar problemas específicos de IA e problemas de desempenho
- Implementar monitorização e alertas para detetar problemas proativamente

#### Conceitos-chave a dominar
- Técnicas de diagnóstico e estratégias de registo
- Padrões de falha comuns e respetivas soluções
- Monitorização e otimização do desempenho
- Procedimentos de resposta a incidentes e recuperação

#### Exercícios práticos
1. **Competências de diagnóstico**: Pratique com implementações deliberadamente avariadas
2. **Análise de registos**: Utilize eficazmente o Azure Monitor e o Application Insights
3. **Afinação do desempenho**: Otimize aplicações com desempenho lento
4. **Procedimentos de recuperação**: Implemente cópias de segurança e recuperação após desastre

#### Perguntas de avaliação
- Quais são as falhas de implementação AZD mais comuns?
- Como depura problemas de autenticação e permissões?
- Que estratégias de monitorização ajudam a prevenir problemas em produção?
- Como otimiza o desempenho das aplicações no Azure?

---

### Capítulo 8: Padrões empresariais e de produção (Semana 10-11)
**Duração**: 2-3 horas | **Complexidade**: ⭐⭐⭐⭐

#### Objetivos de aprendizagem
- Implementar estratégias de implementação de nível empresarial
- Conceber padrões de segurança e estruturas de conformidade
- Estabelecer monitorização, governação e gestão de custos
- Criar pipelines de CI/CD escaláveis com integração do AZD
- Aplicar práticas recomendadas para implementações de aplicações em contentores em produção (segurança, monitorização, custos, CI/CD)

#### Conceitos-chave a dominar
- Requisitos empresariais de segurança e conformidade
- Estruturas de governação e implementação de políticas
- Monitorização avançada e gestão de custos
- Integração de CI/CD e pipelines de implementação automatizados
- Estratégias de implementação blue-green e canary para cargas de trabalho em contentores

#### Exercícios práticos
1. **Segurança empresarial**: Implemente padrões de segurança abrangentes
2. **Estrutura de governação**: Configure o Azure Policy e a gestão de recursos
3. **Monitorização avançada**: Crie dashboards e alertas automatizados
4. **Integração de CI/CD**: Crie pipelines de implementação automatizados
5. **Aplicações em contentores em produção**: Aplique segurança, monitorização e otimização de custos ao exemplo [Arquitetura de microsserviços](../../../examples/container-app/microservices)

#### Perguntas de avaliação
- Como implementa segurança empresarial em implementações AZD?
- Que padrões de governação garantem a conformidade e o controlo de custos?
- Como concebe monitorização escalável para sistemas de produção?
- Que padrões de CI/CD funcionam melhor com os fluxos de trabalho do AZD?

#### Objetivos de aprendizagem
- Compreender os fundamentos e os conceitos essenciais do Azure Developer CLI
- Instalar e configurar com êxito o azd no seu ambiente de desenvolvimento
- Concluir a sua primeira implementação utilizando um modelo existente
- Navegar na estrutura de projetos azd e compreender os componentes principais

#### Conceitos-chave a dominar
- Modelos, ambientes e serviços
- Estrutura de configuração de azure.yaml
- Comandos básicos de azd (init, up, down, deploy)
- Princípios de Infraestrutura como código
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
# Deploy a simple web application:
1. Initialize project in an empty directory: azd init --template todo-nodejs-mongo .
2. Review project structure and configuration files
3. Deploy to Azure: azd up
4. Test the deployed application
5. Clean up resources: azd down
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
1. Quais são os três conceitos fundamentais da arquitetura azd?
2. Qual é a finalidade do ficheiro azure.yaml?
3. Como ajudam os ambientes a gerir diferentes destinos de implementação?
4. Que métodos de autenticação podem ser utilizados com azd?
5. O que acontece quando executa `azd up` pela primeira vez?

---

## Acompanhamento do progresso e estrutura de avaliação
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
2. O que são hooks de implementação e quando deve utilizá-los?
3. Como configura SKUs diferentes para ambientes diferentes?
4. Quais são as implicações de segurança dos diferentes métodos de autenticação?
5. Como gere segredos e dados de configuração confidenciais?

### Módulo 3: Implementação e aprovisionamento (Semana 4)

#### Objetivos de aprendizagem
- Dominar os fluxos de trabalho de implementação e as práticas recomendadas
- Compreender a Infraestrutura como código com modelos Bicep
- Implementar arquiteturas complexas com vários serviços
- Otimizar o desempenho e a fiabilidade da implementação

#### Conceitos-chave a dominar
- Estrutura e módulos dos modelos Bicep
- Dependências e ordenação de recursos
- Estratégias de implementação (blue-green, atualizações contínuas)
- Implementações em várias regiões
- Migrações de bases de dados e gestão de dados

#### Exercícios práticos

**Exercício 3.1: Infraestrutura Personalizada**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Exercício 3.2: Aplicação com Vários Serviços**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Exercício 3.3: Integração de Base de Dados**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Perguntas de Autoavaliação
1. Quais são as vantagens de utilizar Bicep em vez de modelos ARM?
2. Como gere as migrações de bases de dados em implementações azd?
3. Que estratégias existem para implementações sem tempo de inatividade?
4. Como gere as dependências entre serviços?
5. Quais são os aspetos a considerar nas implementações em várias regiões?

### Módulo 4: Validação Antes da Implementação (Semana 5)

#### Objetivos de Aprendizagem
- Implementar verificações abrangentes antes da implementação
- Dominar o planeamento da capacidade e a validação de recursos
- Compreender a seleção de SKU e a otimização de custos
- Criar pipelines de validação automatizados

#### Conceitos-Chave a Dominar
- Quotas e limites de recursos do Azure
- Critérios de seleção de SKU e implicações nos custos
- Scripts e ferramentas de validação automatizados
- Metodologias de planeamento da capacidade
- Testes de desempenho e otimização

#### Exercícios Práticos

**Exercício 4.1: Planeamento da Capacidade**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**Exercício 4.2: Validação Prévia**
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

#### Perguntas de Autoavaliação
1. Que fatores devem influenciar as decisões de seleção de SKU?
2. Como valida a disponibilidade de recursos do Azure antes da implementação?
3. Quais são os principais componentes de um sistema de verificação prévia?
4. Como estima e controla os custos de implementação?
5. Que monitorização é essencial para o planeamento da capacidade?

### Módulo 5: Resolução de Problemas e Depuração (Semana 6)

#### Objetivos de Aprendizagem
- Dominar metodologias sistemáticas de resolução de problemas
- Desenvolver conhecimentos especializados na depuração de problemas complexos de implementação
- Implementar monitorização e alertas abrangentes
- Criar procedimentos de resposta a incidentes e recuperação

#### Conceitos-Chave a Dominar
- Padrões comuns de falhas de implementação
- Técnicas de análise e correlação de registos
- Monitorização e otimização do desempenho
- Deteção e resposta a incidentes de segurança
- Recuperação após desastre e continuidade do negócio

#### Exercícios Práticos

**Exercício 5.1: Cenários de Resolução de Problemas**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Exercício 5.2: Implementação da Monitorização**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**Exercício 5.3: Resposta a Incidentes**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Perguntas de Autoavaliação
1. Qual é a abordagem sistemática para resolver problemas em implementações azd?
2. Como correlaciona registos em vários serviços e recursos?
3. Que métricas de monitorização são mais importantes para a deteção precoce de problemas?
4. Como implementa procedimentos eficazes de recuperação após desastre?
5. Quais são os principais componentes de um plano de resposta a incidentes?

### Módulo 6: Tópicos Avançados e Melhores Práticas (Semanas 7-8)

#### Objetivos de Aprendizagem
- Implementar padrões de implementação de nível empresarial
- Dominar a integração e a automatização de CI/CD
- Desenvolver modelos personalizados e contribuir para a comunidade
- Compreender os requisitos avançados de segurança e conformidade

#### Conceitos-Chave a Dominar
- Padrões de integração de pipelines de CI/CD
- Desenvolvimento e distribuição de modelos personalizados
- Governação e conformidade empresarial
- Configurações avançadas de rede e segurança
- Otimização do desempenho e gestão de custos

#### Exercícios Práticos

**Exercício 6.1: Integração de CI/CD**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Exercício 6.2: Desenvolvimento de Modelos Personalizados**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Exercício 6.3: Implementação Empresarial**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Perguntas de Autoavaliação
1. Como integra o azd em fluxos de trabalho de CI/CD existentes?
2. Quais são os principais aspetos a considerar no desenvolvimento de modelos personalizados?
3. Como implementa a governação e a conformidade em implementações azd?
4. Quais são as melhores práticas para implementações à escala empresarial?
5. Como pode contribuir eficazmente para a comunidade azd?

## Projetos Práticos

### Projeto 1: Site de Portefólio Pessoal
**Complexidade**: Iniciante  
**Duração**: 1-2 semanas

Crie e implemente um site de portefólio pessoal utilizando:
- Alojamento de site estático no Azure Storage
- Configuração de domínio personalizado
- Integração de CDN para desempenho global
- Pipeline de implementação automatizado

**Resultados a Entregar**:
- Site funcional implementado no Azure
- Modelo azd personalizado para implementações de portefólios
- Documentação do processo de implementação
- Análise de custos e recomendações de otimização

### Projeto 2: Aplicação de Gestão de Tarefas
**Complexidade**: Intermédio  
**Duração**: 2-3 semanas

Crie uma aplicação de gestão de tarefas full-stack com:
- Frontend React implementado no App Service
- Backend de API Node.js com autenticação
- Base de dados PostgreSQL com migrações
- Monitorização com Application Insights

**Resultados a Entregar**:
- Aplicação completa com autenticação de utilizadores
- Esquema da base de dados e scripts de migração
- Painéis de monitorização e regras de alerta
- Configuração de implementação em vários ambientes

### Projeto 3: Plataforma de Comércio Eletrónico com Microsserviços
**Complexidade**: Avançado  
**Duração**: 4-6 semanas

Conceba e implemente uma plataforma de comércio eletrónico baseada em microsserviços:
- Vários serviços de API (catálogo, encomendas, pagamentos, utilizadores)
- Integração de filas de mensagens com o Service Bus
- Cache Redis para otimização do desempenho
- Registo e monitorização abrangentes

**Exemplo de Referência**: Consulte [Arquitetura de Microsserviços](../../../examples/container-app/microservices) para ver um exemplo didático com dois serviços e um guia de implementação. As filas, a persistência, a autenticação, o processamento de pagamentos e o reforço para produção são trabalhos de projeto separados.

**Resultados a Entregar**:
- Arquitetura completa de microsserviços
- Padrões de comunicação entre serviços
- Testes e otimização do desempenho
- Implementação de segurança pronta para produção

## Avaliação e Certificação

### Testes de Conhecimentos

Conclua estas avaliações após cada módulo:

**Avaliação do Módulo 1**: Conceitos básicos e instalação
- Perguntas de escolha múltipla sobre os conceitos fundamentais
- Tarefas práticas de instalação e configuração
- Exercício de implementação simples

**Avaliação do Módulo 2**: Configuração e ambientes
- Cenários de gestão de ambientes
- Exercícios de resolução de problemas de configuração
- Implementação da configuração de segurança

**Avaliação do Módulo 3**: Implementação e aprovisionamento
- Desafios de conceção de infraestrutura
- Cenários de implementação de vários serviços
- Exercícios de otimização do desempenho

**Avaliação do Módulo 4**: Validação antes da implementação
- Estudos de caso de planeamento da capacidade
- Cenários de otimização de custos
- Implementação de um pipeline de validação

**Avaliação do Módulo 5**: Resolução de problemas e depuração
- Exercícios de diagnóstico de problemas
- Tarefas de implementação da monitorização
- Simulações de resposta a incidentes

**Avaliação do Módulo 6**: Tópicos avançados
- Conceção de pipelines de CI/CD
- Desenvolvimento de modelos personalizados
- Cenários de arquitetura empresarial

### Projeto Final de Síntese

Conceba e implemente uma solução completa que demonstre o domínio de todos os conceitos:

**Requisitos**:
- Arquitetura de aplicação multicamada
- Vários ambientes de implementação
- Monitorização e alertas abrangentes
- Implementação de segurança e conformidade
- Otimização de custos e afinação do desempenho
- Documentação e procedimentos operacionais completos

**Critérios de Avaliação**:
- Qualidade da implementação técnica
- Completude da documentação
- Cumprimento das melhores práticas e dos requisitos de segurança
- Otimização do desempenho e dos custos
- Eficácia da resolução de problemas e da monitorização

## Recursos de Estudo e Referências

### Documentação Oficial
- [Documentação do Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Documentação do Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Centro de Arquitetura do Azure](https://learn.microsoft.com/en-us/azure/architecture/)

### Recursos da Comunidade
- [Galeria de Modelos AZD](https://azure.github.io/awesome-azd/)
- [Organização Azure-Samples no GitHub](https://github.com/Azure-Samples)
- [Repositório do Azure Developer CLI no GitHub](https://github.com/Azure/azure-dev)

### Ambientes de Prática
- [Conta Gratuita do Azure](https://azure.microsoft.com/free/)
- [Escalão Gratuito do Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Ferramentas Adicionais
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Pacote de Extensões do Azure Tools](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Recomendações de Calendário de Estudo

### Estudo a Tempo Inteiro (8 semanas)
- **Semanas 1-2**: Módulos 1-2 (Introdução, Configuração)
- **Semanas 3-4**: Módulos 3-4 (Implementação, Preparação para a implementação)
- **Semanas 5-6**: Módulos 5-6 (Resolução de problemas, Tópicos avançados)
- **Semanas 7-8**: Projetos práticos e avaliação final

### Estudo a Tempo Parcial (16 semanas)
- **Semanas 1-4**: Módulo 1 (Introdução)
- **Semanas 5-7**: Módulo 2 (Configuração e ambientes)
- **Semanas 8-10**: Módulo 3 (Implementação e aprovisionamento)
- **Semanas 11-12**: Módulo 4 (Validação antes da implementação)
- **Semanas 13-14**: Módulo 5 (Resolução de problemas e depuração)
- **Semanas 15-16**: Módulo 6 (Tópicos avançados e avaliação)

---

## Acompanhamento do Progresso e Quadro de Avaliação

### Lista de Verificação da Conclusão dos Capítulos

Acompanhe o seu progresso em cada capítulo com estes resultados mensuráveis:

#### 📚 Capítulo 1: Fundamentos e Início Rápido
- [ ] **Instalação Concluída**: AZD instalado e verificado na sua plataforma
- [ ] **Primeira Implementação**: Modelo todo-nodejs-mongo implementado com êxito
- [ ] **Configuração do Ambiente**: Primeiras variáveis de ambiente configuradas
- [ ] **Navegação pelos Recursos**: Recursos implementados explorados no Portal do Azure
- [ ] **Domínio dos Comandos**: À vontade com os comandos básicos do AZD

#### 🤖 Capítulo 2: Desenvolvimento com IA em Primeiro Lugar  
- [ ] **Implementação de Modelo de IA**: azure-search-openai-demo implementado com êxito
- [ ] **Implementação de RAG**: Indexação e recuperação de documentos configuradas
- [ ] **Configuração de Modelos**: Vários modelos de IA configurados para diferentes fins
- [ ] **Monitorização de IA**: Application Insights implementado para cargas de trabalho de IA
- [ ] **Otimização do Desempenho**: Desempenho da aplicação de IA afinado

#### ⚙️ Capítulo 3: Configuração e Autenticação
- [ ] **Configuração de Vários Ambientes**: Ambientes de desenvolvimento, preparação e produção configurados
- [ ] **Implementação de Segurança**: Autenticação de identidade gerida configurada
- [ ] **Gestão de Segredos**: Azure Key Vault integrado para dados confidenciais
- [ ] **Gestão de Parâmetros**: Configurações específicas por ambiente criadas
- [ ] **Domínio da Autenticação**: Padrões de acesso seguro implementados

#### 🏗️ Capítulo 4: Infraestrutura como Código e Implementação
- [ ] **Criação de Modelo Personalizado**: Modelo de aplicação com vários serviços criado
- [ ] **Domínio do Bicep**: Componentes de infraestrutura modulares e reutilizáveis criados
- [ ] **Automatização da Implementação**: Hooks pré e pós-implementação implementados
- [ ] **Conceção da Arquitetura**: Arquitetura complexa de microsserviços implementada
- [ ] **Otimização de Modelos**: Modelos otimizados em termos de desempenho e custo

#### 🎯 Capítulo 5: Soluções de IA Multiagente
- [ ] **Revisão da Arquitetura de Retalho**: Componentes em falta na aplicação identificados e planeada a sua implementação e validação
- [ ] **Personalização de Agentes**: Comportamentos dos agentes Customer e Inventory modificados
- [ ] **Escalabilidade da Arquitetura**: Balanceamento de carga e escalabilidade automática implementados
- [ ] **Monitorização de Produção**: Monitorização e alertas abrangentes configurados
- [ ] **Afinação do Desempenho**: Desempenho do sistema multiagente otimizado

#### 🔍 Capítulo 6: Validação e Planeamento Antes da Implementação
- [ ] **Análise da Capacidade**: Requisitos de recursos das aplicações analisados
- [ ] **Otimização de SKU**: Escalões de serviço económicos selecionados
- [ ] **Automatização da Validação**: Scripts de verificação pré-implementação implementados
- [ ] **Planeamento de Custos**: Estimativas de custos de implementação e orçamentos criados
- [ ] **Avaliação de Riscos**: Riscos de implementação identificados e mitigados

#### 🚨 Capítulo 7: Resolução de Problemas e Depuração
- [ ] **Competências de Diagnóstico**: Implementações deliberadamente avariadas depuradas com êxito
- [ ] **Análise de Registos**: Azure Monitor e Application Insights utilizados eficazmente
- [ ] **Afinação do Desempenho**: Aplicações com desempenho lento otimizadas
- [ ] **Procedimentos de Recuperação**: Cópias de segurança e recuperação após desastre implementadas
- [ ] **Configuração da Monitorização**: Monitorização proativa e alertas criados

#### 🏢 Capítulo 8: Padrões de Produção e Empresariais
- [ ] **Segurança Empresarial**: Padrões de segurança abrangentes implementados
- [ ] **Quadro de Governação**: Azure Policy e gestão de recursos configurados
- [ ] **Monitorização Avançada**: Painéis e alertas automatizados criados
- [ ] **Integração de CI/CD**: Pipelines de implementação automatizados criados
- [ ] **Implementação da Conformidade**: Requisitos de conformidade empresarial cumpridos

### Calendário de Aprendizagem e Marcos

#### Semanas 1-2: Construção dos Fundamentos
- **Marco**: Implementar a primeira aplicação de IA com AZD
- **Validação**: Aplicação funcional acessível através de um URL público
- **Competências**: Fluxos de trabalho básicos do AZD e integração de serviços de IA

#### Semanas 3-4: Domínio da Configuração
- **Marco**: Implementação em vários ambientes com autenticação segura
- **Validação**: A mesma aplicação implementada em desenvolvimento/preparação/produção
- **Competências**: Gestão de ambientes e implementação de segurança

#### Semanas 5-6: Especialização em Infraestrutura
- **Marco**: Modelo personalizado para uma aplicação complexa com vários serviços
- **Validação**: Modelo reutilizável implementado por outro membro da equipa
- **Competências**: Domínio do Bicep e automatização da infraestrutura

#### Semanas 7-8: Implementação Avançada de IA
- **Marco**: Solução de IA multiagente pronta para produção
- **Validação**: Sistema a processar cargas de trabalho reais com monitorização
- **Competências**: Orquestração multiagente e otimização do desempenho

#### Semanas 9-10: Preparação para Produção
- **Marco**: Implementação de nível empresarial com conformidade total
- **Validação**: Aprovada na revisão de segurança e na auditoria de otimização de custos
- **Competências**: Governação, monitorização e integração de CI/CD

### Avaliação e Certificação

#### Métodos de Validação de Conhecimentos
1. **Implementações práticas**: Aplicações funcionais para cada capítulo
2. **Revisões de código**: Avaliação da qualidade de modelos e configurações
3. **Resolução de problemas**: Cenários de diagnóstico e soluções
4. **Ensino entre pares**: Explique conceitos a outros formandos
5. **Contributo para a comunidade**: Partilhe modelos ou melhorias

#### Resultados do desenvolvimento profissional
- **Projetos para o portefólio**: Implementações de aprendizagem e exercícios de arquitetura; a preparação para produção exige uma implementação e revisão separadas
- **Competências técnicas**: Conhecimentos especializados em AZD e implementação de IA, de acordo com as normas do setor
- **Capacidades de resolução de problemas**: Diagnóstico e otimização autónomos
- **Reconhecimento da comunidade**: Participação ativa na comunidade de programadores do Azure
- **Progressão na carreira**: Competências diretamente aplicáveis a funções na área da cloud e da IA

#### Métricas de sucesso
- **Taxa de sucesso das implementações**: >95% de implementações bem-sucedidas
- **Tempo de diagnóstico**: <30 minutos para problemas comuns
- **Otimização do desempenho**: Melhorias demonstráveis nos custos e no desempenho
- **Revisão de segurança**: Documente os controlos e as lacunas restantes face aos requisitos da sua organização; a conclusão do curso não certifica a conformidade
- **Transferência de conhecimentos**: Capacidade de orientar outros programadores

### Aprendizagem contínua e envolvimento na comunidade

#### Mantenha-se atualizado
- **Atualizações do Azure**: Acompanhe as notas de lançamento da Azure Developer CLI
- **Eventos da comunidade**: Participe em eventos para programadores do Azure e de IA
- **Documentação**: Contribua para a documentação e os exemplos da comunidade
- **Ciclo de feedback**: Dê feedback sobre o conteúdo do curso e os serviços do Azure

#### Desenvolvimento da carreira
- **Rede profissional**: Estabeleça contactos com especialistas em Azure e IA
- **Oportunidades para palestrar**: Apresente o que aprendeu em conferências ou encontros
- **Contributo para o código aberto**: Contribua para modelos e ferramentas AZD
- **Mentoria**: Oriente outros programadores no seu percurso de aprendizagem do AZD

---

**Navegação pelos capítulos:**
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