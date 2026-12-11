# 3. একটি টেমপ্লেট বিশ্লেষণ করুন

> [!TIP]
> **এই মডিউল শেষে আপনি যা করতে পারবেন:**

    - [ ] Use GitHub Copilot and optional MCP tools for Azure documentation and read-only exploration
    - [ ] Identify the template's application, infrastructure, configuration, and test entry points
    - [ ] Verify generated explanations against actual repository files
    - [ ] **Lab 3:** Trace one request and one configuration input through the project

---

## 1. GitHub Copilot সক্রিয় করুন

VS Code-এ চালু করা AI নমুনাটি খুলুন এবং [GitHub Copilot](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) সক্রিয় করুন। যোগ্য প্ল্যান আছে এমন একটি অ্যাকাউন্ট দিয়ে সাইন ইন করুন; ব্যবহারের সীমা ভিন্ন হতে পারে। পরিবর্তনের অনুমতি দেওয়ার আগে Copilot-কে রিপোজিটরিটি ব্যাখ্যা করতে বলুন।

### ঐচ্ছিক MCP সার্ভার

এই পরিষেবাগুলো অতিরিক্ত টুল দিতে পারে:

- [Azure MCP Server](https://learn.microsoft.com/azure/developer/azure-mcp-server/overview)
- [Microsoft Learn MCP Server](https://learn.microsoft.com/training/support/mcp)

VS Code-এ [MCP কনফিগারেশন নির্দেশিকা](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) পর্যালোচনা করুন এবং প্রয়োজন হলে `.vscode/mcp.json` তৈরি করুন:

```json
{
  "servers": {
    "Azure MCP Server": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@azure/mcp@latest", "server", "start"]
    },
    "microsoft.docs.mcp": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

`npx` কমান্ডের জন্য সমর্থিত Node.js/npm ইনস্টলেশন প্রয়োজন এবং এটি এক্সিকিউটেবল কোড ডাউনলোড করে। প্যাকেজটি পর্যালোচনা করুন এবং পুনরুৎপাদনযোগ্য টিম সেটআপের জন্য অনুমোদিত সংস্করণ নির্দিষ্ট করুন। VS Code-এর MCP নিয়ন্ত্রণ ব্যবহার করে সার্ভারগুলো চালু করুন এবং উপলভ্য টুলগুলো পরীক্ষা করুন; সংস্করণভেদে নাম পরিবর্তিত হতে পারে।

**প্রমাণীকরণ আলাদা।** AZD-এর জন্য `azd auth login` ব্যবহার করুন। Azure MCP-এর টুলগুলোর জন্য এর নথিভুক্ত প্রমাণীকরণ প্রক্রিয়া অনুসরণ করুন; শুধু AZD-তে লগইন করলে MCP সেশন প্রতিষ্ঠিত হয় না। কোনো অনুশীলন বা হুক Azure CLI চালু করলে আলাদাভাবে `az login` ব্যবহার করুন।

শুধু-পঠন প্রম্পট দিয়ে চেষ্টা করুন:

1. “Azure Developer CLI কনফিগারেশন সংক্রান্ত নথি খুঁজতে Microsoft Learn MCP ব্যবহার করুন।”
2. “এই রিপোজিটরির `azure.yaml` ব্যাখ্যা করুন; প্রতিটি হুক বাস্তবায়নকারী ফাইলগুলোর উল্লেখ করুন।”
3. “উপলভ্য Azure MCP টুল ব্যবহার করে, কোনো কিছু পরিবর্তন না করে আমার ডেপ্লয় করা রিসোর্সগুলোর তালিকা দিন।”

নির্বাচিত টেন্যান্ট/সাবস্ক্রিপশন এবং প্রস্তাবিত প্রতিটি টুল কল যাচাই করুন। আর্কিটেকচার অনুসন্ধানের জন্যই শুধু রিসোর্স তৈরি, মুছে ফেলা বা অ্যাক্সেস পরিবর্তনের অনুমোদন দেবেন না।

## 2. আর্কিটেকচার বুঝুন

এই নমুনাটি Azure Container Apps-এ একটি Python FastAPI ব্যাকএন্ড এবং একটি React/TypeScript ফ্রন্টএন্ড হোস্ট করে। ব্যাকএন্ডটি Microsoft Foundry প্রজেক্টের একটি এজেন্টের সঙ্গে যোগাযোগ করে। রিট্রিভাল ও অবজারভেবিলিটি নির্ভর করে সক্রিয় টেমপ্লেট বৈশিষ্ট্য এবং সফল সেটআপের ওপর; অ্যাপ্লিকেশন ডেপ্লয় হয়েছে বলেই এগুলো নিশ্চিত নয়।

![উদাহরণমূলক আর্কিটেকচার](../../../../../translated_images/bn/architecture.8cec470ec15c65c7.webp)

এই ডায়াগ্রামটি [বর্তমান আপস্ট্রিম ডেপ্লয়মেন্ট নির্দেশিকা](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deployment.md) এবং আপনার প্রকৃত রিসোর্সগুলোর সঙ্গে তুলনা করুন। কনফিগার করা মডেল ডেপ্লয়মেন্ট, এজেন্ট টুল, ম্যানেজড আইডেন্টিটি, রোল অ্যাসাইনমেন্ট এবং ঐচ্ছিক AI Search/Application Insights রিসোর্সগুলো যাচাই করুন।

**অনুশীলন:** Copilot-কে ফাইল ও ফাংশনের উল্লেখসহ ফ্রন্টএন্ড থেকে API হয়ে Foundry পর্যন্ত একটি চ্যাট অনুরোধ অনুসরণ করতে বলুন। উল্লেখ করা ফাইলগুলো খুলে ব্যাখ্যাটি যাচাই করুন। শুধু ডায়াগ্রাম দেখে বাস্তবায়িত প্রমাণীকরণ, রাউটিং বা অনুমোদন সম্পর্কে সিদ্ধান্তে পৌঁছাবেন না।

## 3. রিপোজিটরির কাঠামো

নির্বাচিত নিম্নলিখিত পাথগুলো ৪ নভেম্বর, ২০২৬ তারিখে নমুনাটির সঙ্গে মিলিয়ে যাচাই করা হয়েছে। আপনার চালু করা রিভিশনই তথ্যের চূড়ান্ত উৎস:

```text
get-started-with-ai-agents/
  azure.yaml
  docker-compose.yaml
  requirements-dev.txt
  .devcontainer/
  infra/
    main.bicep
    main.parameters.json
    api.bicep
    core/
  src/
    Dockerfile
    pyproject.toml
    requirements.txt
    api/
      main.py
      routes.py
      search_index_manager.py
    frontend/
      package.json
      src/
    files/
  scripts/
    validate_env_vars.sh
    validate_env_vars.ps1
    postdeploy.sh
    postdeploy.ps1
  tests/
    test_evaluation.py
    test_red_teaming.py
  docs/
    deployment.md
    deploy_customization.md
    ai_search.md
    observability.md
    local_development.md
    troubleshooting.md
```

### অবকাঠামো ও কনফিগারেশন

`infra/main.bicep` রিসোর্সগুলো সমন্বয় করে; `main.parameters.json` টেমপ্লেট ইনপুটগুলোকে AZD পরিবেশের মানের সঙ্গে যুক্ত করে। `azure.yaml` অ্যাপ্লিকেশন সার্ভিস এবং জীবনচক্রের হুকগুলো বেছে নেয়। আসলে কী পরিবর্তিত হয় তা জানতে `USE_AZURE_AI_SEARCH_SERVICE`-এর মতো একটি ইনপুট এই ফাইলগুলোর মধ্যে অনুসরণ করুন।

### অ্যাপ্লিকেশন ও পরিচয়

`src/api/` এবং `src/frontend/` একসঙ্গে পড়ুন। এজেন্টটি কোথায় তৈরি বা পুনরুদ্ধার করা হয়, নির্দেশনা/টুলগুলো কোথায় কনফিগার করা হয় এবং প্রতিটি Azure কল কোন পরিচয় ব্যবহার করে তা শনাক্ত করুন। `src/files/`-এর অধীনে নমুনা ফাইলগুলো প্রদর্শনীমূলক ডেটা, প্রোডাকশন ক্যাটালগ বা অনুমোদন মডেল নয়।

### পরীক্ষা ও অবজারভেবিলিটি

বর্তমান মূল্যায়ন এবং রেড-টিমিংয়ের এন্ট্রি পয়েন্টগুলো `tests/`-এর অধীনে রয়েছে; পুরোনো `evals/` এবং `airedteaming/` ডিরেক্টরির উল্লেখ এই নমুনার জন্য অপ্রচলিত। ক্লাউড পরীক্ষা চালানোর আগে পূর্বশর্ত ও খরচ জানতে `docs/observability.md` পড়ুন। এই Python পরীক্ষাগুলো ঐচ্ছিক `azure.ai.evaluations` AZD এক্সটেনশন থেকে আলাদা।

## 4. আপনার অনুসন্ধান যাচাই করুন

- একটি নমুনা প্রশ্নের জন্য API রুট, এজেন্টের সঙ্গে মিথস্ক্রিয়া এবং রিট্রিভাল কোড শনাক্ত করুন।
- কোন পরিচয় Foundry অ্যাক্সেস করে এবং কোন কনফিগারেশন তার এন্ডপয়েন্ট বেছে নেয় তা ব্যাখ্যা করুন।
- প্রকৃত প্রি-আপ এবং পোস্ট-ডেপ্লয় স্ক্রিপ্টগুলো ও সেগুলোর ত্রুটি-পরিচালনার আচরণ খুঁজে বের করুন।
- আপনার ডেপ্লয়মেন্টে অনুপস্থিত যেকোনো নির্ভরতা বা ঐচ্ছিক বৈশিষ্ট্যের তালিকা করুন।

[একটি টেমপ্লেট কনফিগার করুন](4-Configure-AI-Template.md)-এ এগিয়ে যান।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->