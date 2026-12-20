# Gabay sa Pag-aaral - Komprehensibong mga Layunin sa Pagkatuto

**Pag-navigate sa Landas ng Pagkatuto**
- **📚 Home ng Kurso**: [AZD para sa mga Nagsisimula](../README.md)
- **📖 Simulan ang Pag-aaral**: [Kabanata 1: Pundasyon at Mabilis na Pagsisimula](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Pagsubaybay sa Progreso**: [Pagkumpleto ng Kurso](../README.md#-course-completion--certification)

## Panimula

Nagbibigay ang komprehensibong gabay sa pag-aaral na ito ng mga nakabalangkas na layunin sa pagkatuto, mahahalagang konsepto, pagsasanay, at mga materyal sa pagtatasa upang matulungan kang lubusang matutunan ang Azure Developer CLI (azd). Gamitin ang gabay na ito upang subaybayan ang iyong progreso at tiyaking natalakay mo ang lahat ng mahahalagang paksa.

## Mga Layunin sa Pagkatuto

Sa pagkumpleto ng gabay sa pag-aaral na ito, ikaw ay:
- Lubusang matututo sa lahat ng batayan at advanced na konsepto ng Azure Developer CLI
- Magkakaroon ng praktikal na kasanayan sa pag-deploy at pamamahala ng mga Azure application
- Magkakaroon ng kumpiyansa sa pag-troubleshoot at pag-optimize ng mga deployment
- Mauunawaan ang mga kasanayan sa deployment na handa para sa production at mga pagsasaalang-alang sa seguridad

## Mga Kinalabasan ng Pagkatuto

Pagkatapos kumpletuhin ang lahat ng seksyon ng gabay na ito, magagawa mong:
- Magdisenyo, mag-deploy, at mamahala ng kumpletong mga arkitektura ng application gamit ang azd
- Magpatupad ng komprehensibong mga estratehiya para sa monitoring, seguridad, at pag-optimize ng gastos
- Mag-troubleshoot nang mag-isa ng mga kumplikadong problema sa deployment
- Gumawa ng mga custom na template at mag-ambag sa komunidad ng azd

## Istruktura ng Pagkatuto sa 8 Kabanata

Gamitin ang [may petsang tala ng pagpapatunay ng sample](../examples/VALIDATION.md) kasabay ng
gabay na ito. Ang baseline nito noong Disyembre ay **azd 1.40.2**; ang
**minimum na 1.37.0** ng Foundry bundle ay hindi nangangahulugang iyon ang pinakabagong bersyon. Ang smoke test ay isang maliit na pagsusuri
sa isang aktuwal na tumatakbong serbisyo, gaya ng health response nito. Ang matagumpay na build
lamang ay hindi nagpapatunay na nade-deploy o gumagana ang serbisyo.

Magsimula sa [landas ng pagkatuto para sa lokal na application](../examples/README.md#recommended-learning-path).
Gumamit ng mga nabuong input at Microsoft Entra identity authentication, hindi ng mga naka-save na API
key o aktuwal na data ng customer. Ang retail scaffold at mga panlabas na proyekto ay may
magkakahiwalay na limitasyon sa implementation, package-network, at deployment; gamitin ang kanilang
naitalang ebidensya sa pagpili ng pagsasanay sa halip na ipalagay na ang bawat halimbawa ay
handa nang patakbuhin nang walang pagbabago.

### Kabanata 1: Pundasyon at Mabilis na Pagsisimula (Linggo 1)
**Tagal**: 75-120 minuto kasama ang unang deployment | **Antas ng Kahirapan**: ⭐

#### Mga Layunin sa Pagkatuto
- Unawain ang mga pangunahing konsepto at terminolohiya ng Azure Developer CLI
- Matagumpay na i-install at i-configure ang AZD sa iyong development platform
- I-deploy ang iyong unang application gamit ang isang umiiral na template
- Mabisang gamitin ang AZD command-line interface

#### Mahahalagang Konseptong Dapat Matutunan
- Istruktura at mga bahagi ng AZD project (azure.yaml, infra/, src/)
- Mga workflow ng deployment na nakabatay sa template
- Mga batayan ng environment configuration
- Pamamahala ng resource group at subscription

#### Mga Praktikal na Pagsasanay
1. **Pagpapatunay ng Installation**: I-install ang AZD at i-verify gamit ang `azd version`
2. **Unang Deployment**: I-deploy ang [lokal na Flask API](../../../examples/container-app/simple-flask-api) at i-verify ang health at CRUD responses nito; huwag magsimula sa mga naka-archive na todo template
3. **Pag-set Up ng Environment**: I-configure ang iyong unang mga environment variable
4. **Paggalugad ng Resources**: Tingnan ang mga na-deploy na resource sa Azure Portal
5. **Development Environment**: Suriin ang `azd version` sa [dev container](../docs/chapter-01-foundation/dev-containers.md); pag-ibahin ang tagumpay ng image build sa post-create setup at interactive startup
6. **Pagpapatunay ng Cleanup**: Suriin ang `azd down` para sa napili mong environment at tiyaking nawawala ang mga resource nito; huwag awtomatikong i-purge o burahin ang mga proyektong muling ginagamit

#### Mga Tanong sa Pagtatasa
- Ano ang mga pangunahing bahagi ng isang AZD project?
- Paano ka mag-initialize ng bagong proyekto mula sa isang template?
- Ano ang pagkakaiba ng `azd up` at `azd deploy`?
- Paano mo pinamamahalaan ang maraming environment gamit ang AZD?

---

### Kabanata 2: AI-First Development (Linggo 2)
**Tagal**: 4-5 oras kasama ang workshop | **Antas ng Kahirapan**: ⭐⭐

#### Mga Layunin sa Pagkatuto
- Isama ang mga serbisyo ng Microsoft Foundry sa mga AZD workflow
- Gamitin ang GA `microsoft.foundry` bundle kasama ang AZD 1.37.0+ para sa hosted-agent development
- Mag-deploy at mag-configure ng mga application na pinapagana ng AI
- Unawain ang mga pattern ng pagpapatupad ng RAG (Retrieval-Augmented Generation) sa mga application
- Pamahalaan ang mga deployment at scaling ng AI model

#### Mahahalagang Konseptong Dapat Matutunan
- Integrasyon ng serbisyo ng Microsoft Foundry Models at pamamahala ng API
- Configuration ng AI Search at vector indexing
- Mga estratehiya sa deployment ng model at pagpaplano ng kapasidad
- Monitoring ng AI application at pag-optimize ng performance
- Local Agent Inspector kumpara sa cloud traces, deployment ng source code, at mga evaluation asset sa version control

#### Mga Praktikal na Pagsasanay
1. **Chat na Walang Password**: Sundin ang [lokal na chat CLI](../../../examples/azure-openai-chat) upang i-provision ang mga nakalaang resource nito at i-verify ang isang sintetikong tugon at kasaysayan ng pag-uusap
2. **Opsyonal na RAG Project**: Suriin ang [plano ng deployment ng Search + OpenAI](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) bago i-index ang mga nabuong dokumento; hindi pinatutunayan ng backend image build nito na gumagana ang buong application
3. **Configuration ng Model**: Mag-set up ng maraming AI model na may magkakaibang layunin
4. **AI Monitoring**: Ipatupad ang Application Insights para sa mga AI workload
5. **GA Hosted Agent**: Sundin ang [gabay sa hosted agent](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); ihambing ang mga lokal at cloud response, suriin ang isang resulta ng evaluation, at i-verify kung sino ang responsable sa cleanup

#### Mga Tanong sa Pagtatasa
- Paano mo kino-configure ang mga serbisyo ng Microsoft Foundry Models sa isang AZD template?
- Ano ang mahahalagang bahagi ng isang RAG architecture?
- Paano mo pinamamahalaan ang kapasidad at scaling ng AI model?
- Anong mga monitoring metric ang mahalaga para sa mga AI application?
- Aling mga extension ang kasama sa `microsoft.foundry`, at bakit hiwalay na ini-install ang mga evaluation?
- Bakit nagkakaroon pa rin ng singil sa Azure model ang mga lokal na pagsubok ng agent?
- Ano ang iniiwan ng `azd down` kapag muli mong ginagamit ang isang umiiral na Foundry project?
- Bakit hindi pinatutunayan ng gumaganang lokal na chat CLI na na-deploy na ang isang hosted-agent o RAG application?

---

### Kabanata 3: Configuration at Authentication (Linggo 3)
**Tagal**: 90-150 minuto kasama ang pagsasanay sa integrasyon | **Antas ng Kahirapan**: ⭐⭐

#### Mga Layunin sa Pagkatuto
- Lubusang matutunan ang mga estratehiya sa configuration at pamamahala ng environment
- Magpatupad ng mga ligtas na authentication pattern at managed identity
- Ayusin ang mga resource gamit ang wastong mga convention sa pagpapangalan
- I-configure ang mga deployment sa maraming environment (dev, staging, prod)

#### Mahahalagang Konseptong Dapat Matutunan
- Hierarchy ng environment at pagkakasunod ng priyoridad ng configuration
- Managed identity at service principal authentication
- Integrasyon ng Key Vault para sa pamamahala ng mga secret
- Pamamahala ng mga parameter na partikular sa environment

#### Mga Praktikal na Pagsasanay
1. **Pag-set Up ng Maraming Environment**: I-configure ang mga environment na dev, staging, at prod
2. **Configuration ng Seguridad**: Ipatupad ang managed identity authentication
3. **Pamamahala ng mga Secret**: Isama ang Azure Key Vault para sa sensitibong data
4. **Pamamahala ng Parameter**: Gumawa ng mga configuration na partikular sa environment

#### Mga Tanong sa Pagtatasa
- Paano mo kino-configure ang iba't ibang environment gamit ang AZD?
- Ano ang mga pakinabang ng paggamit ng managed identity sa halip na mga service principal?
- Paano mo ligtas na pinamamahalaan ang mga secret ng application?
- Ano ang configuration hierarchy sa AZD?

---

### Kabanata 4: Infrastructure as Code at Deployment (Linggo 4-5)
**Tagal**: 2-3 oras na pagbabasa; maglaan ng dagdag na oras para sa deployment | **Antas ng Kahirapan**: ⭐⭐⭐

#### Mga Layunin sa Pagkatuto
- Gumawa at mag-customize ng mga Bicep infrastructure template
- Magpatupad ng mga advanced na deployment pattern at workflow
- Unawain ang mga estratehiya sa pag-provision ng resource
- Magdisenyo ng mga scalable na multi-service architecture

- Mag-deploy ng mga containerized application gamit ang Azure Container Apps at AZD


#### Mahahalagang Konseptong Dapat Matutunan
- Istruktura ng Bicep template at pinakamahuhusay na kasanayan
- Mga dependency ng resource at pagkakasunod-sunod ng deployment
- Mga parameter file at modularity ng template
- Mga custom hook at automation ng deployment
- Mga pattern ng deployment ng container app (mabilis na pagsisimula, production, microservices)

#### Mga Praktikal na Pagsasanay
1. **Paggawa ng Custom na Template**: Bumuo ng multi-service application template
2. **Pagpapahusay sa Bicep**: Gumawa ng mga modular at reusable na bahagi ng infrastructure
3. **Automation ng Deployment**: Magpatupad ng mga hook bago/pagkatapos ng deployment
4. **Disenyo ng Architecture**: Mag-deploy ng kumplikadong microservices architecture
5. **Deployment ng Container App**: I-deploy ang mga halimbawa ng [Simple Flask API](../../../examples/container-app/simple-flask-api) at [Microservices Architecture](../../../examples/container-app/microservices) gamit ang AZD

#### Mga Tanong sa Pagtatasa
- Paano ka gumagawa ng mga custom na Bicep template para sa AZD?
- Ano ang pinakamahuhusay na kasanayan sa pag-aayos ng infrastructure code?
- Paano mo pinangangasiwaan ang mga dependency ng resource sa mga template?
- Aling mga deployment pattern ang sumusuporta sa mga update na walang downtime?

---

### Kabanata 5: Mga Multi-Agent AI Solution (Linggo 6-7)
**Tagal**: 2-3 oras | **Antas ng Kahirapan**: ⭐⭐⭐⭐

#### Mga Layunin sa Pagkatuto
- Magdisenyo at magpatupad ng mga multi-agent AI architecture
- Pamahalaan ang koordinasyon at komunikasyon ng mga agent
- Tukuyin ang gawaing pagpapatupad at monitoring na kinakailangan bago ang production
- Unawain ang espesyalisasyon ng agent at mga workflow pattern
- Isama ang mga containerized microservice bilang bahagi ng mga multi-agent solution

#### Mahahalagang Konseptong Dapat Matutunan
- Mga pattern ng multi-agent architecture at mga prinsipyo ng disenyo
- Mga protocol ng komunikasyon ng agent at daloy ng data
- Mga estratehiya sa load balancing at scaling para sa mga AI agent
- Production monitoring para sa mga multi-agent system
- Komunikasyon sa pagitan ng mga serbisyo sa mga containerized environment

#### Mga Praktikal na Pagsasanay
1. **Pagsusuri ng Retail Architecture**: Suriin ang retail blueprint at tukuyin kung aling mga bahagi ng application ang dapat ipatupad bago ang deployment
2. **Disenyo ng Agent**: Tukuyin ang gawi ng mga Customer at Inventory agent bilang gawaing dapat ipatupad; walang agent code ang mga retail container
3. **Scaling ng Architecture**: Bumuo ng mga pagsubok sa load balancing at failover sa halip na ipalagay na nakahanda na ang mga ito
4. **Production Monitoring**: Tukuyin ang mga kinakailangan sa monitoring at alerting; hindi awtomatikong nalalagyan ng instrumentation ang isang application sa pag-provision ng Application Insights
5. **Integrasyon ng Microservices**: Palawakin ang halimbawa ng [Microservices Architecture](../../../examples/container-app/microservices) upang suportahan ang mga workflow na nakabatay sa agent
6. **Opsyonal na Model Smoke Test**: Suriin ang retail [synthetic inference checker](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) pagkatapos ng hiwalay na inaprubahang provisioning; kinakailangan ang lahat ng apat na deployment, at ang model inference ay hindi end-to-end test ng agent

#### Mga Tanong sa Pagtatasa
- Paano ka nagdidisenyo ng mabisang mga pattern ng komunikasyon ng multi-agent?
- Ano ang mahahalagang pagsasaalang-alang sa pag-scale ng mga workload ng AI agent?
- Paano mo sinusubaybayan at dine-debug ang mga multi-agent AI system?
- Aling mga production pattern ang tumitiyak sa pagiging maaasahan ng mga AI agent?

---

### Kabanata 6: Pagpapatunay at Pagpaplano Bago ang Deployment (Linggo 8)
**Tagal**: 2-4 oras na pagbabasa; maglaan ng dagdag na oras para sa inangkop na lab | **Antas ng Kahirapan**: ⭐⭐

#### Mga Layunin sa Pagkatuto
- Magsagawa ng komprehensibong pagpaplano ng kapasidad at pagpapatunay ng resource
- Pumili ng pinakamainam na Azure SKU para sa matipid na paggamit
- Magpatupad ng mga automated na paunang pagsusuri at pagpapatunay
- Magplano ng mga deployment gamit ang mga estratehiya sa pag-optimize ng gastos

#### Mahahalagang Konseptong Dapat Matutunan
- Mga quota ng Azure resource at limitasyon sa kapasidad
- Mga pamantayan sa pagpili ng SKU at pag-optimize ng gastos
- Mga automated validation script at pagsubok
- Pagpaplano ng deployment at pagtatasa ng panganib

#### Mga Praktikal na Pagsasanay
1. **Pagsusuri ng Kapasidad**: Suriin ang mga kinakailangan sa resource ng iyong mga application
2. **Pag-optimize ng SKU**: Ihambing at piliin ang mga matipid na antas ng serbisyo
3. **Automation ng Pagpapatunay**: Magpatupad ng mga script para sa pagsusuri bago ang deployment
4. **Pagpaplano ng Gastos**: Gumawa ng mga pagtatantya at badyet para sa gastos ng deployment

#### Mga Tanong sa Pagtatasa
- Paano mo pinapatunayan ang kapasidad ng Azure bago ang deployment?
- Anong mga salik ang nakaaapekto sa mga desisyon sa pagpili ng SKU?
- Paano mo ina-automate ang pagpapatunay bago ang deployment?
- Anong mga estratehiya ang nakatutulong sa pag-optimize ng gastos sa deployment?
- Bakit maaaring pumasa ang ARM validation at pagsusuri ng available na model quota ngunit tanggihan pa rin ng isang serbisyo ang provisioning?
- Ano ang dapat mong gawin kapag nag-uulat ang Azure ng paghihigpit sa provisioning sa antas ng account sa halip na kakulangan sa kapasidad?

---

### Kabanata 7: Troubleshooting at Debugging (Linggo 9)
**Tagal**: 1-1.5 oras | **Antas ng Kahirapan**: ⭐⭐

#### Mga Layunin sa Pagkatuto
- Bumuo ng mga sistematikong paraan ng pag-debug ng mga AZD deployment
- Lutasin ang mga karaniwang problema sa deployment at configuration
- I-debug ang mga problemang partikular sa AI at mga problema sa performance
- Magpatupad ng monitoring at alerting upang maagap na matukoy ang mga problema

#### Mahahalagang Konseptong Dapat Matutunan
- Mga diagnostic technique at estratehiya sa logging
- Mga karaniwang pattern ng failure at ang mga solusyon sa mga ito
- Monitoring at pag-optimize ng performance
- Mga pamamaraan sa pagtugon sa insidente at pagbawi

#### Mga Praktikal na Pagsasanay
1. **Mga Kasanayan sa Diagnostics**: Magsanay gamit ang mga deployment na sadyang may sira
2. **Pagsusuri ng Log**: Gamitin nang mabisa ang Azure Monitor at Application Insights
3. **Pagpapahusay ng Performance**: I-optimize ang mga application na mabagal gumana
4. **Mga Pamamaraan sa Pagbawi**: Magpatupad ng backup at disaster recovery
5. **Ligtas na Paghawak ng Failure**: Alisin ang pribadong impormasyon sa diagnostics; huminto at makipag-ugnayan sa Azure support para sa paghihigpit sa provisioning sa panig ng serbisyo sa halip na baguhin ang mga identity, region, o API upang laktawan ito

#### Mga Tanong sa Pagtatasa
- Ano ang mga pinakakaraniwang failure sa AZD deployment?
- Paano mo dine-debug ang mga problema sa authentication at pahintulot?
- Anong mga estratehiya sa monitoring ang nakatutulong na maiwasan ang mga problema sa production?
- Paano mo ino-optimize ang performance ng application sa Azure?

---

### Kabanata 8: Mga Production at Enterprise Pattern (Linggo 10-11)
**Tagal**: 2-3 oras | **Antas ng Kahirapan**: ⭐⭐⭐⭐

#### Mga Layunin sa Pagkatuto
- Magpatupad ng mga estratehiya sa deployment na angkop sa enterprise
- Magdisenyo ng mga security pattern at compliance framework
- Magtatag ng monitoring, governance, at pamamahala ng gastos
- Gumawa ng mga scalable na CI/CD pipeline na may AZD integration
- Ilapat ang pinakamahuhusay na kasanayan para sa mga deployment ng container app sa production (seguridad, monitoring, gastos, CI/CD)

#### Mahahalagang Konseptong Dapat Matutunan
- Mga kinakailangan sa seguridad at compliance ng enterprise
- Mga governance framework at pagpapatupad ng patakaran
- Advanced na monitoring at pamamahala ng gastos
- CI/CD integration at mga automated deployment pipeline
- Mga estratehiya ng blue-green at canary deployment para sa mga containerized workload

#### Mga Praktikal na Pagsasanay
1. **Seguridad ng Enterprise**: Magpatupad ng mga komprehensibong security pattern
2. **Governance Framework**: I-set up ang Azure Policy at pamamahala ng resource
3. **Advanced na Monitoring**: Gumawa ng mga dashboard at automated na alerto
4. **CI/CD Integration**: Bumuo ng mga automated deployment pipeline
5. **Mga Production Container Apps**: Ilapat ang seguridad, pagsubaybay, at pag-optimize ng gastos sa [Arkitektura ng Microservices](../../../examples/container-app/microservices) halimbawa

#### Mga Tanong sa Pagtatasa
- Paano mo ipatutupad ang seguridad ng enterprise sa mga deployment ng AZD?
- Anong mga pattern ng pamamahala ang tumitiyak sa pagsunod sa mga pamantayan at pagkontrol sa gastos?
- Paano ka magdidisenyo ng nasusukat na pagsubaybay para sa mga production system?
- Anong mga pattern ng CI/CD ang pinakamahusay gamitin sa mga workflow ng AZD?

#### Mga Layunin sa Pagkatuto
- Unawain ang mga batayan at pangunahing konsepto ng Azure Developer CLI
- Matagumpay na i-install at i-configure ang azd sa iyong development environment
- Kumpletuhin ang iyong unang deployment gamit ang isang umiiral nang template
- Mag-navigate sa istruktura ng proyektong azd at unawain ang mahahalagang bahagi nito

#### Mahahalagang Konseptong Dapat Matutuhan
- Mga template, environment, at serbisyo
- Istruktura ng configuration ng azure.yaml
- Mga pangunahing azd command (init, up, down, deploy)
- Mga prinsipyo ng Infrastructure as Code
- Pagpapatotoo at awtorisasyon sa Azure

#### Mga Pagsasanay

**Pagsasanay 1.1: Pag-install at Pag-setup**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**Pagsasanay 1.2: Unang Deployment**
```text
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
```

**Pagsasanay 1.3: Pagsusuri sa Istruktura ng Proyekto**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Mga Tanong sa Pansariling Pagtatasa
1. Ano ang tatlong pangunahing konsepto ng arkitektura ng azd?
2. Ano ang layunin ng file na azure.yaml?
3. Paano nakatutulong ang mga environment sa pamamahala ng iba't ibang target ng deployment?
4. Anong mga paraan ng pagpapatotoo ang maaaring gamitin sa azd?
5. Ano ang mangyayari kapag pinatakbo mo ang `azd up` sa unang pagkakataon?

---

## Pagsubaybay sa Pag-usad at Balangkas ng Pagtatasa
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**Pagsasanay 2.2: Advanced na Configuration**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**Pagsasanay 2.3: Configuration ng Seguridad**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Mga Tanong sa Pansariling Pagtatasa
1. Paano pinangangasiwaan ng azd ang priyoridad ng mga variable ng environment?
2. Ano ang mga deployment hook at kailan mo dapat gamitin ang mga ito?
3. Paano ka magko-configure ng iba't ibang SKU para sa iba't ibang environment?
4. Ano ang mga implikasyon sa seguridad ng iba't ibang paraan ng pagpapatotoo?
5. Paano mo pamamahalaan ang mga lihim at sensitibong data ng configuration?

### Modyul 3: Deployment at Paglalaan ng Resource (Linggo 4)

#### Mga Layunin sa Pagkatuto
- Maging bihasa sa mga workflow ng deployment at pinakamahuhusay na gawi
- Unawain ang Infrastructure as Code gamit ang mga Bicep template
- Magpatupad ng masalimuot na arkitekturang may maraming serbisyo
- I-optimize ang performance at pagiging maaasahan ng deployment

#### Mahahalagang Konseptong Dapat Matutuhan
- Istruktura at mga module ng Bicep template
- Mga dependency at pagkakasunod-sunod ng resource
- Mga estratehiya sa deployment (blue-green, mga rolling update)
- Mga deployment sa maraming rehiyon
- Mga migration ng database at pamamahala ng data

#### Mga Pagsasanay

**Pagsasanay 3.1: Custom na Infrastructure**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Pagsasanay 3.2: Application na may Maraming Serbisyo**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Pagsasanay 3.3: Integrasyon ng Database**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Mga Tanong sa Pansariling Pagtatasa
1. Ano ang mga bentahe ng paggamit ng Bicep kumpara sa mga ARM template?
2. Paano mo pinangangasiwaan ang mga migration ng database sa mga deployment ng azd?
3. Anong mga estratehiya ang mayroon para sa mga deployment na walang downtime?
4. Paano mo pamamahalaan ang mga dependency sa pagitan ng mga serbisyo?
5. Ano ang mga dapat isaalang-alang sa mga deployment sa maraming rehiyon?

### Modyul 4: Pagpapatunay Bago ang Deployment (Linggo 5)

#### Mga Layunin sa Pagkatuto
- Magpatupad ng komprehensibong pagsusuri bago ang deployment
- Maging bihasa sa pagpaplano ng kapasidad at pagpapatunay ng resource
- Unawain ang pagpili ng SKU at pag-optimize ng gastos
- Bumuo ng mga awtomatikong pipeline ng pagpapatunay

#### Mahahalagang Konseptong Dapat Matutuhan
- Mga quota at limitasyon ng Azure resource
- Pamantayan sa pagpili ng SKU at mga implikasyon sa gastos
- Mga awtomatikong script at tool sa pagpapatunay
- Mga pamamaraan sa pagpaplano ng kapasidad
- Pagsubok at pag-optimize ng performance

#### Mga Pagsasanay

**Pagsasanay 4.1: Pagpaplano ng Kapasidad**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**Pagsasanay 4.2: Pagpapatunay Bago ang Paglunsad**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**Pagsasanay 4.3: Pag-optimize ng SKU**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Mga Tanong sa Pansariling Pagtatasa
1. Anong mga salik ang dapat makaimpluwensiya sa mga pasya sa pagpili ng SKU?
2. Paano mo pinatutunayan ang availability ng Azure resource bago ang deployment?
3. Ano ang mahahalagang bahagi ng sistema ng pagsusuri bago ang paglunsad?
4. Paano mo tinatantiya at kinokontrol ang mga gastos sa deployment?
5. Anong pagsubaybay ang mahalaga sa pagpaplano ng kapasidad?

### Modyul 5: Pag-troubleshoot at Pag-debug (Linggo 6)

#### Mga Layunin sa Pagkatuto
- Maging bihasa sa sistematikong mga pamamaraan ng pag-troubleshoot
- Linangin ang kadalubhasaan sa pag-debug ng masalimuot na isyu sa deployment
- Magpatupad ng komprehensibong pagsubaybay at mga alerto
- Bumuo ng mga pamamaraan sa pagtugon sa insidente at pagbawi

#### Mahahalagang Konseptong Dapat Matutuhan
- Mga karaniwang pattern ng pagkabigo sa deployment
- Mga teknik sa pagsusuri at pag-uugnay ng log
- Pagsubaybay at pag-optimize ng performance
- Pagtukoy at pagtugon sa mga insidente sa seguridad
- Pagbawi sa sakuna at pagpapatuloy ng negosyo

#### Mga Pagsasanay

**Pagsasanay 5.1: Mga Sitwasyon sa Pag-troubleshoot**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Pagsasanay 5.2: Pagpapatupad ng Pagsubaybay**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**Pagsasanay 5.3: Pagtugon sa Insidente**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Mga Tanong sa Pansariling Pagtatasa
1. Ano ang sistematikong paraan ng pag-troubleshoot sa mga deployment ng azd?
2. Paano mo iuugnay ang mga log sa maraming serbisyo at resource?
3. Aling mga sukatan sa pagsubaybay ang pinakamahalaga para maagang matukoy ang mga problema?
4. Paano ka magpapatupad ng epektibong mga pamamaraan sa pagbawi sa sakuna?
5. Ano ang mahahalagang bahagi ng plano sa pagtugon sa insidente?

### Modyul 6: Mga Advanced na Paksa at Pinakamahuhusay na Gawi (Linggo 7-8)

#### Mga Layunin sa Pagkatuto
- Magpatupad ng mga pattern ng deployment na pang-enterprise
- Maging bihasa sa integrasyon ng CI/CD at automation
- Bumuo ng mga custom na template at mag-ambag sa komunidad
- Unawain ang mga advanced na kinakailangan sa seguridad at pagsunod sa mga pamantayan

#### Mahahalagang Konseptong Dapat Matutuhan
- CI/Mga pattern ng integrasyon ng CD pipeline
- Pagbuo at pamamahagi ng mga custom na template
- Pamamahala at pagsunod sa mga pamantayan ng enterprise
- Mga advanced na configuration ng networking at seguridad
- Pag-optimize ng performance at pamamahala ng gastos

#### Mga Pagsasanay

**Pagsasanay 6.1: Integrasyon ng CI/CD**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Pagsasanay 6.2: Pagbuo ng Custom na Template**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Pagsasanay 6.3: Pagpapatupad sa Enterprise**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Mga Tanong sa Pansariling Pagtatasa
1. Paano mo isasama ang azd sa mga kasalukuyang workflow ng CI/CD?
2. Ano ang mahahalagang dapat isaalang-alang sa pagbuo ng custom na template?
3. Paano mo ipatutupad ang pamamahala at pagsunod sa mga pamantayan sa mga deployment ng azd?
4. Ano ang pinakamahuhusay na gawi para sa mga deployment na pang-enterprise?
5. Paano ka epektibong makapag-aambag sa komunidad ng azd?

## Mga Praktikal na Proyekto

### Proyekto 1: Personal na Portfolio Website
**Antas ng Kahirapan**: Baguhan  
**Tagal**: 1-2 linggo

Bumuo at mag-deploy ng personal na portfolio website gamit ang:
- Pagho-host ng static na website sa Azure Storage
- Pag-configure ng custom na domain
- Integrasyon ng CDN para sa pandaigdigang performance
- Awtomatikong pipeline ng deployment

**Mga Ihahatid**:
- Gumaganang website na naka-deploy sa Azure
- Custom na azd template para sa mga deployment ng portfolio
- Dokumentasyon ng proseso ng deployment
- Pagsusuri ng gastos at mga rekomendasyon sa pag-optimize

### Proyekto 2: Application sa Pamamahala ng Gawain
**Antas ng Kahirapan**: Katamtaman  
**Tagal**: 2-3 linggo

Gumawa ng full-stack na application sa pamamahala ng gawain na may:
- React frontend na naka-deploy sa App Service
- Node.js API backend na may pagpapatotoo
- PostgreSQL database na may mga migration
- Pagsubaybay gamit ang Application Insights

**Mga Ihahatid**:
- Kumpletong application na may pagpapatotoo ng user
- Schema ng database at mga script ng migration
- Mga dashboard ng pagsubaybay at panuntunan ng alerto
- Configuration ng deployment para sa maraming environment

### Proyekto 3: Platform ng E-commerce na may Microservices
**Antas ng Kahirapan**: Advanced  
**Tagal**: 4-6 linggo

Magdisenyo at magpatupad ng platform ng e-commerce na nakabatay sa microservices:
- Maraming serbisyo ng API (catalog, orders, payments, users)
- Integrasyon ng message queue sa Service Bus
- Redis cache para sa pag-optimize ng performance
- Komprehensibong pag-log at pagsubaybay

**Halimbawang Sanggunian**: Tingnan ang [Arkitektura ng Microservices](../../../examples/container-app/microservices) para sa halimbawang pangpagkatuto na may dalawang serbisyo at gabay sa deployment. Hiwalay na gawain sa proyekto ang mga queue, persistence, pagpapatotoo, pagproseso ng bayad, at pagpapatibay para sa production.

**Mga Ihahatid**:
- Kumpletong arkitektura ng microservices
- Mga pattern ng komunikasyon sa pagitan ng mga serbisyo
- Pagsubok at pag-optimize ng performance
- Pagpapatupad ng seguridad na handa para sa production

## Pagtatasa at Sertipikasyon

### Mga Pagsusuri sa Kaalaman

Kumpletuhin ang mga pagtatasa pagkatapos ng bawat modyul:

**Pagtatasa sa Modyul 1**: Mga pangunahing konsepto at pag-install
- Mga tanong na maramihang pagpipilian tungkol sa mga pangunahing konsepto
- Mga praktikal na gawain sa pag-install at configuration
- Simpleng pagsasanay sa deployment

**Pagtatasa sa Modyul 2**: Configuration at mga environment
- Mga sitwasyon sa pamamahala ng environment
- Mga pagsasanay sa pag-troubleshoot ng configuration
- Pagpapatupad ng configuration ng seguridad

**Pagtatasa sa Modyul 3**: Deployment at paglalaan ng resource
- Mga hamon sa pagdidisenyo ng infrastructure
- Mga sitwasyon sa deployment ng maraming serbisyo
- Mga pagsasanay sa pag-optimize ng performance

**Pagtatasa sa Modyul 4**: Pagpapatunay bago ang deployment
- Mga case study sa pagpaplano ng kapasidad
- Mga sitwasyon sa pag-optimize ng gastos
- Pagpapatupad ng pipeline ng pagpapatunay

**Pagtatasa sa Modyul 5**: Pag-troubleshoot at pag-debug
- Mga pagsasanay sa pagtukoy ng problema
- Mga gawain sa pagpapatupad ng pagsubaybay
- Mga simulation ng pagtugon sa insidente

**Pagtatasa sa Modyul 6**: Mga advanced na paksa
- CI/Disenyo ng CD pipeline
- Pagbuo ng custom na template
- Mga sitwasyon sa arkitektura ng enterprise

### Panghuling Capstone Project

Magdisenyo at magpatupad ng kumpletong solusyong nagpapakita ng kahusayan sa lahat ng konsepto:

**Mga Kinakailangan**:
- Arkitektura ng application na may maraming tier
- Maraming environment ng deployment
- Komprehensibong pagsubaybay at mga alerto
- Pagpapatupad ng seguridad at pagsunod sa mga pamantayan
- Pag-optimize ng gastos at pagsasaayos ng performance
- Kumpletong dokumentasyon at mga runbook

**Mga Pamantayan sa Pagtatasa**:
- Kalidad ng teknikal na pagpapatupad
- Pagiging kumpleto ng dokumentasyon
- Pagsunod sa seguridad at pinakamahuhusay na gawi
- Pag-optimize ng performance at gastos
- Pagiging epektibo ng pag-troubleshoot at pagsubaybay

## Mga Mapagkukunan sa Pag-aaral at Sanggunian

### Opisyal na Dokumentasyon
- [Dokumentasyon ng Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Dokumentasyon ng Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)

### Mga Mapagkukunan ng Komunidad
- [AZD Template Gallery](https://azure.github.io/awesome-azd/)
- [Azure-Samples GitHub Organization](https://github.com/Azure-Samples)
- [Azure Developer CLI GitHub Repository](https://github.com/Azure/azure-dev)

### Mga Kapaligiran sa Pagsasanay
- [Libreng Account sa Azure](https://azure.microsoft.com/free/)
- [Libreng Antas ng Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Mga Karagdagang Tool
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Azure Tools Extension Pack](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Mga Rekomendasyon sa Iskedyul ng Pag-aaral

### Pag-aaral nang Full-Time (8 linggo)
- **Mga Linggo 1-2**: Mga Modyul 1-2 (Pagsisimula, Configuration)
- **Mga Linggo 3-4**: Mga Modyul 3-4 (Deployment, Bago ang Deployment)
- **Mga Linggo 5-6**: Mga Modyul 5-6 (Pag-troubleshoot, Mga Advanced na Paksa)
- **Mga Linggo 7-8**: Mga Praktikal na Proyekto at Panghuling Pagtatasa

### Pag-aaral nang Part-Time (16 linggo)
- **Mga Linggo 1-4**: Modyul 1 (Pagsisimula)
- **Mga Linggo 5-7**: Modyul 2 (Configuration at mga Environment)
- **Mga Linggo 8-10**: Modyul 3 (Deployment at Paglalaan ng Resource)
- **Mga Linggo 11-12**: Modyul 4 (Pagpapatunay Bago ang Deployment)
- **Mga Linggo 13-14**: Modyul 5 (Pag-troubleshoot at Pag-debug)
- **Mga Linggo 15-16**: Modyul 6 (Mga Advanced na Paksa at Pagtatasa)

---

## Pagsubaybay sa Pag-usad at Balangkas ng Pagtatasa

### Checklist sa Pagkumpleto ng Kabanata

Subaybayan ang iyong pag-usad sa bawat kabanata gamit ang mga nasusukat na resultang ito:

#### 📚 Kabanata 1: Mga Saligan at Mabilisang Pagsisimula
- [ ] **Kumpleto na ang Pag-install**: Naka-install at napatunayan ang AZD sa iyong platform
- [ ] **Unang Deployment**: Matagumpay na na-deploy ang todo-nodejs-mongo template
- [ ] **Pag-setup ng Environment**: Na-configure ang mga unang variable ng environment
- [ ] **Pag-navigate sa mga Resource**: Nasuri ang mga na-deploy na resource sa Azure Portal
- [ ] **Kahusayan sa mga Command**: Komportable sa paggamit ng mga pangunahing AZD command

#### 🤖 Kabanata 2: Pagbuo na AI-First  
- [ ] **Deployment ng AI Template**: Matagumpay na na-deploy ang azure-search-openai-demo
- [ ] **Pagpapatupad ng RAG**: Na-configure ang pag-index at pagkuha ng dokumento
- [ ] **Configuration ng Modelo**: Nag-setup ng maraming AI model para sa magkakaibang layunin
- [ ] **Pagsubaybay sa AI**: Naipatupad ang Application Insights para sa mga AI workload
- [ ] **Pag-optimize ng Performance**: Isinaayos ang performance ng AI application

#### ⚙️ Kabanata 3: Configuration at Pagpapatotoo
- [ ] **Pag-setup ng Maraming Environment**: Na-configure ang mga dev, staging, at prod environment
- [ ] **Pagpapatupad ng Seguridad**: Nag-setup ng pagpapatotoo gamit ang managed identity
- [ ] **Pamamahala ng mga Lihim**: Isinama ang Azure Key Vault para sa sensitibong data
- [ ] **Pamamahala ng Parameter**: Gumawa ng mga configuration na partikular sa bawat environment
- [ ] **Kahusayan sa Pagpapatotoo**: Nagpatupad ng mga pattern para sa ligtas na pag-access

#### 🏗️ Kabanata 4: Infrastructure as Code at Deployment
- [ ] **Paglikha ng Custom na Template**: Bumuo ng template ng application na may maraming serbisyo
- [ ] **Kahusayan sa Bicep**: Gumawa ng mga modular at magagamit-muling bahagi ng infrastructure
- [ ] **Awtomasyon ng Deployment**: Nagpatupad ng mga hook bago/at pagkatapos ng deployment
- [ ] **Pagdidisenyo ng Arkitektura**: Nag-deploy ng masalimuot na arkitektura ng microservices
- [ ] **Pag-optimize ng Template**: In-optimize ang mga template para sa performance at gastos

#### 🎯 Kabanata 5: Mga Solusyon ng Multi-Agent AI
- [ ] **Pagsusuri sa Arkitektura ng Retail**: Natukoy ang mga nawawalang bahagi ng application at naplano ang pagpapatupad at pagpapatunay ng mga ito
- [ ] **Pag-aangkop ng Agent**: Binago ang gawi ng mga Customer at Inventory agent
- [ ] **Pagpapalawak ng Arkitektura**: Nagpatupad ng load balancing at auto-scaling
- [ ] **Pagsubaybay sa Production**: Nag-setup ng komprehensibong pagsubaybay at mga alerto
- [ ] **Pagsasaayos ng Performance**: In-optimize ang performance ng multi-agent system

#### 🔍 Kabanata 6: Pagpapatunay at Pagpaplano Bago ang Deployment
- [ ] **Pagsusuri ng Kapasidad**: Sinuri ang mga kinakailangan sa resource ng mga application
- [ ] **Pag-optimize ng SKU**: Pumili ng mga matipid na tier ng serbisyo
- [ ] **Pag-automate ng Validation**: Nagpatupad ng mga script para sa pagsusuri bago mag-deploy
- [ ] **Pagpaplano ng Gastos**: Gumawa ng mga pagtatantya ng gastos at badyet sa pag-deploy
- [ ] **Pagtatasa ng Panganib**: Tinukoy at binawasan ang mga panganib sa pag-deploy

#### 🚨 Kabanata 7: Pag-troubleshoot at Pagde-debug
- [ ] **Mga Kasanayan sa Diagnostic**: Matagumpay na nag-debug ng mga deployment na sadyang sinira
- [ ] **Pagsusuri ng Log**: Epektibong ginamit ang Azure Monitor at Application Insights
- [ ] **Pag-tune ng Performance**: In-optimize ang mga application na mabagal ang performance
- [ ] **Mga Pamamaraan sa Pagbawi**: Nagpatupad ng backup at disaster recovery
- [ ] **Pag-set up ng Monitoring**: Gumawa ng maagap na monitoring at mga alerto

#### 🏢 Kabanata 8: Mga Pattern para sa Production at Enterprise
- [ ] **Seguridad ng Enterprise**: Nagpatupad ng mga komprehensibong pattern ng seguridad
- [ ] **Framework ng Pamamahala**: Nag-set up ng Azure Policy at pamamahala ng resource
- [ ] **Advanced na Monitoring**: Gumawa ng mga dashboard at automated na alerto
- [ ] **CI/Integrasyon ng CD**: Bumuo ng mga automated na pipeline ng deployment
- [ ] **Pagpapatupad ng Pagsunod**: Natugunan ang mga kinakailangan sa pagsunod ng enterprise

### Timeline ng Pagkatuto at mga Milestone

#### Linggo 1–2: Pagbuo ng mga Pundasyon
- **Milestone**: I-deploy ang unang AI application gamit ang AZD
- **Validation**: Na-access ang gumaganang application sa pamamagitan ng pampublikong URL
- **Mga Kasanayan**: Mga pangunahing workflow ng AZD at integrasyon ng AI service

#### Linggo 3–4: Kahusayan sa Configuration
- **Milestone**: Pag-deploy sa maraming environment gamit ang ligtas na authentication
- **Validation**: Ang parehong application ay na-deploy sa dev/staging/prod
- **Mga Kasanayan**: Pamamahala ng environment at pagpapatupad ng seguridad

#### Linggo 5–6: Kadalubhasaan sa Imprastraktura
- **Milestone**: Custom na template para sa komplikadong application na gumagamit ng maraming service
- **Validation**: Template na maaaring gamitin muli at na-deploy ng isa pang miyembro ng team
- **Mga Kasanayan**: Kahusayan sa Bicep at pag-automate ng imprastraktura

#### Linggo 7–8: Advanced na Pagpapatupad ng AI
- **Milestone**: Production-ready na AI solution na may maraming agent
- **Validation**: System na humahawak ng load sa totoong mundo habang mino-monitor
- **Mga Kasanayan**: Orkestrasyon ng maraming agent at pag-optimize ng performance

#### Linggo 9–10: Kahandaan para sa Production
- **Milestone**: Deployment na pang-enterprise ang kalidad at ganap na sumusunod sa mga kinakailangan
- **Validation**: Pumapasa sa pagsusuri ng seguridad at audit ng pag-optimize ng gastos
- **Mga Kasanayan**: Pamamahala, monitoring, at CI/Integrasyon ng CD

### Pagtatasa at Sertipikasyon

#### Mga Paraan ng Pagpapatunay ng Kaalaman
1. **Mga Praktikal na Deployment**: Mga gumaganang application para sa bawat kabanata
2. **Mga Pagsusuri ng Code**: Pagtatasa sa kalidad ng template at configuration
3. **Paglutas ng Problema**: Mga sitwasyon at solusyon sa pag-troubleshoot
4. **Pagtuturo sa Kapwa**: Ipaliwanag ang mga konsepto sa ibang nag-aaral
5. **Kontribusyon sa Komunidad**: Magbahagi ng mga template o pagpapahusay

#### Mga Kinalabasan ng Propesyonal na Pag-unlad
- **Mga Proyektong Pang-Portfolio**: Mga deployment para sa pagkatuto at pagsasanay sa arkitektura; nangangailangan ng hiwalay na pagpapatupad at pagsusuri ang kahandaan para sa production
- **Mga Kasanayang Teknikal**: Kadalubhasaan sa AZD at pag-deploy ng AI na pamantayan sa industriya
- **Mga Kakayahan sa Paglutas ng Problema**: Sariling pag-troubleshoot at pag-optimize
- **Pagkilala ng Komunidad**: Aktibong pakikilahok sa komunidad ng mga developer ng Azure
- **Pagsulong sa Karera**: Mga kasanayang direktang magagamit sa mga tungkulin sa cloud at AI

#### Mga Sukatan ng Tagumpay
- **Rate ng Tagumpay sa Deployment**: >95% ng mga deployment ay matagumpay
- **Oras ng Pag-troubleshoot**: <30 minuto para sa mga karaniwang isyu
- **Pag-optimize ng Performance**: Mga nasusukat na pagpapahusay sa gastos at performance
- **Pagsusuri ng Seguridad**: Idokumento ang mga kontrol at natitirang kakulangan batay sa mga kinakailangan ng inyong organisasyon; hindi nagpapatunay ng pagsunod ang pagkumpleto ng kurso
- **Paglilipat ng Kaalaman**: Kakayahang magturo sa ibang developer

### Patuloy na Pagkatuto at Pakikilahok sa Komunidad

#### Manatiling Napapanahon
- **Mga Update sa Azure**: Subaybayan ang mga tala ng release ng Azure Developer CLI
- **Mga Kaganapan ng Komunidad**: Makilahok sa mga kaganapan para sa mga developer ng Azure at AI
- **Dokumentasyon**: Mag-ambag sa dokumentasyon at mga halimbawa ng komunidad
- **Feedback Loop**: Magbigay ng feedback tungkol sa nilalaman ng kurso at mga serbisyo ng Azure

#### Pagpapaunlad ng Karera
- **Propesyonal na Network**: Makipag-ugnayan sa mga eksperto sa Azure at AI
- **Mga Pagkakataong Magsalita**: Ibahagi ang mga natutuhan sa mga kumperensya o meetup
- **Kontribusyon sa Open Source**: Mag-ambag sa mga template at tool ng AZD
- **Pagtuturo**: Gabayan ang ibang developer sa kanilang pag-aaral ng AZD

---

**Pag-navigate sa mga Kabanata:**
- **📚 Pangunahing Pahina ng Kurso**: [AZD para sa mga Nagsisimula](../README.md)
- **📖 Simulan ang Pag-aaral**: [Kabanata 1: Mga Pundasyon at Mabilisang Pagsisimula](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Pagsubaybay sa Pag-usad**: Subaybayan ang iyong pag-usad sa komprehensibong sistema ng pagkatuto na may 8 kabanata
- **🤝 Komunidad**: [Azure Discord](https://discord.gg/microsoft-azure) para sa suporta at talakayan

**Pagsubaybay sa Pag-usad ng Pag-aaral**: Gamitin ang organisadong gabay na ito upang maging bihasa sa Azure Developer CLI sa pamamagitan ng sunod-sunod at praktikal na pagkatuto, na may nasusukat na mga resulta at mga benepisyo para sa propesyonal na pag-unlad.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->