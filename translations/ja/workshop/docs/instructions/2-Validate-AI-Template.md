# 2. テンプレートを検証する

> ソースのガイダンスは、2026年11月4日時点の AZD 1.37.2 および現在のサンプルと照合して確認しました。スクリーンショットは参考例です。ポータルの操作手順、テンプレートの既定値、サービスの提供状況は変更される場合があります。このレビューでは、Azure へのライブデプロイは実施していません。

> [!TIP]
> **このモジュールを終えるまでに、次のことができるようになります:**

    - [ ] Identify the sample's prerequisites and intended resources
    - [ ] Deploy the selected template into an intentional environment
    - [ ] Verify the application and agent behavior separately from deployment success
    - [ ] **Lab 2:** Record evidence of a working baseline, or an actionable deployment blocker

---

## 1. 前提条件を確認する

この [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) は、テンプレートの構成、インフラストラクチャ、コードを使用してアプリケーションのデプロイを管理します。インストール済みのバージョンを確認してください:

```bash
azd version
```

必要に応じて、 [現在のインストール/更新手順](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd) を使用してください。確認したサンプルでは AZD のバージョンとして `>=1.14.0`が宣言されていますが、現在サポートされているリリースを推奨します。オプションの AI 拡張機能には個別のバージョン要件があります。このサンプルの通常の `azd up` ワークフローでは agents 拡張機能は必要ありません。

プロビジョニングの前に、サンプルの [Azure アカウントの設定](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/azure_account_setup.md) と [デプロイガイド](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deployment.md)を読みます。サブスクリプション、アクセス許可、モデルの利用可否、リージョンのクォータ、想定される料金を確認してください。Azure 無料アカウントでも、必要なすべてのサービスを利用できるとは限らず、すべての利用が無料になるわけではありません。

## 2. 選択したサンプルを開く

