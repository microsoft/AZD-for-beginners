# Study Guide - Complete Learning Objectives

**How to Navigate Learning Path**
- **📚 Course Home**: [AZD For Beginners](../README.md)
- **📖 Start Learning**: [Chapter 1: Foundation & Quick Start](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Track Progress**: [Course Completion](../README.md#-course-completion--certification)

## Introduction

This complete study guide get structured learning objectives, key concepts, practice exercises, and assessment materials wey go help you master Azure Developer CLI (azd). Use this guide to track your progress and make sure say you don cover all the important topics.

## Learning Goals

When you complete this study guide, you go:
- Master all basic and advanced concepts of Azure Developer CLI
- Build practical skills to deploy and manage Azure applications
- Get confidence to troubleshoot and improve deployments
- Understand production-ready deployment practices and security matters

## Learning Outcomes

After you complete every section of this study guide, you go fit:
- Design, deploy, and manage complete application architectures with azd
- Use complete monitoring, security, and cost-optimization strategies
- Troubleshoot complex deployment problems by yourself
- Create custom templates and contribute to the azd community

## Learning Structure for 8 Chapters

Use the [dated sample validation record](../examples/VALIDATION.md) together with
this guide. The December baseline na **azd 1.40.2**; the Foundry bundle
**1.37.0 minimum** no be claim say na the latest version. Smoke test na small check
of real service wey dey run, like the health response. Build wey succeed
by itself no prove say the service don deploy or dey work.

Start with the [local application learning path](../examples/README.md#recommended-learning-path).
Use generated inputs and Microsoft Entra identity authentication, no be saved API
keys or real customer data. The retail scaffold and external projects get
different implementation, package-network, and deployment limits; use their
recorded evidence to choose exercise, no be to assume every example fit
run as e be without changes.

### Chapter 1: Foundation & Quick Start (Week 1)
**Duration**: 75-120 minutes, including the first deployment | **Complexity**: ⭐

#### Learning Objectives
- Understand the main concepts and terms for Azure Developer CLI
- Install and configure AZD well for your development platform
- Deploy your first application with an existing template
- Use the AZD command-line interface well

#### Key Concepts to Master
- AZD project structure and components (azure.yaml, infra/, src/)
- Template-based deployment workflows
- Basic environment configuration
- Resource group and subscription management

#### Practical Exercises
1. **Confirm Installation**: Install AZD and confirm am with `azd version`
2. **First Deployment**: Deploy the [local Flask API](../../../examples/container-app/simple-flask-api) and confirm say e health and CRUD responses dey work; no start from the archived todo templates
3. **Set Up Environment**: Configure your first environment variables
4. **Explore Resources**: Check the deployed resources for Azure Portal
5. **Development Environment**: Check `azd version` inside the [dev container](../docs/chapter-01-foundation/dev-containers.md); tell the difference between image-build success, post-create setup, and interactive startup
6. **Confirm Cleanup**: Review `azd down` for the environment wey you choose and confirm say the resources don disappear; no automatically purge or delete projects wey people don reuse

#### Assessment Questions
- Wetin be the main components of an AZD project?
- How you go start new project from a template?
- Wetin be the difference between `azd up` and `azd deploy`?
- How you dey manage plenty environments with AZD?

---

### Chapter 2: AI-First Development (Week 2)
**Duration**: 4-5 hours, including the workshop | **Complexity**: ⭐⭐

#### Learning Objectives
- Connect Microsoft Foundry services with AZD workflows
- Use the GA `microsoft.foundry` bundle with AZD 1.37.0+ for hosted-agent development
- Deploy and configure AI-powered applications
- Understand RAG (Retrieval-Augmented Generation) implementation patterns
- Manage AI model deployments and scaling

#### Key Concepts to Master
- Microsoft Foundry Models service integration and API management
- AI Search configuration and vector indexing
- Model deployment strategies and capacity planning
- AI application monitoring and performance improvement
- Local Agent Inspector versus cloud traces, source-code deployment, and evaluation assets for version control

#### Practical Exercises
1. **Passwordless Chat**: Follow the [local chat CLI](../../../examples/azure-openai-chat) to create its dedicated resources and confirm synthetic response and conversation history
2. **Optional RAG Project**: Review the [Search + OpenAI deployment plan](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) before you index generated documents; its backend image build no confirm say the whole application dey work
3. **Model Configuration**: Set up plenty AI models for different purposes
4. **AI Monitoring**: Set up Application Insights for AI workloads
5. **GA Hosted Agent**: Follow the [hosted-agent walkthrough](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); compare local and cloud responses, check one evaluation result, and confirm who dey responsible for cleanup

#### Assessment Questions
- How you go configure Microsoft Foundry Models services inside an AZD template?
- Wetin be the main parts of RAG architecture?
- How you dey manage AI model capacity and scaling?
- Which monitoring metrics matter for AI applications?
- Which extensions dey inside `microsoft.foundry`, and why dem dey install evaluations separately?
- Why local agent tests still dey cost Azure model charges?
- Wetin `azd down` leave behind when you reuse existing Foundry project?
- Why local chat CLI wey dey work no prove say dem don deploy hosted-agent or RAG application?

---

### Chapter 3: Configuration & Authentication (Week 3)
**Duration**: 90-150 minutes, including integration practice | **Complexity**: ⭐⭐

#### Learning Objectives
- Master environment configuration and management strategies
- Use secure authentication patterns and managed identity
- Arrange resources with correct naming conventions
- Configure deployments for multiple environments (dev, staging, prod)

#### Key Concepts to Master
- Environment hierarchy and configuration precedence
- Managed identity and service principal authentication
- Key Vault integration for secrets management
- Manage parameters for each environment

#### Practical Exercises
1. **Set Up Multiple Environments**: Configure dev, staging, and prod environments
2. **Security Configuration**: Use managed identity authentication
3. **Secrets Management**: Connect Azure Key Vault for sensitive data
4. **Parameter Management**: Create configurations for each environment

#### Assessment Questions
- How you go configure different environments with AZD?
- Wetin be the benefits of managed identity compared to service principals?
- How you go manage application secrets securely?
- Wetin be the configuration hierarchy for AZD?

---

### Chapter 4: Infrastructure as Code & Deployment (Week 4-5)
**Duration**: 2-3 hours to read; give yourself extra time for deployment | **Complexity**: ⭐⭐⭐

#### Learning Objectives
- Create and customize Bicep infrastructure templates
- Use advanced deployment patterns and workflows
- Understand strategies for provisioning resources
- Design scalable architectures with multiple services

- Deploy containerized applications with Azure Container Apps and AZD


#### Key Concepts to Master
- Bicep template structure and best practices
- Resource dependencies and deployment order
- Parameter files and template modularity
- Custom hooks and deployment automation
- Container app deployment patterns (quick start, production, microservices)

#### Practical Exercises
1. **Create Custom Template**: Build template for application with multiple services
2. **Master Bicep**: Create modular infrastructure components wey you fit reuse
3. **Deployment Automation**: Use pre/and post-deployment hooks
4. **Architecture Design**: Deploy complex microservices architecture
5. **Container App Deployment**: Deploy the [Simple Flask API](../../../examples/container-app/simple-flask-api) and [Microservices Architecture](../../../examples/container-app/microservices) examples with AZD

#### Assessment Questions
- How you go create custom Bicep templates for AZD?
- Wetin be the best ways to arrange infrastructure code?
- How you dey handle resource dependencies inside templates?
- Which deployment patterns fit support updates without downtime?

---

### Chapter 5: Multi-Agent AI Solutions (Week 6-7)
**Duration**: 2-3 hours | **Complexity**: ⭐⭐⭐⭐

#### Learning Objectives
- Design and build multi-agent AI architectures
- Coordinate how agents work and communicate
- Identify the implementation and monitoring work wey you need before production
- Understand agent specialization and workflow patterns
- Connect containerized microservices as part of multi-agent solutions

#### Key Concepts to Master
- Multi-agent architecture patterns and design principles
- Agent communication protocols and data flow
- Load balancing and scaling strategies for AI agents
- Production monitoring for multi-agent systems
- Communication between services in containerized environments

#### Practical Exercises
1. **Review Retail Architecture**: Study the retail blueprint and identify the application components wey need implementation before deployment
2. **Agent Design**: Write down the Customer and Inventory agent behavior as implementation work; the retail containers no get agent code
3. **Scale Architecture**: Draft load-balancing and failover tests instead of assuming say dem don provide am
4. **Production Monitoring**: Define monitoring and alerting needs; provisioning Application Insights no automatically instrument an application
5. **Microservices Integration**: Extend the [Microservices Architecture](../../../examples/container-app/microservices) example to support agent-based workflows
6. **Optional Model Smoke Test**: Review the retail [synthetic inference checker](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) after provisioning wey get separate approval; all four deployments dey required, and model inference no be end-to-end agent test

#### Assessment Questions
- How you go design effective communication patterns between multiple agents?
- Wetin be the main things to consider when scaling AI agent workloads?
- How you dey monitor and debug multi-agent AI systems?
- Which production patterns dey make AI agents reliable?

---

### Chapter 6: Pre-Deployment Validation & Planning (Week 8)
**Duration**: 2-4 hours to read; give extra time for adapted lab | **Complexity**: ⭐⭐

#### Learning Objectives
- Do full capacity planning and validate resources
- Choose the best Azure SKUs to save cost
- Set up automated pre-flight checks and validation
- Plan deployments with cost-saving strategies

#### Key Concepts to Master
- Azure resource quotas and capacity limits
- SKU selection criteria and cost optimization
- Automated validation scripts and testing
- Deployment planning and risk assessment

#### Practical Exercises
1. **Capacity Analysis**: Analyze resource needs for your applications
2. **Improve SKU Choice**: Compare and choose service tiers wey cost less
3. **Automate Validation**: Set up pre-deployment check scripts
4. **Plan Cost**: Estimate deployment costs and create budgets

#### Assessment Questions
- How you go confirm Azure capacity before deployment?
- Wetin dey affect decisions about SKU selection?
- How you go automate pre-deployment validation?
- Which strategies fit help reduce deployment costs?
- Why ARM validation and available model quota fit pass, while service still reject provisioning?
- Wetin you suppose do when Azure report account-level provisioning restriction instead of capacity shortage?

---

### Chapter 7: Troubleshooting & Debugging (Week 9)
**Duration**: 1-1.5 hours | **Complexity**: ⭐⭐

#### Learning Objectives
- Build systematic ways to debug AZD deployments
- Fix common deployment and configuration problems
- Debug AI-specific problems and performance issues
- Set up monitoring and alerts to find problems early

#### Key Concepts to Master
- Diagnostic techniques and logging strategies
- Common failure patterns and how to fix dem
- Performance monitoring and improvement
- Incident response and recovery procedures

#### Practical Exercises
1. **Diagnostic Skills**: Practice with deployments wey get problems on purpose
2. **Analyze Logs**: Use Azure Monitor and Application Insights well
3. **Improve Performance**: Make applications wey dey slow work better
4. **Recovery Procedures**: Set up backup and disaster recovery
5. **Handle Failures Safely**: Hide private diagnostic details; stop and contact Azure support for service-side provisioning restriction instead of changing identities, regions, or APIs to bypass am

#### Assessment Questions
- Wetin be the commonest AZD deployment failures?
- How you go debug authentication and permission problems?
- Which monitoring strategies fit help prevent production problems?
- How you go improve application performance for Azure?

---

### Chapter 8: Production & Enterprise Patterns (Week 10-11)
**Duration**: 2-3 hours | **Complexity**: ⭐⭐⭐⭐

#### Learning Objectives
- Use deployment strategies for enterprise workloads
- Design security patterns and compliance frameworks
- Set up monitoring, governance, and cost management
- Create scalable CI/CD pipelines wey connect with AZD
- Use best practices to deploy production container apps (security, monitoring, cost, CI/CD)

#### Key Concepts to Master
- Enterprise security and compliance requirements
- Governance frameworks and policy implementation
- Advanced monitoring and cost management
- CI/CD integration and automated deployment pipelines
- Blue-green and canary deployment strategies for containerized workloads

#### Practical Exercises
1. **Enterprise Security**: Use complete security patterns
2. **Governance Framework**: Set up Azure Policy and resource management
3. **Advanced Monitoring**: Create dashboards and automated alerts
4. **CI/CD Integration**: Build automated deployment pipelines
5. **Production Container Apps**: Apply security, monitoring, and cost optimization to the [Microservices Architecture](../../../examples/container-app/microservices) example

#### Assessment Questions
- How you go implement enterprise security for AZD deployments?
- Which governance patterns go make sure say compliance and cost dey under control?
- How you go design monitoring wey fit scale for production systems?
- Which CI/CD patterns dey work best with AZD workflows?

#### Learning Objectives
- Understand Azure Developer CLI fundamentals and core concepts
- Install and configure azd well for your development environment
- Complete your first deployment with an existing template
- Move around the azd project structure and understand the main parts

#### Key Concepts to Master
- Templates, environments, and services
- azure.yaml configuration structure
- Basic azd commands (init, up, down, deploy)
- Infrastructure as Code principles
- Azure authentication and authorization

#### Practice Exercises

**Exercise 1.1: Installation and Setup**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**Exercise 1.2: First Deployment**
```text
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
```

**Exercise 1.3: Project Structure Analysis**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Self-Assessment Questions
1. Wetin be the three main concepts for azd architecture?
2. Wetin be the purpose of the azure.yaml file?
3. How environments dey help manage different deployment targets?
4. Which authentication methods person fit use with azd?
5. Wetin dey happen when you run `azd up` for the first time?

---

## Progress Tracking and Assessment Framework
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**Exercise 2.2: Advanced Configuration**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**Exercise 2.3: Security Configuration**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Self-Assessment Questions
1. How azd dey handle environment variable precedence?
2. Wetin be deployment hooks, and when you suppose use dem?
3. How you go configure different SKUs for different environments?
4. Wetin be the security implications of different authentication methods?
5. How you go manage secrets and sensitive configuration data?

### Module 3: Deployment and Provisioning (Week 4)

#### Learning Objectives
- Master deployment workflows and best practices
- Understand Infrastructure as Code with Bicep templates
- Implement complex multi-service architectures
- Improve deployment performance and reliability

#### Key Concepts to Master
- Bicep template structure and modules
- Resource dependencies and ordering
- Deployment strategies (blue-green, rolling updates)
- Multi-region deployments
- Database migrations and data management

#### Practice Exercises

**Exercise 3.1: Custom Infrastructure**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Exercise 3.2: Multi-Service Application**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Exercise 3.3: Database Integration**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Self-Assessment Questions
1. Wetin be the advantages of using Bicep instead of ARM templates?
2. How you go handle database migrations for azd deployments?
3. Which strategies dey available for zero-downtime deployments?
4. How you go manage dependencies between services?
5. Wetin you need consider for multi-region deployments?

### Module 4: Pre-Deployment Validation (Week 5)

#### Learning Objectives
- Implement complete pre-deployment checks
- Master capacity planning and resource validation
- Understand SKU selection and cost optimization
- Build automated validation pipelines

#### Key Concepts to Master
- Azure resource quotas and limits
- SKU selection criteria and cost implications
- Automated validation scripts and tools
- Capacity planning methodologies
- Performance testing and optimization

#### Practice Exercises

**Exercise 4.1: Capacity Planning**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**Exercise 4.2: Pre-flight Validation**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**Exercise 4.3: SKU Optimization**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Self-Assessment Questions
1. Which factors suppose influence SKU selection decisions?
2. How you go validate Azure resource availability before deployment?
3. Wetin be the main parts of a pre-flight check system?
4. How you go estimate and control deployment costs?
5. Which monitoring dey important for capacity planning?

### Module 5: Troubleshooting and Debugging (Week 6)

#### Learning Objectives
- Master systematic troubleshooting methods
- Build expertise for debugging complex deployment problems
- Implement complete monitoring and alerting
- Build incident response and recovery procedures

#### Key Concepts to Master
- Common deployment failure patterns
- Log analysis and correlation techniques
- Performance monitoring and optimization
- Security incident detection and response
- Disaster recovery and business continuity

#### Practice Exercises

**Exercise 5.1: Troubleshooting Scenarios**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Exercise 5.2: Monitoring Implementation**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**Exercise 5.3: Incident Response**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Self-Assessment Questions
1. Wetin be the systematic way to troubleshoot azd deployments?
2. How you go connect logs across plenty services and resources?
3. Which monitoring metrics dey most important to detect problems early?
4. How you go implement effective disaster recovery procedures?
5. Wetin be the main parts of an incident response plan?

### Module 6: Advanced Topics and Best Practices (Week 7-8)

#### Learning Objectives
- Implement enterprise-grade deployment patterns
- Master CI/CD integration and automation
- Develop custom templates and contribute to the community
- Understand advanced security and compliance requirements

#### Key Concepts to Master
- CI/CD pipeline integration patterns
- Custom template development and distribution
- Enterprise governance and compliance
- Advanced networking and security configurations
- Performance optimization and cost management

#### Practice Exercises

**Exercise 6.1: CI/CD Integration**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Exercise 6.2: Custom Template Development**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Exercise 6.3: Enterprise Implementation**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Self-Assessment Questions
1. How you go integrate azd into existing CI/CD workflows?
2. Wetin be the main things to consider when developing custom templates?
3. How you go implement governance and compliance for azd deployments?
4. Wetin be the best practices for enterprise-scale deployments?
5. How you fit contribute well to the azd community?

## Practical Projects

### Project 1: Personal Portfolio Website
**Complexity**: Beginner  
**Duration**: 1-2 weeks

Build and deploy personal portfolio website using:
- Static website hosting on Azure Storage
- Custom domain configuration
- CDN integration for global performance
- Automated deployment pipeline

**Deliverables**:
- Working website deployed on Azure
- Custom azd template for portfolio deployments
- Documentation for deployment process
- Cost analysis and optimization recommendations

### Project 2: Task Management Application
**Complexity**: Intermediate  
**Duration**: 2-3 weeks

Create full-stack task management application with:
- React frontend deployed to App Service
- Node.js API backend with authentication
- PostgreSQL database with migrations
- Application Insights monitoring

**Deliverables**:
- Complete application with user authentication
- Database schema and migration scripts
- Monitoring dashboards and alerting rules
- Multi-environment deployment configuration

### Project 3: Microservices E-commerce Platform
**Complexity**: Advanced  
**Duration**: 4-6 weeks

Design and implement microservices-based e-commerce platform:
- Plenty API services (catalog, orders, payments, users)
- Message queue integration with Service Bus
- Redis cache for better performance
- Complete logging and monitoring

**Reference Example**: See [Microservices Architecture](../../../examples/container-app/microservices) for learning sample and deployment guide wey get two services. Queues, persistence, authentication, payment processing, and production hardening na separate project work.

**Deliverables**:
- Complete microservices architecture
- Inter-service communication patterns
- Performance testing and optimization
- Production-ready security implementation

## Assessment and Certification

### Knowledge Checks

Complete these assessments after each module:

**Module 1 Assessment**: Basic concepts and installation
- Multiple choice questions about core concepts
- Practical installation and configuration tasks
- Simple deployment exercise

**Module 2 Assessment**: Configuration and environments
- Environment management scenarios
- Configuration troubleshooting exercises
- Security configuration implementation

**Module 3 Assessment**: Deployment and provisioning
- Infrastructure design challenges
- Multi-service deployment scenarios
- Performance optimization exercises

**Module 4 Assessment**: Pre-deployment validation
- Capacity planning case studies
- Cost optimization scenarios
- Validation pipeline implementation

**Module 5 Assessment**: Troubleshooting and debugging
- Problem diagnosis exercises
- Monitoring implementation tasks
- Incident response simulations

**Module 6 Assessment**: Advanced topics
- CI/CD pipeline design
- Custom template development
- Enterprise architecture scenarios

### Final Capstone Project

Design and implement complete solution wey show say you master all the concepts:

**Requirements**:
- Multi-tier application architecture
- Multiple deployment environments
- Complete monitoring and alerting
- Security and compliance implementation
- Cost optimization and performance tuning
- Complete documentation and runbooks

**Evaluation Criteria**:
- Quality of technical implementation
- How complete the documentation be
- Following security and best practices
- Performance and cost optimization
- How effective the troubleshooting and monitoring be

## Study Resources and References

### Official Documentation
- [Azure Developer CLI Documentation](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Bicep Documentation](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)

### Community Resources
- [AZD Template Gallery](https://azure.github.io/awesome-azd/)
- [Azure-Samples GitHub Organization](https://github.com/Azure-Samples)
- [Azure Developer CLI GitHub Repository](https://github.com/Azure/azure-dev)

### Practice Environments
- [Azure Free Account](https://azure.microsoft.com/free/)
- [Azure DevOps Free Tier](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Additional Tools
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Azure Tools Extension Pack](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Study Schedule Recommendations

### Full-Time Study (8 weeks)
- **Weeks 1-2**: Modules 1-2 (Getting Started, Configuration)
- **Weeks 3-4**: Modules 3-4 (Deployment, Pre-deployment)
- **Weeks 5-6**: Modules 5-6 (Troubleshooting, Advanced Topics)
- **Weeks 7-8**: Practical Projects and Final Assessment

### Part-Time Study (16 weeks)
- **Weeks 1-4**: Module 1 (Getting Started)
- **Weeks 5-7**: Module 2 (Configuration and Environments)
- **Weeks 8-10**: Module 3 (Deployment and Provisioning)
- **Weeks 11-12**: Module 4 (Pre-deployment Validation)
- **Weeks 13-14**: Module 5 (Troubleshooting and Debugging)
- **Weeks 15-16**: Module 6 (Advanced Topics and Assessment)

---

## Progress Tracking and Assessment Framework

### Chapter Completion Checklist

Track your progress for each chapter with these outcomes wey you fit measure:

#### 📚 Chapter 1: Foundation & Quick Start
- [ ] **Installation Complete**: AZD don install and verify for your platform
- [ ] **First Deployment**: Successfully deploy todo-nodejs-mongo template
- [ ] **Environment Setup**: Configure the first environment variables
- [ ] **Resource Navigation**: Explore deployed resources for Azure Portal
- [ ] **Command Mastery**: Dey comfortable with basic AZD commands

#### 🤖 Chapter 2: AI-First Development  
- [ ] **AI Template Deployment**: Successfully deploy azure-search-openai-demo
- [ ] **RAG Implementation**: Configure document indexing and retrieval
- [ ] **Model Configuration**: Set up plenty AI models for different purposes
- [ ] **AI Monitoring**: Implement Application Insights for AI workloads
- [ ] **Performance Optimization**: Tune AI application performance

#### ⚙️ Chapter 3: Configuration & Authentication
- [ ] **Multi-Environment Setup**: Configure dev, staging, and prod environments
- [ ] **Security Implementation**: Set up managed identity authentication
- [ ] **Secrets Management**: Connect Azure Key Vault for sensitive data
- [ ] **Parameter Management**: Create environment-specific configurations
- [ ] **Authentication Mastery**: Implement secure access patterns

#### 🏗️ Chapter 4: Infrastructure as Code & Deployment
- [ ] **Custom Template Creation**: Build multi-service application template
- [ ] **Bicep Mastery**: Create modular, reusable infrastructure components
- [ ] **Deployment Automation**: Implement pre/post deployment hooks
- [ ] **Architecture Design**: Deploy complex microservices architecture
- [ ] **Template Optimization**: Optimize templates for performance and cost

#### 🎯 Chapter 5: Multi-Agent AI Solutions
- [ ] **Retail Architecture Review**: Identify missing application components and plan how to implement and validate dem
- [ ] **Agent Customization**: Change Customer and Inventory agent behaviors
- [ ] **Architecture Scaling**: Implement load balancing and auto-scaling
- [ ] **Production Monitoring**: Set up complete monitoring and alerting
- [ ] **Performance Tuning**: Improve multi-agent system performance

#### 🔍 Chapter 6: Pre-Deployment Validation & Planning
- [ ] **Analisis Capacity**: Analyzis resource wetin applications need
- [ ] **SKU Optimization**: Choose service tiers wey cost no too high
- [ ] **Automation for Validation**: Put check scripts wey go run before deployment
- [ ] **Cost Planning**: Make deployment cost estimates and budgets
- [ ] **Risk Assessment**: Find and reduce deployment risks

#### 🚨 Chapter 7: How to Find and Fix Problems
- [ ] **Diagnostic Skills**: Successfully find and fix deployments wey dem break on purpose
- [ ] **Log Analysis**: Use Azure Monitor and Application Insights well
- [ ] **Performance Tuning**: Make applications wey dey slow perform better
- [ ] **Recovery Procedures**: Set up backup and disaster recovery
- [ ] **Monitoring Setup**: Set up monitoring and alerts wey go warn early

#### 🏢 Chapter 8: Production and Enterprise Patterns
- [ ] **Enterprise Security**: Set up complete security patterns
- [ ] **Governance Framework**: Set up Azure Policy and resource management
- [ ] **Advanced Monitoring**: Make dashboards and automated alerts
- [ ] **CI/CD Integration**: Build automated deployment pipelines
- [ ] **Compliance Implementation**: Meet enterprise compliance requirements

### Learning Timeline and Milestones

#### Week 1-2: Build Your Foundation
- **Milestone**: Deploy your first AI application with AZD
- **Validation**: Application dey work and people fit access am through public URL
- **Skills**: Basic AZD workflows and how to connect AI services

#### Week 3-4: Master Configuration
- **Milestone**: Deploy to plenty environments with secure authentication
- **Validation**: Deploy the same application to dev/staging/prod
- **Skills**: Manage environments and set up security

#### Week 5-6: Infrastructure Expertise
- **Milestone**: Custom template for application wey get complex, plenty services
- **Validation**: Another team member deploy reusable template
- **Skills**: Master Bicep and automate infrastructure

#### Week 7-8: Advanced AI Implementation
- **Milestone**: Production-ready AI solution wey get plenty agents
- **Validation**: System dey handle real-world load and monitoring dey on
- **Skills**: Coordinate plenty agents and optimize performance

#### Week 9-10: Get Ready for Production
- **Milestone**: Enterprise-grade deployment wey meet all compliance requirements
- **Validation**: Pass security review and cost optimization audit
- **Skills**: Governance, monitoring, and CI/CD integration

### Assessment and Certification

#### Ways to Check Wetin You Know
1. **Practical Deployments**: Applications wey dey work for each chapter
2. **Code Reviews**: Check the quality of templates and configuration
3. **Problem Solving**: Troubleshooting examples and solutions
4. **Teach Other Learners**: Explain concepts to other learners
5. **Community Contribution**: Share templates or improvements

#### Wetin You Go Gain for Your Career
- **Portfolio Projects**: Learning deployments and architecture exercises; you need separate implementation and review to make am ready for production
- **Technical Skills**: Expertise for AZD and AI deployment wey meet industry standards
- **Problem-Solving Abilities**: Find problems and optimize things by yourself
- **Community Recognition**: Take active part for Azure developer community
- **Career Advancement**: Skills wey fit apply directly to cloud and AI roles

#### Success Metrics
- **Deployment Success Rate**: >95% of deployments dey succeed
- **Time to Troubleshoot**: <30 minutes for common problems
- **Performance Optimization**: Clear improvements for cost and performance
- **Security Review**: Write down the controls and remaining gaps against wetin your organization need; finishing this course no mean say you get compliance certification
- **Knowledge Transfer**: Ability to mentor other developers

### Keep Learning and Engage with Community

#### Stay Up to Date
- **Azure Updates**: Follow release notes for Azure Developer CLI
- **Community Events**: Join Azure and AI developer events
- **Documentation**: Contribute to community documentation and examples
- **Feedback Loop**: Give feedback about course content and Azure services

#### Career Development
- **Professional Network**: Connect with Azure and AI experts
- **Speaking Opportunities**: Present wetin you learn for conferences or meetups
- **Open Source Contribution**: Contribute to AZD templates and tools
- **Mentorship**: Guide other developers as dem dey learn AZD

---

**Chapter Navigation:**
- **📚 Course Home**: [AZD For Beginners](../README.md)
- **📖 Start Learning**: [Chapter 1: Foundation and Quick Start](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Progress Tracking**: Track how you dey progress through the complete 8-chapter learning system
- **🤝 Community**: [Azure Discord](https://discord.gg/microsoft-azure) for support and discussion

**Track Your Study Progress**: Use this structured guide to master Azure Developer CLI through learning wey dey build step by step, practical work, results wey you fit measure, and benefits for your professional development.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->