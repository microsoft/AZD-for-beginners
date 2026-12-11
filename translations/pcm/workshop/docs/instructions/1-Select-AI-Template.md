# 1. Pick One Template

> [!TIP]
> **By di time you finish dis module, you go fit:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. Example of Building

To build one modern AI application wey ready for enterprise _from di beginning_ fit look like big work. E be small like say you dey build your new house by yourself, brick by brick. Yes, e fit happen! But e no be di best way to get di result wey you want! 

Instead, many times we start with one existing _design plan_, then work with architect to change am make e meet wetin we need. Na exactly so we suppose do when we dey build intelligent applications. First, find one good design architecture wey fit your problem area. Then work with solution architect to customize and develop solution for your own situation.

But where we fit find these design plans? And how we go find architect wey go teach us how to customize and deploy these plans by ourselves? For dis workshop, we go answer those questions by introducing you to three technologies:

1. [Azure Developer CLI](https://aka.ms/azd) - na open-source tool wey dey make di developer journey faster, from local development (build) reach cloud deployment (ship).
1. [Microsoft Foundry Templates](https://ai.azure.com/templates) - na standard open-source repositories wey get sample code, infrastructure and configuration files to deploy AI solution architecture.
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) - na coding agent wey use knowledge about Azure, wey fit guide us to find our way around di codebase and make changes with natural language.

With these tools, we fit now _find_ di right template, _deploy_ am to confirm say e dey work, and _customize_ am to fit our own situations. Make we enter and learn how these things dey work.


---

## 2. Azure Developer CLI

Di [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (wey dem dey call `azd`) na open-source commandline tool wey fit speed up your journey from code to cloud with some developer-friendly commands wey dey work the same way for different IDE (development) and CI/CD (devops) environments.

When you use `azd`, your deployment journey fit be as simple as dis:

- `azd init` - E start new AI project from existing AZD template.
- `azd up` - E set up infrastructure and deploy your application with one step.
- `azd monitor` - E give you real-time monitoring and diagnostics for your deployed application.
- `azd pipeline config` - Set up CI/CD pipelines to automate deployment to Azure.

**🎯 | PRACTICE**: <br/> Explore di `azd` commandline tool for di workshop environment wey you dey use now. E fit be GitHub Codespaces, a dev container, or local clone wey get di things wey you need installed. Start by typing dis command to see wetin di tool fit do:

```bash title="" linenums="0"
azd help
```

![Flow](../../../../../translated_images/pcm/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. Di AZD Template

For `azd` make dis happen, e need to know di infrastructure to set up, di configuration settings to apply, and di application to deploy. Na here [AZD templates](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) come in. 

AZD templates na open-source repositories wey combine sample code with infrastructure and configuration files wey you need to deploy di solution architecture.
When you use _Infrastructure-as-Code_ (IaC) approach, dem let you manage template resource definitions and configuration settings with version control (just like di app source code) - so users of dat project fit follow workflows wey dey reusable and consistent.

When you dey create or reuse AZD template for _your_ situation, think about these questions:

1. Wetin you dey build? → Template dey wey get starter code for dat situation?
1. How dem design your solution? → Template dey wey get di resources wey you need?
1. How dem dey deploy your solution? → Think about `azd deploy` pre-/and post-processing hooks!
1. How you fit make am better? → Think about monitoring and automation pipelines wey dey built in!

**🎯 | PRACTICE**: <br/> 
Visit di [Awesome AZD](https://azure.github.io/awesome-azd/) gallery and use di filters to explore di 250+ templates wey dey available now. See if you fit find one wey match _your_ situation requirements.

![Code](../../../../../translated_images/pcm/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. AI App Templates

For applications wey AI dey power, Microsoft dey provide special templates wey get **Microsoft Foundry** and **Foundry Agents**. These templates dey make your journey faster to build intelligent applications wey ready for production.

### Microsoft Foundry & Foundry Agents Templates

Choose one template below to deploy. You fit find each template for [Awesome AZD](https://azure.github.io/awesome-azd/) and start am with one command.

| Template | Description | Deploy Command |
|----------|-------------|----------------|
| **[AI Chat with RAG](https://github.com/Azure-Samples/azure-search-openai-demo)** | Chat application wey use search results as source | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Chat application wey agents dey power; we dey use am throughout dis workshop | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Get Started with AI Chat](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Starter AI chat application | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

These na other options: start **one** template inside its own empty directory. Di last `.` selects dat directory; if you leave am out, current AZD versions go create subdirectory wey get di template name. Initialization go download one project; `azd up` go do di deployment wey you go pay for after you check wetin you need, resources, region support, and quota.

### Quick Start

1. **Browse templates**: Visit [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) and use di filters for `AI`, `Agents`, or `Microsoft Foundry`
2. **Choose your template**: Pick one wey match wetin you wan use am for
3. **Start**: Run di `azd init` command for di template wey you choose
4. **Deploy**: Run `azd up` to set up and deploy

**🎯 | PRACTICE**: <br/>
Choose one of di templates above based on your situation:

- **If you dey continue dis workshop?** → Choose **Get Started with AI Agents**
- **If you dey build chat wey use search results as source?** → Explore **AI Chat with RAG** separately
- **If you need another architecture?** → Search di gallery and check di real repository, implementation status, and wetin you need first

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Explore More Templates**
> Di [Awesome AZD Gallery](https://azure.github.io/awesome-azd/) get 250+ templates. Use di filters to find templates wey match your exact needs for language, framework, and Azure services.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->