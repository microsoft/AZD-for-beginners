# 5. I-customize ang Template

[!TIP]
> **SA PAGTATAPOS NG MODULE NA ITO, MAGAGAWA MO NANG:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Magtakda ng baseline

Gamitin ang inisyal na [Magsimula sa AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) repository mula sa mga naunang module. Itala ang rebisyon ng template, bersyon ng AZD, napiling environment, deployment ng modelo, at mga gumaganang halimbawang tanong bago baguhin ang anuman.

Nagpapatupad ang sample ng chat application na pinapagana ng agent. Ito ay **hindi** nagiging retail system na may dalawang agent sa pamamagitan lamang ng pagtatakda ng mga environment variable o pag-save ng karagdagang instruction file. Nangangailangan ng application code ang mga karagdagang agent, tool handler, routing, authorization, at access sa data.

Suriin sa Foundry ang mga instruction at tool ng kasalukuyang naka-deploy na agent. Subukan ang isang tanong na masasagot batay sa mga katotohanan, isang tanong na nangangailangan ng retrieval, at isang tanong na hindi masasagot ng sample data. Tiyakin ang mga citation gamit ang mismong mga source document sa halip na ipagpalagay na tama ang isang mahusay pakinggang sagot.

## 5.2 I-customize ang retrieval ng kaalaman

Sinusuportahan ng template ang retrieval na nakabatay sa file at opsyonal na integrasyon sa Azure AI Search. Sundin ang [kasalukuyang gabay sa AI Search](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) para sa pag-index at pag-configure ng tool.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

Isang bahagi lang ng retrieval ang pagpapagana sa serbisyo. Bago i-upload ang sarili mong data:

1. Tiyaking may pahintulot kang gamitin ang mga dokumento at alisin ang sensitibong impormasyon.
2. Pumili ng embedding model na sinusuportahan sa iyong rehiyon at itakda ang katugmang bersyon, uri ng deployment, at mga dimensyon ng vector.
3. Gumawa ng/at lagyan ng laman ang index gamit ang prosesong nakadokumento para sa sample.
4. I-configure ang retrieval tool ng agent para gamitin ang index na iyon.
5. Subukan ang retrieval, mga citation, authorization, at gawi kapag walang umiiral na nauugnay na dokumento.

Huwag lumipat mula sa `text-embedding-3-small` patungo sa ibang embedding model nang hindi sinusuri ang mga dimensyon at muling binubuo/o muling ini-index ang mga vector kung kinakailangan. Ang pangalang gaya ng `retail-products` ay hindi isang naipatupad na catalog o patakaran sa access control.

## 5.3 Pagsubaybay at monitoring

