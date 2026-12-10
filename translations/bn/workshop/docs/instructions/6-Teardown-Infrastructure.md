# 6. অবকাঠামো ভেঙে ফেলা

> [!TIP]
> **এই মডিউলের শেষে আপনি যা করতে পারবেন:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## বোনাস অনুশীলন

প্রকল্পটি ভেঙে ফেলার আগে, খোলামেলা অনুসন্ধানের জন্য কয়েক মিনিট সময় নিন।

> [!NOTE]
> **এই অনুসন্ধানমূলক প্রশ্নগুলো চেষ্টা করুন**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## অবকাঠামোর সংস্থান বাতিল করুন

> [!WARNING]
> **আপনি GA হোস্টেড-এজেন্ট অনুশীলনটিও সম্পন্ন করে থাকলে**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. অবকাঠামো ভেঙে ফেলা যতটা সহজ:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. নির্বাচিত পরিবেশ নিশ্চিত করুন এবং মুছে ফেলার জন্য নির্ধারিত রিসোর্সগুলো পর্যালোচনা করুন। এতে Azure রিসোর্স মুছে যায় এবং ডেটা ধ্বংস হতে পারে। এই শেখার কর্মপ্রবাহের জন্য নিশ্চিতকরণ বার্তাটি চালু রাখুন। কাজ সম্পন্ন হলে আপনি এরকম আউটপুট দেখতে পাবেন:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. পোর্টালে মুছে ফেলা যাচাই করুন এবং ডিপ্লয়মেন্টের আওতার বাইরের রিসোর্সগুলো পরীক্ষা করুন। খরচের প্রতিবেদন ও কোটা হালনাগাদে বিলম্ব হতে পারে। আপনি স্পষ্টভাবে সরিয়ে না ফেললে স্থানীয় `.azure` কনফিগারেশন থেকে যায়।

1. `azd down --purge` সমর্থিত সফট-ডিলিট করা রিসোর্সগুলো স্থায়ীভাবে মুছে ফেলার অনুরোধও জানায়। পুনরুদ্ধারের প্রয়োজন না থাকলে এবং ধারণকাল/পার্জ-সুরক্ষা নীতিগুলো বুঝে থাকলেই এটি ব্যবহার করুন। এটি অবিলম্বে কোটা ছেড়ে দেওয়ার নিশ্চয়তা দেয় না।

1. পরিষ্কার করা হয়েছে কি না যাচাই করার জন্য পুনরায় ডিপ্লয় করবেন না। পরে ইচ্ছাকৃতভাবে `azd up` চালালে অবশিষ্ট স্থানীয় ইনপুট ব্যবহার করে রিসোর্সগুলো আবার তৈরি হতে পারে এবং পুনরায় চার্জ লাগবে। মডেল হালনাগাদে সাধারণত টিয়ারডাউনের বদলে সমর্থিত প্রভিশনিং পরিবর্তন ব্যবহার করা হয়।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->