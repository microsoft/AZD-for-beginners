# Study Guide - Comprehensive Learning Objectives

**Learning Path Navigation**
- **📚 Course Home**: [AZD For Beginners](../README.md)
- **📖 Start Learning**: [Chapter 1: Foundation & Quick Start](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Progress Tracking**: [Course Completion](../README.md#-course-completion--certification)

## Introduction

This comprehensive study guide provides structured learning objectives, key concepts, practice exercises, and assessment materials to help you master Azure Developer CLI (azd). Use this guide to track your progress and ensure you've covered all essential topics.

## Learning Goals

By completing this study guide, you will:
- Master all fundamental and advanced concepts of Azure Developer CLI
- Develop practical skills in deploying and managing Azure applications
- Build confidence in troubleshooting and optimizing deployments
- Understand production-ready deployment practices and security considerations

## Learning Outcomes

After completing all sections of this study guide, you will be able to:
- Design, deploy, and manage complete application architectures using azd
- Implement comprehensive monitoring, security, and cost optimization strategies
- Troubleshoot complex deployment issues independently
- Create custom templates and contribute to the azd community

## 8-Chapter Learning Structure

Use the [dated sample validation record](../examples/VALIDATION.md) alongside
this guide. Its December baseline is **azd 1.40.2**; the Foundry bundle's
**1.37.0 minimum** is not a latest-version claim. A smoke test is a small check
of a real running service, such as its health response. A successful build
alone does not prove that the service deploys or works.

Start with the [local application learning path](../examples/README.md#recommended-learning-path).
Use generated inputs and Microsoft Entra identity authentication, not saved API
keys or real customer data. The retail scaffold and external projects have
separate implementation, package-network, and deployment limits; use their
recorded evidence to choose an exercise rather than assuming every example is
ready to run unchanged.

### Chapter 1: Foundation & Quick Start (Week 1)
**Duration**: 75-120 minutes including the first deployment | **Complexity**: ⭐

#### Learning Objectives
- Understand Azure Developer CLI core concepts and terminology
- Successfully install and configure AZD on your development platform
- Deploy your first application using an existing template
- Navigate the AZD command-line interface effectively

#### Key Concepts to Master
- AZD project structure and components (azure.yaml, infra/, src/)
- Template-based deployment workflows
- Environment configuration basics
- Resource group and subscription management

#### Practical Exercises
1. **Installation Verification**: Install AZD and verify with `azd version`
2. **First Deployment**: Deploy the [local Flask API](../examples/container-app/simple-flask-api/) and verify its health and CRUD responses; do not start from the archived todo templates
3. **Environment Setup**: Configure your first environment variables
4. **Resource Exploration**: Navigate deployed resources in Azure Portal
5. **Development Environment**: Check `azd version` in the [dev container](../docs/chapter-01-foundation/dev-containers.md); distinguish image-build success from post-create setup and interactive startup
6. **Cleanup Verification**: Review `azd down` for your selected environment and confirm its resources disappear; do not automatically purge or delete reused projects

#### Assessment Questions
- What are the core components of an AZD project?
- How do you initialize a new project from a template?
- What is the difference between `azd up` and `azd deploy`?
- How do you manage multiple environments with AZD?

---

### Chapter 2: AI-First Development (Week 2)
**Duration**: 4-5 hours including the workshop | **Complexity**: ⭐⭐

#### Learning Objectives
- Integrate Microsoft Foundry services with AZD workflows
- Use the GA `microsoft.foundry` bundle with AZD 1.37.0+ for hosted-agent development
- Deploy and configure AI-powered applications
- Understand RAG (Retrieval-Augmented Generation) implementation patterns
- Manage AI model deployments and scaling

#### Key Concepts to Master
- Microsoft Foundry Models service integration and API management
- AI Search configuration and vector indexing
- Model deployment strategies and capacity planning
- AI application monitoring and performance optimization
- Local Agent Inspector versus cloud traces, source-code deployment, and evaluation assets in version control

#### Practical Exercises
1. **Passwordless Chat**: Follow the [local chat CLI](../examples/azure-openai-chat/) to provision its dedicated resources and verify a synthetic response and conversation history
2. **Optional RAG Project**: Review the [Search + OpenAI deployment plan](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) before indexing generated documents; its backend image build does not certify the full application
3. **Model Configuration**: Set up multiple AI models with different purposes
4. **AI Monitoring**: Implement Application Insights for AI workloads
5. **GA Hosted Agent**: Follow the [hosted-agent walkthrough](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); compare local and cloud responses, review an evaluation result, and verify cleanup ownership

#### Assessment Questions
- How do you configure Microsoft Foundry Models services in an AZD template?
- What are the key components of a RAG architecture?
- How do you manage AI model capacity and scaling?
- What monitoring metrics are important for AI applications?
- Which extensions are included in `microsoft.foundry`, and why are evaluations installed separately?
- Why do local agent tests still incur Azure model charges?
- What does `azd down` leave behind when you reuse an existing Foundry project?
- Why does a working local chat CLI not establish that a hosted-agent or RAG application has been deployed?

---

### Chapter 3: Configuration & Authentication (Week 3)
**Duration**: 90-150 minutes including integration practice | **Complexity**: ⭐⭐

#### Learning Objectives
- Master environment configuration and management strategies
- Implement secure authentication patterns and managed identity
- Organize resources with proper naming conventions
- Configure multi-environment deployments (dev, staging, prod)

#### Key Concepts to Master
- Environment hierarchy and configuration precedence
- Managed identity and service principal authentication
- Key Vault integration for secrets management
- Environment-specific parameter management

#### Practical Exercises
1. **Multi-Environment Setup**: Configure dev, staging, and prod environments
2. **Security Configuration**: Implement managed identity authentication
3. **Secrets Management**: Integrate Azure Key Vault for sensitive data
4. **Parameter Management**: Create environment-specific configurations

#### Assessment Questions
- How do you configure different environments with AZD?
- What are the benefits of using managed identity over service principals?
- How do you securely manage application secrets?
- What is the configuration hierarchy in AZD?

---

### Chapter 4: Infrastructure as Code & Deployment (Week 4-5)
**Duration**: 2-3 hours reading; allow extra deployment time | **Complexity**: ⭐⭐⭐

#### Learning Objectives
- Create and customize Bicep infrastructure templates
- Implement advanced deployment patterns and workflows
- Understand resource provisioning strategies
- Design scalable multi-service architectures

- Deploy containerized applications using Azure Container Apps and AZD


#### Key Concepts to Master
- Bicep template structure and best practices
- Resource dependencies and deployment ordering
- Parameter files and template modularity
- Custom hooks and deployment automation
- Container app deployment patterns (quick start, production, microservices)

#### Practical Exercises
1. **Custom Template Creation**: Build a multi-service application template
2. **Bicep Mastery**: Create modular, reusable infrastructure components
3. **Deployment Automation**: Implement pre/post deployment hooks
4. **Architecture Design**: Deploy complex microservices architecture
5. **Container App Deployment**: Deploy the [Simple Flask API](../examples/container-app/simple-flask-api/) and [Microservices Architecture](../examples/container-app/microservices/) examples using AZD

#### Assessment Questions
- How do you create custom Bicep templates for AZD?
- What are the best practices for organizing infrastructure code?
- How do you handle resource dependencies in templates?
- What deployment patterns support zero-downtime updates?

---

### Chapter 5: Multi-Agent AI Solutions (Week 6-7)
**Duration**: 2-3 hours | **Complexity**: ⭐⭐⭐⭐

#### Learning Objectives
- Design and implement multi-agent AI architectures
- Orchestrate agent coordination and communication
- Identify the implementation and monitoring work required before production
- Understand agent specialization and workflow patterns
- Integrate containerized microservices as part of multi-agent solutions

#### Key Concepts to Master
- Multi-agent architecture patterns and design principles
- Agent communication protocols and data flow
- Load balancing and scaling strategies for AI agents
- Production monitoring for multi-agent systems
- Service-to-service communication in containerized environments

#### Practical Exercises
1. **Retail Architecture Review**: Analyze the retail blueprint and identify which application components must be implemented before deployment
2. **Agent Design**: Specify Customer and Inventory agent behavior as implementation work; the retail containers contain no agent code
3. **Architecture Scaling**: Draft load-balancing and failover tests instead of assuming they are supplied
4. **Production Monitoring**: Define monitoring and alerting requirements; provisioning Application Insights does not instrument an application
5. **Microservices Integration**: Extend the [Microservices Architecture](../examples/container-app/microservices/) example to support agent-based workflows
6. **Optional Model Smoke**: Review the retail [synthetic inference checker](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) after separately approved provisioning; all four deployments are required, and model inference is not an agent end-to-end test

#### Assessment Questions
- How do you design effective multi-agent communication patterns?
- What are the key considerations for scaling AI agent workloads?
- How do you monitor and debug multi-agent AI systems?
- What production patterns ensure reliability for AI agents?

---

### Chapter 6: Pre-Deployment Validation & Planning (Week 8)
**Duration**: 2-4 hours reading; allow extra adapted-lab time | **Complexity**: ⭐⭐

#### Learning Objectives
- Perform comprehensive capacity planning and resource validation
- Select optimal Azure SKUs for cost-effectiveness
- Implement automated pre-flight checks and validation
- Plan deployments with cost optimization strategies

#### Key Concepts to Master
- Azure resource quotas and capacity limitations
- SKU selection criteria and cost optimization
- Automated validation scripts and testing
- Deployment planning and risk assessment

#### Practical Exercises
1. **Capacity Analysis**: Analyze resource requirements for your applications
2. **SKU Optimization**: Compare and select cost-effective service tiers
3. **Validation Automation**: Implement pre-deployment check scripts
4. **Cost Planning**: Create deployment cost estimates and budgets

#### Assessment Questions
- How do you validate Azure capacity before deployment?
- What factors influence SKU selection decisions?
- How do you automate pre-deployment validation?
- What strategies help optimize deployment costs?
- Why can ARM validation and available model quota pass while a service still rejects provisioning?
- What should you do when Azure reports an account-level provisioning restriction rather than a capacity shortage?

---

### Chapter 7: Troubleshooting & Debugging (Week 9)
**Duration**: 1-1.5 hours | **Complexity**: ⭐⭐

#### Learning Objectives
- Develop systematic debugging approaches for AZD deployments
- Resolve common deployment and configuration issues
- Debug AI-specific problems and performance issues
- Implement monitoring and alerting for proactive issue detection

#### Key Concepts to Master
- Diagnostic techniques and logging strategies
- Common failure patterns and their solutions
- Performance monitoring and optimization
- Incident response and recovery procedures

#### Practical Exercises
1. **Diagnostic Skills**: Practice with intentionally broken deployments
2. **Log Analysis**: Use Azure Monitor and Application Insights effectively
3. **Performance Tuning**: Optimize slow-performing applications
4. **Recovery Procedures**: Implement backup and disaster recovery
5. **Safe Failure Handling**: Redact private diagnostics; stop and contact Azure support for a service-side provisioning restriction rather than changing identities, regions or APIs to bypass it

#### Assessment Questions
- What are the most common AZD deployment failures?
- How do you debug authentication and permission issues?
- What monitoring strategies help prevent production issues?
- How do you optimize application performance in Azure?

---

### Chapter 8: Production & Enterprise Patterns (Week 10-11)
**Duration**: 2-3 hours | **Complexity**: ⭐⭐⭐⭐

#### Learning Objectives
- Implement enterprise-grade deployment strategies
- Design security patterns and compliance frameworks
- Establish monitoring, governance, and cost management
- Create scalable CI/CD pipelines with AZD integration
- Apply best practices for production container app deployments (security, monitoring, cost, CI/CD)

#### Key Concepts to Master
- Enterprise security and compliance requirements
- Governance frameworks and policy implementation
- Advanced monitoring and cost management
- CI/CD integration and automated deployment pipelines
- Blue-green and canary deployment strategies for containerized workloads

#### Practical Exercises
1. **Enterprise Security**: Implement comprehensive security patterns
2. **Governance Framework**: Set up Azure Policy and resource management
3. **Advanced Monitoring**: Create dashboards and automated alerting
4. **CI/CD Integration**: Build automated deployment pipelines
5. **Production Container Apps**: Apply security, monitoring, and cost optimization to the [Microservices Architecture](../examples/container-app/microservices/) example

#### Assessment Questions
- How do you implement enterprise security in AZD deployments?
- What governance patterns ensure compliance and cost control?
- How do you design scalable monitoring for production systems?
- What CI/CD patterns work best with AZD workflows?

#### Learning Objectives
- Understand Azure Developer CLI fundamentals and core concepts
- Successfully install and configure azd on your development environment
- Complete your first deployment using an existing template
- Navigate the azd project structure and understand key components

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
1. What are the three core concepts of azd architecture?
2. What is the purpose of the azure.yaml file?
3. How do environments help manage different deployment targets?
4. What authentication methods can be used with azd?
5. What happens when you run `azd up` for the first time?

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
1. How does azd handle environment variable precedence?
2. What are deployment hooks and when should you use them?
3. How do you configure different SKUs for different environments?
4. What are the security implications of different authentication methods?
5. How do you manage secrets and sensitive configuration data?

### Module 3: Deployment and Provisioning (Week 4)

#### Learning Objectives
- Master deployment workflows and best practices
- Understand Infrastructure as Code with Bicep templates
- Implement complex multi-service architectures
- Optimize deployment performance and reliability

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
1. What are the advantages of using Bicep over ARM templates?
2. How do you handle database migrations in azd deployments?
3. What strategies exist for zero-downtime deployments?
4. How do you manage dependencies between services?
5. What are the considerations for multi-region deployments?

### Module 4: Pre-Deployment Validation (Week 5)

#### Learning Objectives
- Implement comprehensive pre-deployment checks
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
1. What factors should influence SKU selection decisions?
2. How do you validate Azure resource availability before deployment?
3. What are the key components of a pre-flight check system?
4. How do you estimate and control deployment costs?
5. What monitoring is essential for capacity planning?

### Module 5: Troubleshooting and Debugging (Week 6)

#### Learning Objectives
- Master systematic troubleshooting methodologies
- Develop expertise in debugging complex deployment issues
- Implement comprehensive monitoring and alerting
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
1. What is the systematic approach to troubleshooting azd deployments?
2. How do you correlate logs across multiple services and resources?
3. What monitoring metrics are most critical for early problem detection?
4. How do you implement effective disaster recovery procedures?
5. What are the key components of an incident response plan?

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
1. How do you integrate azd into existing CI/CD workflows?
2. What are the key considerations for custom template development?
3. How do you implement governance and compliance in azd deployments?
4. What are the best practices for enterprise-scale deployments?
5. How do you contribute effectively to the azd community?

## Practical Projects

### Project 1: Personal Portfolio Website
**Complexity**: Beginner  
**Duration**: 1-2 weeks

Build and deploy a personal portfolio website using:
- Static website hosting on Azure Storage
- Custom domain configuration
- CDN integration for global performance
- Automated deployment pipeline

**Deliverables**:
- Working website deployed on Azure
- Custom azd template for portfolio deployments
- Documentation of deployment process
- Cost analysis and optimization recommendations

### Project 2: Task Management Application
**Complexity**: Intermediate  
**Duration**: 2-3 weeks

Create a full-stack task management application with:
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

Design and implement a microservices-based e-commerce platform:
- Multiple API services (catalog, orders, payments, users)
- Message queue integration with Service Bus
- Redis cache for performance optimization
- Comprehensive logging and monitoring

**Reference Example**: See [Microservices Architecture](../examples/container-app/microservices/) for a two-service learning sample and deployment guide. Queues, persistence, authentication, payment processing, and production hardening are separate project work.

**Deliverables**:
- Complete microservices architecture
- Inter-service communication patterns
- Performance testing and optimization
- Production-ready security implementation

## Assessment and Certification

### Knowledge Checks

Complete these assessments after each module:

**Module 1 Assessment**: Basic concepts and installation
- Multiple choice questions on core concepts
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

Design and implement a complete solution that demonstrates mastery of all concepts:

**Requirements**:
- Multi-tier application architecture
- Multiple deployment environments
- Comprehensive monitoring and alerting
- Security and compliance implementation
- Cost optimization and performance tuning
- Complete documentation and runbooks

**Evaluation Criteria**:
- Technical implementation quality
- Documentation completeness
- Security and best practices adherence
- Performance and cost optimization
- Troubleshooting and monitoring effectiveness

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

Track your progress through each chapter with these measurable outcomes:

#### 📚 Chapter 1: Foundation & Quick Start
- [ ] **Installation Complete**: AZD installed and verified on your platform
- [ ] **First Deployment**: Successfully deployed todo-nodejs-mongo template
- [ ] **Environment Setup**: Configured first environment variables
- [ ] **Resource Navigation**: Explored deployed resources in Azure Portal
- [ ] **Command Mastery**: Comfortable with basic AZD commands

#### 🤖 Chapter 2: AI-First Development  
- [ ] **AI Template Deployment**: Deployed azure-search-openai-demo successfully
- [ ] **RAG Implementation**: Configured document indexing and retrieval
- [ ] **Model Configuration**: Set up multiple AI models with different purposes
- [ ] **AI Monitoring**: Implemented Application Insights for AI workloads
- [ ] **Performance Optimization**: Tuned AI application performance

#### ⚙️ Chapter 3: Configuration & Authentication
- [ ] **Multi-Environment Setup**: Configured dev, staging, and prod environments
- [ ] **Security Implementation**: Set up managed identity authentication
- [ ] **Secrets Management**: Integrated Azure Key Vault for sensitive data
- [ ] **Parameter Management**: Created environment-specific configurations
- [ ] **Authentication Mastery**: Implemented secure access patterns

#### 🏗️ Chapter 4: Infrastructure as Code & Deployment
- [ ] **Custom Template Creation**: Built a multi-service application template
- [ ] **Bicep Mastery**: Created modular, reusable infrastructure components
- [ ] **Deployment Automation**: Implemented pre/post deployment hooks
- [ ] **Architecture Design**: Deployed complex microservices architecture
- [ ] **Template Optimization**: Optimized templates for performance and cost

#### 🎯 Chapter 5: Multi-Agent AI Solutions
- [ ] **Retail Architecture Review**: Identified missing application components and planned their implementation and validation
- [ ] **Agent Customization**: Modified Customer and Inventory agent behaviors
- [ ] **Architecture Scaling**: Implemented load balancing and auto-scaling
- [ ] **Production Monitoring**: Set up comprehensive monitoring and alerting
- [ ] **Performance Tuning**: Optimized multi-agent system performance

#### 🔍 Chapter 6: Pre-Deployment Validation & Planning
- [ ] **Capacity Analysis**: Analyzed resource requirements for applications
- [ ] **SKU Optimization**: Selected cost-effective service tiers
- [ ] **Validation Automation**: Implemented pre-deployment check scripts
- [ ] **Cost Planning**: Created deployment cost estimates and budgets
- [ ] **Risk Assessment**: Identified and mitigated deployment risks

#### 🚨 Chapter 7: Troubleshooting & Debugging
- [ ] **Diagnostic Skills**: Successfully debugged intentionally broken deployments
- [ ] **Log Analysis**: Used Azure Monitor and Application Insights effectively
- [ ] **Performance Tuning**: Optimized slow-performing applications
- [ ] **Recovery Procedures**: Implemented backup and disaster recovery
- [ ] **Monitoring Setup**: Created proactive monitoring and alerting

#### 🏢 Chapter 8: Production & Enterprise Patterns
- [ ] **Enterprise Security**: Implemented comprehensive security patterns
- [ ] **Governance Framework**: Set up Azure Policy and resource management
- [ ] **Advanced Monitoring**: Created dashboards and automated alerting
- [ ] **CI/CD Integration**: Built automated deployment pipelines
- [ ] **Compliance Implementation**: Met enterprise compliance requirements

### Learning Timeline and Milestones

#### Week 1-2: Foundation Building
- **Milestone**: Deploy first AI application using AZD
- **Validation**: Working application accessible via public URL
- **Skills**: Basic AZD workflows and AI service integration

#### Week 3-4: Configuration Mastery
- **Milestone**: Multi-environment deployment with secure authentication
- **Validation**: Same application deployed to dev/staging/prod
- **Skills**: Environment management and security implementation

#### Week 5-6: Infrastructure Expertise
- **Milestone**: Custom template for complex multi-service application
- **Validation**: Reusable template deployed by another team member
- **Skills**: Bicep mastery and infrastructure automation

#### Week 7-8: Advanced AI Implementation
- **Milestone**: Production-ready multi-agent AI solution
- **Validation**: System handling real-world load with monitoring
- **Skills**: Multi-agent orchestration and performance optimization

#### Week 9-10: Production Readiness
- **Milestone**: Enterprise-grade deployment with full compliance
- **Validation**: Passes security review and cost optimization audit
- **Skills**: Governance, monitoring, and CI/CD integration

### Assessment and Certification

#### Knowledge Validation Methods
1. **Practical Deployments**: Working applications for each chapter
2. **Code Reviews**: Template and configuration quality assessment
3. **Problem Solving**: Troubleshooting scenarios and solutions
4. **Peer Teaching**: Explain concepts to other learners
5. **Community Contribution**: Share templates or improvements

#### Professional Development Outcomes
- **Portfolio Projects**: Learning deployments and architecture exercises; production readiness requires separate implementation and review
- **Technical Skills**: Industry-standard AZD and AI deployment expertise
- **Problem-Solving Abilities**: Independent troubleshooting and optimization
- **Community Recognition**: Active participation in Azure developer community
- **Career Advancement**: Skills directly applicable to cloud and AI roles

#### Success Metrics
- **Deployment Success Rate**: >95% successful deployments
- **Troubleshooting Time**: <30 minutes for common issues
- **Performance Optimization**: Demonstrable improvements in cost and performance
- **Security Review**: Document controls and remaining gaps against your organization's requirements; course completion does not certify compliance
- **Knowledge Transfer**: Ability to mentor other developers

### Continuous Learning and Community Engagement

#### Stay Current
- **Azure Updates**: Follow Azure Developer CLI release notes
- **Community Events**: Participate in Azure and AI developer events
- **Documentation**: Contribute to community documentation and examples
- **Feedback Loop**: Provide feedback on course content and Azure services

#### Career Development
- **Professional Network**: Connect with Azure and AI experts
- **Speaking Opportunities**: Present learnings at conferences or meetups
- **Open Source Contribution**: Contribute to AZD templates and tools
- **Mentorship**: Guide other developers in their AZD learning journey

---

**Chapter Navigation:**
- **📚 Course Home**: [AZD For Beginners](../README.md)
- **📖 Start Learning**: [Chapter 1: Foundation & Quick Start](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Progress Tracking**: Track your advancement through the comprehensive 8-chapter learning system
- **🤝 Community**: [Azure Discord](https://discord.gg/microsoft-azure) for support and discussion

**Study Progress Tracking**: Use this structured guide to master Azure Developer CLI through progressive, practical learning with measurable outcomes and professional development benefits.