モジュール 1 で初期化した [AI エージェントを使い始める](https://github.com/Azure-Samples/get-started-with-ai-agents) リポジトリを使用します。まだ初期化していない場合は、次のいずれかを選んでください:

- サンプル用の [Codespace を開く](https://github.com/codespaces/new/Azure-Samples/get-started-with-ai-agents).
- サンプルを複製し、ローカルの/dev-container のセットアップに従う。
- 空の <strong>ディレクトリで</strong>, 次を実行する:

```bash
azd init --template Azure-Samples/get-started-with-ai-agents .
```

既存のプロジェクトに別のテンプレートを初期化しないでください。以降のコマンドは、 `azure.yaml`を含むサンプルのルートから実行し、コースリポジトリのルートからは実行しないでください。

このサンプルでは、Container Apps 上でエージェントを利用したチャットアプリケーションをホストし、関連する Foundry リソースをプロビジョニングします。古いスクリーンショットを正確なリソース一覧と見なさず、現在のアーキテクチャとオプションのサービスを確認してください。

![アーキテクチャの参考例](../../../../../translated_images/ja/architecture.8cec470ec15c65c7.webp)

## 3. 意図を持ってデプロイする

```bash
azd auth login
azd up
```

各プロンプトを確認してください:

1. 一意の AZD 環境名を選びます。
2. 最初に提示されたサブスクリプションをそのまま選ぶのではなく、意図したサブスクリプションを選びます。
3. 必要なモデルの/バージョン/SKU とクォータに対応するリージョンを選びます。
4. プロビジョニング、デプロイ、デプロイ後のフックの出力を確認します。

確認した既定値には `gpt-5-mini`、バージョン `2025-08-07`、および `GlobalStandard`が含まれます。初期化したテンプレートと [サポートされているモデルと/リージョンの組み合わせを](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support)確認してください。どのリージョンでも確実に利用できるとは限りません。

デプロイにかかる時間は状況によって異なります。プロビジョニングに失敗した場合は、エラーを保存し、再試行する前に原因を修正してください。一般的なトラブルシューティングとして、デプロイを削除したり、リソースを完全にパージしたりしないでください。

## 4. アプリケーションを検証する

```bash
azd show
```

のエンドポイントを開くか、デプロイのリソース グループで Container App を見つけて `api_and_frontend`、またはデプロイのリソース グループで Container App を見つけて [Azure portal](https://portal.azure.com/)で確認します。サンプルのアクセス/に認証が必要な場合は、認証手順に従ってください。スモークテストを通すために認証を無効にしないでください。

![アプリケーション画面の参考例](../../../../../translated_images/ja/03-test-application.471910da12c3038e.webp)

いくつかの [サンプル質問を](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/sample_questions.md):

- 一般的な事実に関する質問。
- 回答がサンプルにアップロードされたドキュメントに含まれているはずの質問。
- それらのドキュメントからは回答できない質問。

UI が読み込まれること、API が応答すること、想定したデータが検索に使われること、引用がソースの内容と一致すること、回答できない質問が適切に扱われることを確認してください。 `azd up` というメッセージが表示されただけでは、これらの結果を確認したことにはなりません。

## 5. デプロイしたエージェントを調べる

プロジェクトを [Foundry ポータル](https://ai.azure.com/)で開きます。確認したポータルの手順では、 <strong>ビルド</strong>, 、次に <strong>エージェント</strong>, を選択し、サンプルによって作成されたエージェントを見つけます。ナビゲーションの表示名は変更される場合があります。

次の内容を記録します:

- エージェント名とバージョン。
- 構成済みのモデル デプロイ。
- 実際に設定されている指示と有効なツール。
- 接続されているファイルまたは検索インデックス、およびセットアップが正常に完了したかどうか。

確認したサンプルでは、評価テストに `agent_name:agent_version` 形式のエージェント識別子を使用します。古いスクリーンショットにあるクラシック エージェントの/スレッド識別子を、新しい API ワークフローにコピーしないでください。

アップロードされたドキュメントと `src/files/` を、初期化したリビジョン内で比較してください。以前のスクリーンショットには 32 個のファイルが表示されていましたが、この数が現在の既定値であるとは限りません。サンプルの顧客/製品に関する回答は、実際の合成ソースデータと照合してください。また、この演習に実際の顧客データをアップロードしないでください。

## 6. プレイグラウンドと比較する

Foundry で選択したエージェントのプレイグラウンドを開き、同じ検索質問をします。構成済みのエージェントのバージョン、ツール、引用、回答の品質を、デプロイ済みアプリケーションと比較してください。

応答は確率的なものであり、一語一句一致することが基準ではありません。結果に大きな差がある場合は、アプリとプレイグラウンドが同じプロジェクト、エージェントの/バージョン、ナレッジソースを参照しているか確認してください。

## 7. オブザーバビリティの前提条件を確認する

サンプルの [オブザーバビリティ ガイド](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md) を、トレース、評価、レッドチームのセットアップに関する正しい情報源として参照してください。

確認したインフラストラクチャの既定値では Application Insights は有効ですが、 <strong>クライアント側のトレースは無効です</strong> (`ENABLE_AZURE_MONITOR_TRACING=false`)。監視リソースを作成しただけでは、アプリケーションがトレースをエクスポートしていることの証明にはなりません。モジュール 5 では、トレースを有効にしてテストリクエストを生成します。

Container App のアプリケーションログを使って、起動時の/API エラーを調査します。Foundry では、エージェントで利用可能なトレースと監視のビューを確認します。評価エントリには、関連する構成、サポートされている評価器、/リージョン、実際のリクエストが必要です。すべての実行で自動的に表示されるとは限りません。

プライバシー、保持期間、アクセス、編集の要件を確認するまでは、プロンプトと/応答内容のキャプチャは無効のままにしてください。

## 8. 環境値を理解する

AZD は選択した環境を次の場所に保存します: `.azure/<environment-name>/`。永続的な入力値とデプロイ出力は、次のコマンドで確認できます:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

`azd env get-values` はすべての値を一覧表示するため、機密性の高い構成が含まれる場合があります。その出力を公開の課題やログに貼り付けないでください。

AZD はコマンドの実行時に選択した環境を使用し、/フックも実行します。一方、プロセス環境変数もコマンドやテンプレートに影響する場合があります。これは値を親シェルや、個別に起動したすべての Python プロセスに <strong>自動的に</strong> エクスポートするわけではありません。サンプルの [ローカル開発手順](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/local_development.md).

に従ってください。テンプレートの既定値は `infra/main.parameters.json` 明示的なローカル値として表示されずに適用される場合があります。テンプレートが使用しない限り、任意の変数を設定してもインフラストラクチャは変わりません。

たとえば、確認したモデルの既定値を明示的に選択するには、次のようにします:

```bash
azd env set AZURE_AI_AGENT_MODEL_NAME gpt-5-mini
azd env set AZURE_AI_AGENT_MODEL_VERSION 2025-08-07
azd env set AZURE_AI_AGENT_DEPLOYMENT_SKU GlobalStandard
azd provision --preview
azd up
```

互換性、容量、可用性、予定されている変更を先に確認してください。インフラストラクチャの更新にはプロビジョニングが必要です。 `azd deploy` だけでは不十分です。サポートされているモデルの変更であれば、通常、アプリケーション全体を削除する必要はありません。

`azd env refresh` は、アクセス可能な環境のデプロイ出力を取得します。カスタム入力値すべてを再構築したり、シークレットを同期したり、構成管理を置き換えたりするものではありません。

## 9. ベースラインを記録する

- [ ] 環境、サブスクリプション、リージョン、モデルが正しいことを確認した。
- [ ] プロビジョニング、デプロイ、必要なセットアップフックが、未解決のエラーなく完了した。
- [ ] アプリケーションへのアクセス、チャット、検索、引用を確認した。
- [ ] エージェントの/バージョンとナレッジソースを特定した。
- [ ] オブザーバビリティの前提条件と、未解決の問題を記録した。

次に進む: [テンプレートを解体する](3-Deconstruct-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->