# ၆။ အခြေခံအဆောက်အအုံများကို ဖယ်ရှားခြင်း

> [!TIP]
> **ဤမော်ဂျူး၏အဆုံးတွင် သင်လုပ်ဆောင်နိုင်မည့်အရာများ-**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## အပိုလေ့ကျင့်ခန်းများ

ပရောဂျက်ကို မဖယ်ရှားမီ မိနစ်အနည်းငယ်အချိန်ယူပြီး လွတ်လပ်စွာ စူးစမ်းလေ့လာကြည့်ပါ။

> [!NOTE]
> **ဤစူးစမ်းလေ့လာရန် အကြံပြုချက်များကို စမ်းကြည့်ပါ**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## အခြေခံအဆောက်အအုံကို ဖယ်ရှားခြင်း

> [!WARNING]
> **GA hosted-agent လေ့ကျင့်ခန်းကိုလည်း ပြီးမြောက်ခဲ့ပါက**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. အခြေခံအဆောက်အအုံကို ဖယ်ရှားရန် လုပ်ဆောင်ရသည်မှာ လွယ်ကူပါသည်-
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. ရွေးချယ်ထားသော ပတ်ဝန်းကျင်ကို အတည်ပြုပြီး ဖျက်ပစ်မည့် အရင်းအမြစ်များကို ပြန်လည်စစ်ဆေးပါ။ ဤလုပ်ဆောင်မှုသည် Azure အရင်းအမြစ်များကို ဖယ်ရှားပြီး ဒေတာများကို ပျက်စီးစေနိုင်သည်။ ဤသင်ယူမှုလုပ်ငန်းစဉ်အတွက် အတည်ပြုချက်တောင်းခံသည့်အဆင့်ကို မကျော်ပါနှင့်။ ပြီးစီးသည့်အခါ အောက်ပါနှင့်ဆင်တူသော ရလဒ်ကို တွေ့ရပါမည်-
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. ပေါ်တယ်တွင် ဖျက်ပစ်မှုကို အတည်ပြုပြီး deployment ၏ နယ်ပယ်ပြင်ပရှိ အရင်းအမြစ်များကိုလည်း စစ်ဆေးပါ။ ကုန်ကျစရိတ်အစီရင်ခံမှုနှင့် ခွဲတမ်းအပ်ဒိတ်များတွင် နှောင့်နှေးမှုရှိနိုင်သည်။ သင်ကိုယ်တိုင် အတိအလင်း မဖယ်ရှားပါက စက်တွင်းရှိ `.azure` ဖွဲ့စည်းမှုပုံစံသည် ကျန်ရှိနေမည်ဖြစ်သည်။

1. `azd down --purge` သည် ထပ်ဆောင်းအားဖြင့် ပံ့ပိုးပေးထားသော soft-deleted အရင်းအမြစ်များကို အပြီးတိုင်ဖျက်ရန် တောင်းဆိုသည်။ ပြန်လည်ရယူရန် မလိုအပ်ဘဲ ထိန်းသိမ်းမှု/အပြီးတိုင်ဖျက်မှုကို ကာကွယ်သည့် မူဝါဒများကို နားလည်မှသာ ၎င်းကို အသုံးပြုပါ။ ခွဲတမ်းကို ချက်ချင်းပြန်လည်ရရှိမည်ဟု အာမမခံပါ။

1. ရှင်းလင်းပြီးကြောင်း စစ်ဆေးရန်အတွက်သာ ပြန်လည် deploy မလုပ်ပါနှင့်။ နောက်ပိုင်းတွင် ရည်ရွယ်ချက်ရှိရှိ လုပ်ဆောင်သော `azd up` သည် ကျန်ရှိသည့် စက်တွင်းထည့်သွင်းမှုများကို အသုံးပြုပြီး အရင်းအမြစ်များကို ပြန်လည်ဖန်တီးနိုင်သကဲ့သို့ ကုန်ကျစရိတ်များလည်း ထပ်မံကျသင့်မည်ဖြစ်သည်။ မော်ဒယ်အပ်ဒိတ်များတွင် ပုံမှန်အားဖြင့် ဖယ်ရှားခြင်းမဟုတ်ဘဲ ပံ့ပိုးထားသော provisioning ပြောင်းလဲမှုများကို အသုံးပြုသည်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->