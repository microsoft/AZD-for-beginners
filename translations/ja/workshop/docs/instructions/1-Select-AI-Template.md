# 1. テンプレートを選択する

> [!TIP]
> **このモジュールの終わりまでに、次のことができるようになります:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. 建築にたとえると

最新のエンタープライズ対応AIアプリケーションを構築すること _ゼロから_ は大変な作業です。新しい家を自分ひとりで、レンガを一つずつ積み上げて建てるようなものです。もちろん、実現はできます! しかし、望む最終結果を得るための最も効果的な方法ではありません! 

その代わりに、既存の _設計図_, を使い、建築家と協力して自分たちの要件に合わせてカスタマイズすることがよくあります。インテリジェントなアプリケーションを構築する際も、まさにこの方法を取ります。まず、解決したい問題に合った優れた設計アーキテクチャを見つけます。次に、ソリューションアーキテクトと協力して、特定のシナリオに合わせてソリューションをカスタマイズし、開発します。

では、こうした設計図はどこで見つけられるでしょうか。また、設計図を自分たちでカスタマイズしてデプロイする方法を教えてくれるアーキテクトは、どうすれば見つかるでしょうか。このワークショップでは、次の3つのテクノロジーを紹介しながら、これらの疑問にお答えします。

1. [Azure Developer CLI](https://aka.ms/azd) —ローカルでの開発から (ビルド) クラウドへのデプロイまでの開発者のプロセスを加速するオープンソースツール (リリース).
1. [Microsoft Foundry Templates](https://ai.azure.com/templates) AIソリューションアーキテクチャのデプロイに必要なサンプルコード、インフラストラクチャ、構成ファイルを含む、標準化されたオープンソースリポジトリ。
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) Azureに関する知識を基盤とするコーディングエージェント。自然言語を使って、コードベースの把握や変更を支援します。

これらのツールを使えば、 _見つけた_ 適切なテンプレートを _デプロイして_ 動作することを確認し、 _カスタマイズして_ 特定のシナリオに合わせることができます。それでは、これらの仕組みを詳しく見ていきましょう。


---

## 2. Azure Developer CLI

この [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (（別名 `azd`) は、IDE、 (開発) やCI/CD (DevOps) 環境を問わず一貫して使える、開発者に使いやすい一連のコマンドで、コードからクラウドまでのプロセスを加速できるオープンソースのコマンドラインツールです。

これを使えば `azd`、デプロイのプロセスは次のように簡単になります。

- `azd init` 既存のAZDテンプレートから新しいAIプロジェクトを初期化します。
- `azd up` インフラストラクチャをプロビジョニングし、アプリケーションを一度の操作でデプロイします。
- `azd monitor` デプロイしたアプリケーションの監視と診断をリアルタイムで行います。
- `azd pipeline config` CI/CDパイプラインを設定し、Azureへのデプロイを自動化します。

**🎯 | 演習**: <br/> 現在のワークショップ環境で `azd` コマンドラインツールを試してみましょう。環境としては、GitHub Codespaces、開発コンテナー、または前提条件をインストール済みのローカルクローンを使用できます。まず、次のコマンドを入力して、このツールでできることを確認してください。

```bash title="" linenums="0"
azd help
```

![フロー](../../../../../translated_images/ja/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. AZDテンプレート

これを `azd` 実現するには、プロビジョニングするインフラストラクチャ、適用する構成設定、デプロイするアプリケーションを知る必要があります。そこで [AZDテンプレート](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) の出番です。 

AZDテンプレートは、ソリューションアーキテクチャのデプロイに必要なサンプルコード、インフラストラクチャ、構成ファイルをまとめたオープンソースリポジトリです。
テンプレートでは、 _Infrastructure-as-Code_ (（IaC）) のアプローチを採用することで、テンプレートのリソース定義や構成設定を、 (アプリケーションのソースコードと同じように) バージョン管理できます。これにより、プロジェクトの利用者間で再利用可能かつ一貫性のあるワークフローを実現できます。

独自のシナリオ向けにAZDテンプレートを作成または再利用する際は、 _自分の_ 状況に応じて、次の点を検討してください。

1. 何を構築しますか？→そのシナリオ向けのスターターコードを含むテンプレートはありますか？
1. ソリューションのアーキテクチャはどうなっていますか？→必要なリソースを含むテンプレートはありますか？
1. ソリューションをどのようにデプロイしますか？→ `azd deploy` 前処理や/後処理のフックを検討しましょう!
1. さらに最適化するには？→組み込みの監視機能や自動化パイプラインを検討しましょう!

**🎯 | 演習**: <br/> 
「 [Awesome AZD](https://azure.github.io/awesome-azd/) ギャラリーにアクセスし、フィルターを使って現在利用可能な250以上のテンプレートを調べましょう。 _自分の_ シナリオ要件に合うものを見つけられるか確認してください。

![コード](../../../../../translated_images/ja/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. AIアプリのテンプレート

AIを活用したアプリケーション向けに、Microsoftは **Microsoft Foundry** と **Foundry Agents**. を備えた専用テンプレートを提供しています。これらのテンプレートを使えば、インテリジェントで本番環境に対応したアプリケーションをすばやく構築できます。

### Microsoft FoundryとFoundry Agentsのテンプレート

以下からテンプレートを選んでデプロイしてください。各テンプレートは [Awesome AZD](https://azure.github.io/awesome-azd/) で利用でき、1つのコマンドで初期化できます。

| テンプレート | 説明 | デプロイコマンド |
|----------|-------------|----------------|
| **[RAGを使ったAIチャット](https://github.com/Azure-Samples/azure-search-openai-demo)** | 検索結果に基づくチャットアプリケーション | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[AIエージェントを始める](https://github.com/Azure-Samples/get-started-with-ai-agents)** | エージェントを活用したチャットアプリケーション。このワークショップで使用します | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[AIチャットを始める](https://github.com/Azure-Samples/get-started-with-ai-chat)** | スターター向けAIチャットアプリケーション | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

これらは選択肢です。それぞれ **1つの** テンプレートを、独立した空のディレクトリに初期化してください。末尾の `.` はそのディレクトリを指定します。省略すると、現在のAZDバージョンではテンプレート名のサブディレクトリが作成されます。初期化するとプロジェクトがダウンロードされます。 `azd up` は、前提条件、リソース、リージョンのサポート、クォータを確認した後に実行される、課金対象のデプロイです。

### クイックスタート

1. <strong>テンプレートを探す</strong>: アクセスして、 [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) で絞り込む `AI`, `Agents`または `Microsoft Foundry`
2. <strong>テンプレートを選ぶ</strong>: ユースケースに合うものを選びます
3. <strong>初期化する</strong>: 選択したテンプレートの `azd init` コマンドを実行します
4. <strong>デプロイする</strong>: を実行して `azd up` プロビジョニングとデプロイを行います

**🎯 | 演習**: <br/>
シナリオに基づいて、上記のテンプレートから1つ選んでください。

- **このワークショップを続ける場合?** → **Get Started with AI Agents**
- **検索結果に基づくチャットを構築する場合?** → **AI Chat with RAG** を別途確認してください
- **別のアーキテクチャが必要な場合?** →ギャラリーを検索し、実際のリポジトリ、実装状況、前提条件を確認してください

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> <strong>ほかのテンプレートを探す</strong>
> 「 [Awesome AZD Gallery](https://azure.github.io/awesome-azd/) には250以上のテンプレートがあります。フィルターを使って、言語、フレームワーク、Azureサービスなど、特定の要件に合うテンプレートを見つけてください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->