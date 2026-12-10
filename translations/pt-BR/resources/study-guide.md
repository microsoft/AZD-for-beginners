# Guia de estudos - Objetivos de aprendizagem abrangentes

**Navegação pelo percurso de aprendizagem**
- **📚 Página inicial do curso**: [AZD para iniciantes](../README.md)
- **📖 Comece a aprender**: [Capítulo 1: Fundamentos e início rápido](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Acompanhamento do progresso**: [Conclusão do curso](../README.md#-course-completion--certification)

## Introdução

Este guia de estudos abrangente oferece objetivos de aprendizagem estruturados, conceitos-chave, exercícios práticos e materiais de avaliação para ajudar você a dominar o Azure Developer CLI (azd). Use este guia para acompanhar seu progresso e garantir que tenha estudado todos os tópicos essenciais.

## Metas de aprendizagem

Ao concluir este guia de estudos, você:
- Dominará todos os conceitos fundamentais e avançados do Azure Developer CLI
- Desenvolverá habilidades práticas para implantar e gerenciar aplicativos do Azure
- Ganhará confiança para solucionar problemas e otimizar implantações
- Compreenderá práticas de implantação prontas para produção e considerações de segurança

## Resultados de aprendizagem

Depois de concluir todas as seções deste guia de estudos, você poderá:
- Projetar, implantar e gerenciar arquiteturas completas de aplicativos usando azd
- Implementar estratégias abrangentes de monitoramento, segurança e otimização de custos
- Solucionar problemas complexos de implantação de forma independente
- Criar modelos personalizados e contribuir com a comunidade azd

## Estrutura de aprendizagem em 8 capítulos

### Capítulo 1: Fundamentos e início rápido (Semana 1)
**Duração**: 30 a 45 minutos | **Complexidade**: ⭐

#### Objetivos de aprendizagem
- Compreender os principais conceitos e a terminologia do Azure Developer CLI
- Instalar e configurar o AZD com sucesso na sua plataforma de desenvolvimento
- Implantar seu primeiro aplicativo usando um modelo existente
- Navegar com eficiência pela interface de linha de comando do AZD

#### Conceitos-chave a dominar
- Estrutura e componentes do projeto AZD (azure.yaml, infra/, src/)
- Fluxos de trabalho de implantação baseados em modelos
- Noções básicas de configuração de ambiente
- Gerenciamento de grupos de recursos e assinaturas

#### Exercícios práticos
1. **Verificação da instalação**: Instale o AZD e verifique com `azd version`
2. **Primeira implantação**: Implante com sucesso o modelo todo-nodejs-mongo
3. **Configuração do ambiente**: Configure as variáveis do seu primeiro ambiente
4. **Exploração de recursos**: Navegue pelos recursos implantados no Portal do Azure

#### Perguntas de avaliação
- Quais são os principais componentes de um projeto AZD?
- Como inicializar um novo projeto a partir de um modelo?
- Qual é a diferença entre `azd up` e `azd deploy`?
- Como gerenciar vários ambientes com o AZD?

---

### Capítulo 2: Desenvolvimento com foco em IA (Semana 2)
**Duração**: 4 a 5 horas, incluindo o workshop | **Complexidade**: ⭐⭐

#### Objetivos de aprendizagem
- Integrar os serviços do Microsoft Foundry aos fluxos de trabalho do AZD
- Usar o pacote GA `microsoft.foundry` com o AZD 1.37.0+ para desenvolver agentes hospedados
- Implantar e configurar aplicativos com tecnologia de IA
- Compreender os padrões de implementação de RAG (geração aumentada por recuperação)
- Gerenciar implantações e escalabilidade de modelos de IA

#### Conceitos-chave a dominar
- Integração do serviço Microsoft Foundry Models e gerenciamento de API
- Configuração do AI Search e indexação vetorial
- Estratégias de implantação de modelos e planejamento de capacidade
- Monitoramento de aplicativos de IA e otimização de desempenho
- Local Agent Inspector versus rastreamentos na nuvem, implantação do código-fonte e ativos de avaliação no controle de versão

#### Exercícios práticos
1. **Implantação de chat com IA**: Implante o modelo azure-search-openai-demo
2. **Implementação de RAG**: Configure a indexação e a recuperação de documentos
3. **Configuração de modelos**: Configure vários modelos de IA com diferentes finalidades
4. **Monitoramento de IA**: Implemente o Application Insights para cargas de trabalho de IA
5. **Agente hospedado GA**: Siga o [tutorial de agente hospedado](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); compare as respostas locais e na nuvem, examine um resultado de avaliação e verifique a responsabilidade pela limpeza

#### Perguntas de avaliação
- Como configurar os serviços do Microsoft Foundry Models em um modelo AZD?
- Quais são os principais componentes de uma arquitetura RAG?
- Como gerenciar a capacidade e a escalabilidade de modelos de IA?
- Quais métricas de monitoramento são importantes para aplicativos de IA?
- Quais extensões estão incluídas em `microsoft.foundry` e por que as avaliações são instaladas separadamente?
- Por que os testes locais de agentes ainda geram cobranças pelos modelos do Azure?
- O que `azd down` deixa para trás quando você reutiliza um projeto Foundry existente?

---

### Capítulo 3: Configuração e autenticação (Semana 3)
**Duração**: 45 a 60 minutos | **Complexidade**: ⭐⭐

#### Objetivos de aprendizagem
- Dominar estratégias de configuração e gerenciamento de ambientes
- Implementar padrões seguros de autenticação e identidade gerenciada
- Organizar recursos com convenções de nomenclatura adequadas
- Configurar implantações em vários ambientes (dev, staging, prod)

#### Conceitos-chave a dominar
- Hierarquia de ambientes e precedência de configuração
- Identidade gerenciada e autenticação de entidade de serviço
- Integração com o Key Vault para gerenciamento de segredos
- Gerenciamento de parâmetros específicos do ambiente

#### Exercícios práticos
1. **Configuração de vários ambientes**: Configure ambientes dev, staging e prod
2. **Configuração de segurança**: Implemente a autenticação por identidade gerenciada
3. **Gerenciamento de segredos**: Integre o Azure Key Vault para dados confidenciais
4. **Gerenciamento de parâmetros**: Crie configurações específicas para cada ambiente

#### Perguntas de avaliação
- Como configurar diferentes ambientes com o AZD?
- Quais são as vantagens de usar identidade gerenciada em vez de entidades de serviço?
- Como gerenciar segredos de aplicativos com segurança?
- Qual é a hierarquia de configuração no AZD?

---

### Capítulo 4: Infraestrutura como código e implantação (Semanas 4 a 5)
**Duração**: 1 a 1,5 hora | **Complexidade**: ⭐⭐⭐

#### Objetivos de aprendizagem
- Criar e personalizar modelos de infraestrutura Bicep
- Implementar padrões e fluxos de trabalho avançados de implantação
- Compreender estratégias de provisionamento de recursos
- Projetar arquiteturas escaláveis com vários serviços

- Implantar aplicativos em contêineres usando o Azure Container Apps e o AZD


#### Conceitos-chave a dominar
- Estrutura de modelos Bicep e práticas recomendadas
- Dependências de recursos e ordem de implantação
- Arquivos de parâmetros e modularidade de modelos
- Hooks personalizados e automação de implantação
- Padrões de implantação de aplicativos de contêiner (início rápido, produção, microsserviços)

#### Exercícios práticos
1. **Criação de modelo personalizado**: Crie um modelo de aplicativo com vários serviços
2. **Domínio do Bicep**: Crie componentes de infraestrutura modulares e reutilizáveis
3. **Automação de implantação**: Implemente hooks de pré e pós-implantação
4. **Projeto de arquitetura**: Implante uma arquitetura complexa de microsserviços
5. **Implantação de aplicativo de contêiner**: Implante os exemplos de [API Flask simples](../../../examples/container-app/simple-flask-api) e [Arquitetura de microsserviços](../../../examples/container-app/microservices) usando o AZD

#### Perguntas de avaliação
- Como criar modelos Bicep personalizados para o AZD?
- Quais são as práticas recomendadas para organizar o código de infraestrutura?
- Como lidar com dependências de recursos nos modelos?
- Quais padrões de implantação permitem atualizações sem tempo de inatividade?

---

### Capítulo 5: Soluções de IA com vários agentes (Semanas 6 a 7)
**Duração**: 2 a 3 horas | **Complexidade**: ⭐⭐⭐⭐

#### Objetivos de aprendizagem
- Projetar e implementar arquiteturas de IA com vários agentes
- Orquestrar a coordenação e a comunicação entre agentes
- Implantar soluções de IA prontas para produção com monitoramento
- Compreender a especialização de agentes e os padrões de fluxo de trabalho
- Integrar microsserviços em contêineres como parte de soluções com vários agentes

#### Conceitos-chave a dominar
- Padrões de arquitetura com vários agentes e princípios de design
- Protocolos de comunicação entre agentes e fluxo de dados
- Estratégias de balanceamento de carga e escalabilidade para agentes de IA
- Monitoramento de produção para sistemas com vários agentes
- Comunicação entre serviços em ambientes de contêineres

#### Exercícios práticos
1. **Análise da arquitetura de varejo**: Analise o projeto de referência de varejo e identifique quais componentes do aplicativo precisam ser implementados antes da implantação
2. **Personalização de agentes**: Modifique os comportamentos dos agentes Customer e Inventory
3. **Escalabilidade da arquitetura**: Implemente o balanceamento de carga e a escalabilidade automática
4. **Monitoramento de produção**: Configure monitoramento e alertas abrangentes
5. **Integração de microsserviços**: Amplie o exemplo de [Arquitetura de microsserviços](../../../examples/container-app/microservices) para oferecer suporte a fluxos de trabalho baseados em agentes

#### Perguntas de avaliação
- Como projetar padrões eficazes de comunicação entre vários agentes?
- Quais são as principais considerações para escalar cargas de trabalho de agentes de IA?
- Como monitorar e depurar sistemas de IA com vários agentes?
- Quais padrões de produção garantem a confiabilidade dos agentes de IA?

---

### Capítulo 6: Validação e planejamento pré-implantação (Semana 8)
**Duração**: 1 hora | **Complexidade**: ⭐⭐

#### Objetivos de aprendizagem
- Realizar planejamento abrangente de capacidade e validação de recursos
- Selecionar SKUs do Azure ideais em termos de custo-benefício
- Implementar verificações e validações automatizadas antes da implantação
- Planejar implantações com estratégias de otimização de custos

#### Conceitos-chave a dominar
- Cotas de recursos do Azure e limitações de capacidade
- Critérios para seleção de SKU e otimização de custos
- Scripts de validação e testes automatizados
- Planejamento de implantação e avaliação de riscos

#### Exercícios práticos
1. **Análise de capacidade**: Analise os requisitos de recursos dos seus aplicativos
2. **Otimização de SKU**: Compare e selecione níveis de serviço econômicos
3. **Automação de validação**: Implemente scripts de verificação pré-implantação
4. **Planejamento de custos**: Crie estimativas de custo e orçamentos de implantação

#### Perguntas de avaliação
- Como validar a capacidade do Azure antes da implantação?
- Quais fatores influenciam as decisões de seleção de SKU?
- Como automatizar a validação pré-implantação?
- Quais estratégias ajudam a otimizar os custos de implantação?

---

### Capítulo 7: Solução de problemas e depuração (Semana 9)
**Duração**: 1 a 1,5 hora | **Complexidade**: ⭐⭐

#### Objetivos de aprendizagem
- Desenvolver abordagens sistemáticas de depuração para implantações do AZD
- Resolver problemas comuns de implantação e configuração
- Depurar problemas específicos de IA e questões de desempenho
- Implementar monitoramento e alertas para detectar problemas proativamente

#### Conceitos-chave a dominar
- Técnicas de diagnóstico e estratégias de registro em log
- Padrões comuns de falha e suas soluções
- Monitoramento e otimização de desempenho
- Procedimentos de resposta a incidentes e recuperação

#### Exercícios práticos
1. **Habilidades de diagnóstico**: Pratique com implantações intencionalmente interrompidas
2. **Análise de logs**: Use o Azure Monitor e o Application Insights com eficiência
3. **Ajuste de desempenho**: Otimize aplicativos com baixo desempenho
4. **Procedimentos de recuperação**: Implemente backup e recuperação de desastres

#### Perguntas de avaliação
- Quais são as falhas mais comuns em implantações do AZD?
- Como depurar problemas de autenticação e permissões?
- Quais estratégias de monitoramento ajudam a evitar problemas em produção?
- Como otimizar o desempenho de aplicativos no Azure?

---

### Capítulo 8: Padrões de produção e empresariais (Semanas 10 a 11)
**Duração**: 2 a 3 horas | **Complexidade**: ⭐⭐⭐⭐

#### Objetivos de aprendizagem
- Implementar estratégias de implantação de nível empresarial
- Projetar padrões de segurança e estruturas de conformidade
- Estabelecer monitoramento, governança e gerenciamento de custos
- Criar pipelines de CI/CD escaláveis com integração ao AZD
- Aplicar práticas recomendadas para implantações de aplicativos de contêiner em produção (segurança, monitoramento, custos, CI/CD)

#### Conceitos-chave a dominar
- Requisitos empresariais de segurança e conformidade
- Estruturas de governança e implementação de políticas
- Monitoramento avançado e gerenciamento de custos
- Integração de CI/CD e pipelines de implantação automatizados
- Estratégias de implantação blue-green e canary para cargas de trabalho em contêineres

#### Exercícios práticos
1. **Segurança empresarial**: Implemente padrões de segurança abrangentes
2. **Estrutura de governança**: Configure o Azure Policy e o gerenciamento de recursos
3. **Monitoramento avançado**: Crie painéis e alertas automatizados
4. **Integração de CI/CD**: Crie pipelines de implantação automatizados
5. **Aplicativos de contêiner em produção**: Aplique segurança, monitoramento e otimização de custos ao exemplo de [Arquitetura de microsserviços](../../../examples/container-app/microservices)

#### Perguntas de avaliação
- Como implementar segurança empresarial em implantações do AZD?
- Quais padrões de governança garantem conformidade e controle de custos?
- Como projetar monitoramento escalável para sistemas de produção?
- Quais padrões de CI/CD funcionam melhor com os fluxos de trabalho do AZD?

#### Objetivos de aprendizagem
- Compreender os fundamentos e os principais conceitos do Azure Developer CLI
- Instalar e configurar o azd com sucesso no seu ambiente de desenvolvimento
- Concluir sua primeira implantação usando um modelo existente
- Navegar pela estrutura do projeto azd e compreender seus principais componentes

#### Conceitos-chave a dominar
- Modelos, ambientes e serviços
- Estrutura de configuração do azure.yaml
- Comandos básicos do azd (init, up, down, deploy)
- Princípios de infraestrutura como código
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
1. Quais são os três conceitos fundamentais da arquitetura do azd?
2. Qual é a finalidade do arquivo azure.yaml?
3. Como os ambientes ajudam a gerenciar diferentes destinos de implantação?
4. Quais métodos de autenticação podem ser usados com o azd?
5. O que acontece quando você executa `azd up` pela primeira vez?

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
1. Como o azd lida com a precedência das variáveis de ambiente?
2. O que são hooks de implantação e quando você deve usá-los?
3. Como configurar SKUs diferentes para ambientes diferentes?
4. Quais são as implicações de segurança dos diferentes métodos de autenticação?
5. Como gerenciar segredos e dados de configuração confidenciais?

### Módulo 3: Implantação e provisionamento (Semana 4)

#### Objetivos de aprendizagem
- Dominar fluxos de trabalho de implantação e práticas recomendadas
- Compreender a infraestrutura como código usando modelos Bicep
- Implementar arquiteturas complexas com vários serviços
- Otimizar o desempenho e a confiabilidade da implantação

#### Conceitos-chave a dominar
- Estrutura e módulos de modelos Bicep
- Dependências e ordenação de recursos
- Estratégias de implantação (blue-green, atualizações contínuas)
- Implantações em várias regiões
- Migrações de banco de dados e gerenciamento de dados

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

**Exercício 3.2: Aplicativo com Vários Serviços**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Exercício 3.3: Integração com Banco de Dados**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Perguntas de Autoavaliação
1. Quais são as vantagens de usar o Bicep em vez de modelos ARM?
2. Como você lida com migrações de banco de dados em implantações do azd?
3. Quais estratégias existem para implantações sem tempo de inatividade?
4. Como você gerencia as dependências entre serviços?
5. Quais são as considerações para implantações em várias regiões?

### Módulo 4: Validação Pré-Implantação (Semana 5)

#### Objetivos de Aprendizagem
- Implementar verificações abrangentes pré-implantação
- Dominar o planejamento de capacidade e a validação de recursos
- Entender a seleção de SKU e a otimização de custos
- Criar pipelines automatizados de validação

#### Conceitos-Chave a Dominar
- Cotas e limites de recursos do Azure
- Critérios de seleção de SKU e implicações de custo
- Scripts e ferramentas automatizados de validação
- Metodologias de planejamento de capacidade
- Testes de desempenho e otimização

#### Exercícios Práticos

**Exercício 4.1: Planejamento de Capacidade**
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
1. Quais fatores devem influenciar as decisões de seleção de SKU?
2. Como você valida a disponibilidade de recursos do Azure antes da implantação?
3. Quais são os principais componentes de um sistema de verificação prévia?
4. Como você estima e controla os custos de implantação?
5. Que monitoramento é essencial para o planejamento de capacidade?

### Módulo 5: Solução de Problemas e Depuração (Semana 6)

#### Objetivos de Aprendizagem
- Dominar metodologias sistemáticas de solução de problemas
- Desenvolver experiência na depuração de problemas complexos de implantação
- Implementar monitoramento e alertas abrangentes
- Criar procedimentos de resposta a incidentes e recuperação

#### Conceitos-Chave a Dominar
- Padrões comuns de falha de implantação
- Técnicas de análise e correlação de logs
- Monitoramento e otimização de desempenho
- Detecção e resposta a incidentes de segurança
- Recuperação de desastres e continuidade dos negócios

#### Exercícios Práticos

**Exercício 5.1: Cenários de Solução de Problemas**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Exercício 5.2: Implementação de Monitoramento**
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
1. Qual é a abordagem sistemática para solucionar problemas em implantações do azd?
2. Como você correlaciona logs em vários serviços e recursos?
3. Quais métricas de monitoramento são mais importantes para detectar problemas antecipadamente?
4. Como você implementa procedimentos eficazes de recuperação de desastres?
5. Quais são os principais componentes de um plano de resposta a incidentes?

### Módulo 6: Tópicos Avançados e Práticas Recomendadas (Semanas 7-8)

#### Objetivos de Aprendizagem
- Implementar padrões de implantação de nível empresarial
- Dominar a integração e a automação de CI/CD
- Desenvolver modelos personalizados e contribuir com a comunidade
- Entender os requisitos avançados de segurança e conformidade

#### Conceitos-Chave a Dominar
- Padrões de integração de pipelines de CI/CD
- Desenvolvimento e distribuição de modelos personalizados
- Governança e conformidade empresarial
- Configurações avançadas de rede e segurança
- Otimização de desempenho e gerenciamento de custos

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

**Exercício 6.2: Desenvolvimento de Modelo Personalizado**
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
1. Como você integra o azd aos fluxos de trabalho de CI/CD existentes?
2. Quais são as principais considerações para o desenvolvimento de modelos personalizados?
3. Como você implementa governança e conformidade em implantações do azd?
4. Quais são as práticas recomendadas para implantações em escala empresarial?
5. Como você contribui efetivamente com a comunidade azd?

## Projetos Práticos

### Projeto 1: Site de Portfólio Pessoal
**Complexidade**: Iniciante  
**Duração**: 1-2 semanas

Crie e implante um site de portfólio pessoal usando:
- Hospedagem de site estático no Azure Storage
- Configuração de domínio personalizado
- Integração de CDN para desempenho global
- Pipeline de implantação automatizado

**Entregáveis**:
- Site funcional implantado no Azure
- Modelo azd personalizado para implantações de portfólios
- Documentação do processo de implantação
- Análise de custos e recomendações de otimização

### Projeto 2: Aplicativo de Gerenciamento de Tarefas
**Complexidade**: Intermediário  
**Duração**: 2-3 semanas

Crie um aplicativo de gerenciamento de tarefas full-stack com:
- Front-end React implantado no App Service
- Back-end de API em Node.js com autenticação
- Banco de dados PostgreSQL com migrações
- Monitoramento do Application Insights

**Entregáveis**:
- Aplicativo completo com autenticação de usuários
- Esquema do banco de dados e scripts de migração
- Painéis de monitoramento e regras de alerta
- Configuração de implantação para vários ambientes

### Projeto 3: Plataforma de E-commerce com Microsserviços
**Complexidade**: Avançado  
**Duração**: 4-6 semanas

Projete e implemente uma plataforma de e-commerce baseada em microsserviços:
- Vários serviços de API (catálogo, pedidos, pagamentos, usuários)
- Integração de fila de mensagens com o Service Bus
- Cache Redis para otimização de desempenho
- Registro em log e monitoramento abrangentes

**Exemplo de Referência**: Consulte [Arquitetura de Microsserviços](../../../examples/container-app/microservices) para ver um exemplo didático com dois serviços e um guia de implantação. Filas, persistência, autenticação, processamento de pagamentos e fortalecimento para produção são trabalhos separados do projeto.

**Entregáveis**:
- Arquitetura completa de microsserviços
- Padrões de comunicação entre serviços
- Testes e otimização de desempenho
- Implementação de segurança pronta para produção

## Avaliação e Certificação

### Verificações de Conhecimento

Conclua estas avaliações após cada módulo:

**Avaliação do Módulo 1**: Conceitos básicos e instalação
- Questões de múltipla escolha sobre conceitos fundamentais
- Tarefas práticas de instalação e configuração
- Exercício simples de implantação

**Avaliação do Módulo 2**: Configuração e ambientes
- Cenários de gerenciamento de ambientes
- Exercícios de solução de problemas de configuração
- Implementação de configuração de segurança

**Avaliação do Módulo 3**: Implantação e provisionamento
- Desafios de projeto de infraestrutura
- Cenários de implantação com vários serviços
- Exercícios de otimização de desempenho

**Avaliação do Módulo 4**: Validação pré-implantação
- Estudos de caso de planejamento de capacidade
- Cenários de otimização de custos
- Implementação de pipeline de validação

**Avaliação do Módulo 5**: Solução de problemas e depuração
- Exercícios de diagnóstico de problemas
- Tarefas de implementação de monitoramento
- Simulações de resposta a incidentes

**Avaliação do Módulo 6**: Tópicos avançados
- Projeto de pipeline de CI/CD
- Desenvolvimento de modelo personalizado
- Cenários de arquitetura empresarial

### Projeto Final Integrador

Projete e implemente uma solução completa que demonstre o domínio de todos os conceitos:

**Requisitos**:
- Arquitetura de aplicativo multicamadas
- Vários ambientes de implantação
- Monitoramento e alertas abrangentes
- Implementação de segurança e conformidade
- Otimização de custos e ajuste de desempenho
- Documentação e manuais de operação completos

**Critérios de Avaliação**:
- Qualidade da implementação técnica
- Completude da documentação
- Aderência à segurança e às práticas recomendadas
- Otimização de desempenho e custos
- Eficácia da solução de problemas e do monitoramento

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
- [Plano Gratuito do Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Ferramentas Adicionais
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Pacote de Extensões do Azure Tools](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Recomendações de Cronograma de Estudos

### Estudo em Tempo Integral (8 semanas)
- **Semanas 1-2**: Módulos 1-2 (Introdução, Configuração)
- **Semanas 3-4**: Módulos 3-4 (Implantação, Pré-implantação)
- **Semanas 5-6**: Módulos 5-6 (Solução de Problemas, Tópicos Avançados)
- **Semanas 7-8**: Projetos Práticos e Avaliação Final

### Estudo em Meio Período (16 semanas)
- **Semanas 1-4**: Módulo 1 (Introdução)
- **Semanas 5-7**: Módulo 2 (Configuração e Ambientes)
- **Semanas 8-10**: Módulo 3 (Implantação e Provisionamento)
- **Semanas 11-12**: Módulo 4 (Validação Pré-Implantação)
- **Semanas 13-14**: Módulo 5 (Solução de Problemas e Depuração)
- **Semanas 15-16**: Módulo 6 (Tópicos Avançados e Avaliação)

---

## Acompanhamento do Progresso e Estrutura de Avaliação

### Lista de Verificação de Conclusão dos Capítulos

Acompanhe seu progresso em cada capítulo com estes resultados mensuráveis:

#### 📚 Capítulo 1: Fundamentos e Início Rápido
- [ ] **Instalação Concluída**: AZD instalado e verificado na sua plataforma
- [ ] **Primeira Implantação**: Modelo todo-nodejs-mongo implantado com sucesso
- [ ] **Configuração do Ambiente**: Primeiras variáveis de ambiente configuradas
- [ ] **Navegação pelos Recursos**: Recursos implantados explorados no Portal do Azure
- [ ] **Domínio dos Comandos**: À vontade com os comandos básicos do AZD

#### 🤖 Capítulo 2: Desenvolvimento com IA em Primeiro Lugar  
- [ ] **Implantação de Modelo de IA**: azure-search-openai-demo implantado com sucesso
- [ ] **Implementação de RAG**: Indexação e recuperação de documentos configuradas
- [ ] **Configuração de Modelos**: Vários modelos de IA configurados para diferentes finalidades
- [ ] **Monitoramento de IA**: Application Insights implementado para cargas de trabalho de IA
- [ ] **Otimização de Desempenho**: Desempenho do aplicativo de IA ajustado

#### ⚙️ Capítulo 3: Configuração e Autenticação
- [ ] **Configuração de Vários Ambientes**: Ambientes de desenvolvimento, homologação e produção configurados
- [ ] **Implementação de Segurança**: Autenticação por identidade gerenciada configurada
- [ ] **Gerenciamento de Segredos**: Azure Key Vault integrado para dados confidenciais
- [ ] **Gerenciamento de Parâmetros**: Configurações específicas de cada ambiente criadas
- [ ] **Domínio da Autenticação**: Padrões de acesso seguro implementados

#### 🏗️ Capítulo 4: Infraestrutura como Código e Implantação
- [ ] **Criação de Modelo Personalizado**: Modelo de aplicativo com vários serviços criado
- [ ] **Domínio do Bicep**: Componentes de infraestrutura modulares e reutilizáveis criados
- [ ] **Automação da Implantação**: Ganchos de pré e pós-implantação implementados
- [ ] **Projeto de Arquitetura**: Arquitetura complexa de microsserviços implantada
- [ ] **Otimização de Modelo**: Modelos otimizados para desempenho e custos

#### 🎯 Capítulo 5: Soluções de IA Multiagente
- [ ] **Revisão da Arquitetura de Varejo**: Componentes ausentes do aplicativo identificados e implementação e validação planejadas
- [ ] **Personalização de Agentes**: Comportamentos dos agentes Customer e Inventory modificados
- [ ] **Escalonamento da Arquitetura**: Balanceamento de carga e escalonamento automático implementados
- [ ] **Monitoramento de Produção**: Monitoramento e alertas abrangentes configurados
- [ ] **Ajuste de Desempenho**: Desempenho do sistema multiagente otimizado

#### 🔍 Capítulo 6: Validação e Planejamento Pré-Implantação
- [ ] **Análise de Capacidade**: Requisitos de recursos dos aplicativos analisados
- [ ] **Otimização de SKU**: Camadas de serviço econômicas selecionadas
- [ ] **Automação da Validação**: Scripts de verificação pré-implantação implementados
- [ ] **Planejamento de Custos**: Estimativas de custos de implantação e orçamentos criados
- [ ] **Avaliação de Riscos**: Riscos de implantação identificados e mitigados

#### 🚨 Capítulo 7: Solução de Problemas e Depuração
- [ ] **Habilidades de Diagnóstico**: Implantações intencionalmente danificadas depuradas com sucesso
- [ ] **Análise de Logs**: Azure Monitor e Application Insights usados com eficácia
- [ ] **Ajuste de Desempenho**: Aplicativos de baixo desempenho otimizados
- [ ] **Procedimentos de Recuperação**: Backup e recuperação de desastres implementados
- [ ] **Configuração do Monitoramento**: Monitoramento proativo e alertas criados

#### 🏢 Capítulo 8: Padrões de Produção e Empresariais
- [ ] **Segurança Empresarial**: Padrões abrangentes de segurança implementados
- [ ] **Estrutura de Governança**: Azure Policy e gerenciamento de recursos configurados
- [ ] **Monitoramento Avançado**: Painéis e alertas automatizados criados
- [ ] **Integração de CI/CD**: Pipelines automatizados de implantação criados
- [ ] **Implementação de Conformidade**: Requisitos de conformidade empresarial atendidos

### Cronograma de Aprendizagem e Marcos

#### Semanas 1-2: Construção dos Fundamentos
- **Marco**: Implantar o primeiro aplicativo de IA usando AZD
- **Validação**: Aplicativo funcional acessível por URL pública
- **Habilidades**: Fluxos de trabalho básicos do AZD e integração de serviços de IA

#### Semanas 3-4: Domínio da Configuração
- **Marco**: Implantação em vários ambientes com autenticação segura
- **Validação**: Mesmo aplicativo implantado em desenvolvimento/homologação/produção
- **Habilidades**: Gerenciamento de ambientes e implementação de segurança

#### Semanas 5-6: Experiência em Infraestrutura
- **Marco**: Modelo personalizado para aplicativo complexo com vários serviços
- **Validação**: Modelo reutilizável implantado por outro membro da equipe
- **Habilidades**: Domínio do Bicep e automação de infraestrutura

#### Semanas 7-8: Implementação Avançada de IA
- **Marco**: Solução de IA multiagente pronta para produção
- **Validação**: Sistema que lida com carga do mundo real e dispõe de monitoramento
- **Habilidades**: Orquestração multiagente e otimização de desempenho

#### Semanas 9-10: Preparação para Produção
- **Marco**: Implantação de nível empresarial com conformidade completa
- **Validação**: Aprovada na revisão de segurança e na auditoria de otimização de custos
- **Habilidades**: Governança, monitoramento e integração de CI/CD

### Avaliação e Certificação

#### Métodos de Validação do Conhecimento
1. **Implantações práticas**: Aplicativos funcionais para cada capítulo
2. **Revisões de código**: Avaliação da qualidade de modelos e configurações
3. **Resolução de problemas**: Cenários de solução de problemas e soluções
4. **Ensino entre pares**: Explique conceitos a outros alunos
5. **Contribuição para a comunidade**: Compartilhe modelos ou melhorias

#### Resultados do desenvolvimento profissional
- **Projetos de portfólio**: Implantações de aprendizado e exercícios de arquitetura; a prontidão para produção exige implementação e revisão separadas
- **Habilidades técnicas**: Conhecimento especializado em AZD e implantação de IA conforme os padrões do setor
- **Habilidades de resolução de problemas**: Solução independente de problemas e otimização
- **Reconhecimento da comunidade**: Participação ativa na comunidade de desenvolvedores do Azure
- **Avanço na carreira**: Habilidades diretamente aplicáveis a funções de nuvem e IA

#### Métricas de sucesso
- **Taxa de sucesso de implantação**: >95% de implantações bem-sucedidas
- **Tempo de solução de problemas**: <30 minutos para problemas comuns
- **Otimização de desempenho**: Melhorias demonstráveis em custo e desempenho
- **Revisão de segurança**: Documente os controles e as lacunas restantes em relação aos requisitos da sua organização; a conclusão do curso não certifica a conformidade
- **Transferência de conhecimento**: Capacidade de orientar outros desenvolvedores

### Aprendizado contínuo e envolvimento com a comunidade

#### Mantenha-se atualizado
- **Atualizações do Azure**: Acompanhe as notas de versão da CLI do Desenvolvedor do Azure
- **Eventos da comunidade**: Participe de eventos para desenvolvedores de Azure e IA
- **Documentação**: Contribua com a documentação e os exemplos da comunidade
- **Ciclo de feedback**: Envie feedback sobre o conteúdo do curso e os serviços do Azure

#### Desenvolvimento de carreira
- **Rede profissional**: Conecte-se com especialistas em Azure e IA
- **Oportunidades para palestrar**: Apresente aprendizados em conferências ou encontros
- **Contribuição para código aberto**: Contribua com modelos e ferramentas do AZD
- **Mentoria**: Oriente outros desenvolvedores em sua jornada de aprendizado do AZD

---

**Navegação pelos capítulos:**
- **📚 Página inicial do curso**: [AZD para iniciantes](../README.md)
- **📖 Comece a aprender**: [Capítulo 1: Fundamentos e início rápido](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Acompanhamento do progresso**: Acompanhe seu avanço no abrangente sistema de aprendizado de 8 capítulos
- **🤝 Comunidade**: [Discord do Azure](https://discord.gg/microsoft-azure) para suporte e discussão

**Acompanhamento do progresso dos estudos**: Use este guia estruturado para dominar a CLI do Desenvolvedor do Azure por meio de um aprendizado progressivo e prático, com resultados mensuráveis e benefícios para o desenvolvimento profissional.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->