Sundin ang [gabay sa observability ng sample](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Tiyaking umiiral na ang kinakailangang resource ng Application Insights at connection; kung babaguhin ang mga setting ng imprastraktura, gamitin ang `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Magpadala ng pansubok na request, pagkatapos ay suriin ang mga application log ng Container App at ang tracing view ng agent sa Foundry. Tingnan ang latency, mga tawag sa tool, mga error, at ugnayan ng request at trace. Huwag ipagpalagay na nakakonekta ang telemetry dahil lang nagtagumpay ang deployment.

Panatilihing `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` naka-disable maliban kung tahasan mong nasuri ang pahintulot, redaction, retention, at mga kontrol sa access. Maaaring maglaman ang mga trace ng sensitibong argumento ng tool o nilalaman ng dokumento kahit mukhang walang panganib ang karaniwang application log.

## 5.4 Pagsusuri ng agent

Ang entry point para sa pagsusuri ng sample ay ngayon ang [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), hindi isang `evals/` directory. Mula sa root ng sample, gumamit ng Python environment na nakatutugon sa mga kinakailangang nakadokumento para rito:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Bago patakbuhin, kumpletuhin ang [mga kinakailangan para sa pagsusuri](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). Kinukuha ng mga test ang configuration mula sa napiling `.azure/<environment>/.env`; tiyaking ang nilalayong environment ang napili. Kabilang sa mahahalagang input ang:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, gamit ang format na kinakailangan ng kasalukuyang sample (ginagamit ng sinuring bersyon ang `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, na ginagamit bilang deployment ng modelo ng tagahatol

Suriin ang mga test para maunawaan ang piniling evaluator, mga threshold, kinakailangang role, at gastos ng modelo. Hindi awtomatikong nangangahulugang pumasa sa pamantayan ng kalidad ang matagumpay na pagtakbo; suriin ang mga score, nabigong/at nag-error na kaso, pati ang naka-link na mga resulta sa Foundry.

### Hiwalay na extension ng AZD evaluations

Ang Python test sa itaas ay isang **workflow na partikular sa sample**. Ang opsyonal na `azure.ai.evaluations` extension ay ibang workflow na may sarili nitong `evals/azure.eval.yaml` configuration. Hiwalay itong ini-install at hindi kasama sa karaniwang available na `microsoft.foundry` bundle na 1.0:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

Para sa kumpletong pag-setup ng extension, tingnan ang [mga workflow para sa pagsusuri at migration](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). Mula sa agents extension beta.22, huwag gamitin ang inalis nang `azd ai agent eval` mga command. Hindi ginagawang iba ang mga Python test ng sample o awtomatikong gumagawa ng configuration para sa pagsusuri ang pag-install ng evaluations extension.

Para sa hiwalay na **pagsasanay sa GA hosted-agent**, gumamit ng walang laman na folder sa labas ng sample ng workshop na ito at sundin ang [gabay ng Foundry mula local tungong cloud](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Nangangailangan ito ng AZD 1.37.0 o mas bago, ng `microsoft.foundry` bundle, Python 3.13 o mas bago, at kasalukuyang uv. Susuriin mo ang `azure.yaml`, susubukan ito nang lokal gamit ang Agent Inspector, magde-deploy ng source para sa malayuang build sa Foundry, at bubuo ng/susuriin ang dataset at rubric bago i-configure ang `azd ai eval init --name quality`. Huwag palitan ang mga test ng sample na ito o ipagpalagay na binabago ng pag-install ng bundle ang hosting model nito.

## 5.5 AI red teaming at tuloy-tuloy na pagsusuri

Nagbibigay ang kasalukuyang sample ng [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Kumpletuhin ang mga kinakailangan nito at suriin ang nilalayong target at mga gastos bago ito patakbuhin:

```bash
pytest tests/test_red_teaming.py -s
```

Gumamit ng awtorisadong test deployment at synthetic data. Suriin ang mga nabuong pag-atake at resulta; hindi nito pinatutunayang ligtas o sumusunod sa mga regulasyon ang application.

Inilalarawan din ng [gabay sa observability](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) ang tuloy-tuloy na pagsusuring kino-configure sa pagsisimula ng container. Sinusuri nito ang mga totoong interaksiyon ng user, hindi ang nabuong trapiko ng test, at nag-iiba-iba ayon sa rehiyon ang suporta sa evaluator. Kung walang interaksiyon, walang entry ng pagsusuri. Tiyakin ang naka-install na bersyon ng sample at configuration ng evaluator sa halip na ipagpalagay na pare-pareho ang mga default sa lahat ng deployment.

Hiwalay sa pagsusuri ang authentication. Sundin ang dokumentadong identity/at pag-setup ng access para sa sample. Walang dokumentadong “basic auth fallback” na maaasahan para protektahan ang pampublikong endpoint.

## 5.6 Pagsasanay sa pagdidisenyo: pag-customize para sa retail

> [!WARNING]
> **Pagsasanay sa pagdidisenyo ito, hindi isang kumpletong deployment**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Sumulat ng maikling plano na tumatalakay sa:

| Bahagi | Desisyon at ebidensiyang kokolektahin |
|------|----------------------------------|
| Mga responsibilidad ng agent | Magsimula sa isang agent, o bigyang-katwiran ang magkahiwalay na Shopper at Loyalty agent at ang lohika ng routing |
| Data | Tukuyin ang synthetic catalog/at dataset ng rewards, pati kung sino ang may-ari ng mga update |
| Mga tool | Unahing magpatupad ng mga read-only handler; tukuyin ang authorization at validation para sa anumang pagsusulat |
| Mga modelo | Pumili ng available na bersyon ng/modelo/at mga kombinasyon ng SKU, at tiyakin ang quota; iwasang maglaan ng mga modelong hindi ginagamit |
| Retrieval | Tukuyin ang pag-index, mga dimensyon ng embedding, mga citation, at mga kontrol sa access sa antas ng dokumento |
| Pagsusuri | Magdagdag ng mga kasong sumasaklaw sa inaasahang sagot, mga tanong na hindi suportado, paggamit ng tool, at kaligtasan, kalakip ang mga tahasang threshold |
| Mga operasyon | Tukuyin ang telemetry, latency,/error budget, limitasyon sa gastos, at kung sino ang responsable sa paglilinis |

Ang pag-save sa `custom-agents/shopper-agent-instructions.md` ay hindi nagiging sanhi para i-load ito ng sample. Hanapin ang application code na gumagawa ng/at nag-a-update sa agent, ikonekta roon ang mga nasuring instruction mo, at tiyakin ang bersyon ng agent na nabuo bago sumubok. Hindi makapagbibigay ng access ang mga instruction sa data o mga tool na hindi mo ipinatupad.

Maglapat ng tig-isang pagbabago, muling i-deploy ang mga apektadong component, at patakbuhin muli ang mga tanong at pagsusuri sa baseline. Panatilihin ang gumaganang rebisyon para maikumpara. Para sa inspirasyon sa arkitektura, tingnan ang [blueprint para sa retail](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), na hindi rin isang kumpletong retail application.

> [!NOTE]
> **SA PAGTATAPOS NG LAB NA ITO, DAPAT AY MAYROON KA NANG**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Magpatuloy sa [Pag-aalis ng imprastraktura](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->