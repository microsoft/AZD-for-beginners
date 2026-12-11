# 4. テンプレートを構成する

> [!TIP]
> **このモジュールを終えると、次のことができるようになります:**

    - [ ] Explain the purpose and structure of `azure.yaml`
    - [ ] Distinguish application services, infrastructure parameters, and lifecycle hooks
    - [ ] Configure the selected environment using inputs supported by the template
    - [ ] **Lab 4:** Review a configuration change before provisioning it

---

## 1. 実際のテンプレートから始める

初期化したリポジトリで、 [`azure.yaml` 「Get Started with AI Agents」にある](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/azure.yaml) を開きます。上流のテンプレートは、このワークショップとは独立して変更される場合があります。以下の <strong>抜粋</strong> は2026年11月4日時点で確認したもので、ファイル全体の代わりにはなりません。

```yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: azd-get-started-with-ai-agents
metadata:
  template: azd-get-started-with-ai-agents@2.5.0
requiredVersions:
  azd: ">=1.14.0"
services:
  api_and_frontend:
    project: ./src
    language: py
    host: containerapp
    docker:
      image: api_and_frontend
      remoteBuild: true
```

- `name` AZDプロジェクトを識別し、 `metadata.template` テンプレートのバージョンを記録します。
- `requiredVersions.azd` テンプレートが要求する最小バージョンであり、古いCLIを使い続けることを推奨するものではありません。現在サポートされているAZDリリースを使用してください。
- `services` アプリケーションのデプロイ先を定義します。このテンプレートでは、Python APIとフロントエンドを1つのContainer Appsサービスとしてデプロイします。
- `project` を基準とした相対パスで、 `azure.yaml`.
- `remoteBuild` リモートコンテナビルドを要求します。IDには引き続き、必要なAzure権限が必要です。

テンプレートのBicepファイルは、 `infra/`だけでなく、 `services` 一覧だけでもなく、Microsoft Foundry、モデルのデプロイ、ストレージ、オプションのAI Searchなどのリソースを宣言します。

## 2. ライフサイクルフックを理解する

テンプレートの `hooks` セクションと、参照されているスクリプトを確認してからテンプレートを実行してください。確認したバージョンには、次のものが含まれています。

| フック | 目的 | 重要な動作 |
|------|---------|--------------------|
| `preup` | テンプレートの環境入力を検証してから、 `up` ワークフローを実行する | プラットフォーム固有のシェルスクリプトは、失敗するとワークフローを停止する場合がある |
| `postdeploy` | アプリケーションのデプロイ後に、テンプレート固有のセットアップを実行する | とスクリプトの出力を確認してください。デプロイが成功しても、すべてのセットアップタスクが成功したとは限りません `continueOnError` フック |

このバージョンには、以前の <strong>は</strong> フックが `postprovision` / `write_env` 含まれていません。以前のワークショップ資料に記載されているフックです。存在しなくなったスクリプトへのフック参照をコピーしないでください。

フックキーはライフサイクルイベントを選択し、 `posix` と `windows` はプラットフォームごとの実装を選択します。 `shell`, `run`, `interactive`、そして `continueOnError` が実行を制御します。これらはユーザーの権限で実行されるスクリプトなので、アプリケーションコードと同じように確認してください。

ライフサイクル全体については、 [AZDのフックに関するドキュメント](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility) を参照してください。

## 3. 環境入力からインフラストラクチャまでを追う

初期化したサンプルリポジトリで、次のコマンドを実行します。

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

を確認すると、テンプレートが実際に使用する環境変数がわかります。任意の名前を `infra/main.parameters.json` で設定しても、Azureリソースが自動的に変更されるわけではありません。 `azd env set` を指定するだけでは、Azureリソースは自動的に変更されません。

確認したデフォルト値は次のとおりです。

| 入力 | デフォルト値 / の用途 |
|-------|-------------------|
| `AZURE_AI_AGENT_MODEL_NAME` | `gpt-5-mini` |
| `AZURE_AI_AGENT_MODEL_VERSION` | `2025-08-07` |
| `AZURE_AI_AGENT_DEPLOYMENT_SKU` | `GlobalStandard` |
| `AZURE_AI_AGENT_DEPLOYMENT_CAPACITY` | `80`。クォータの単位はモデルとデプロイの種類によって異なります |
| `AZURE_AI_EMBED_MODEL_NAME` | `text-embedding-3-small` |
| `AZURE_AI_EMBED_DIMENSIONS` | `1536` |
| `USE_APPLICATION_INSIGHTS` | `true` |
| `USE_AZURE_AI_SEARCH_SERVICE` | `false` |
| `ENABLE_AZURE_MONITOR_TRACING` | `false` |
| `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` | `false`。データの取り扱いを確認するまでは無効のままにしてください |

これらはサンプル固有の入力であり、AZD全体に適用される設定ではありません。モデル、SKU、容量、場所を選ぶ前に、 [モデルとリージョンのサポートに関するドキュメント](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support) とサブスクリプションのクォータを確認してください。すべての容量単位が毎分1,000トークンを意味するわけではありません。

別のチャットモデルを選択するには、互換性のある **名前、バージョン、形式、SKU、容量をまとめて**, 次に従って更新します。 [サンプルのカスタマイズガイド](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md)。名前だけを変更すると、バージョンやデプロイの種類に互換性がなくなる場合があります。

## 4. 演習：オプションの検索とトレースを有効にする

> [!WARNING]
> **これらの設定を有効にすると、課金対象のリソースが追加される場合があります。**

    Check the planned resources and current Azure prices first. Provisioning preview is not a cost estimator. Enabling search does not create your custom document index or ingest a product catalog automatically.

```bash
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd env set USE_APPLICATION_INSIGHTS true
azd env set ENABLE_AZURE_MONITOR_TRACING true

# Inspect the infrastructure changes and any configured preview hooks
azd provision --preview

# Apply the resource changes and deploy the application
azd up
```

インフラストラクチャの変更にはプロビジョニングが必要です。 `azd deploy` だけではアプリケーションサービスのみがデプロイされます。検索インデックス作成とサポートされている検索拡張オプションについては、 [AI Searchガイド](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md)に従ってください。モニタリングについては、 [可観測性ガイド](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md).

プロンプト/と応答のコンテンツ記録は、必要な同意、アクセス制御、保持ポリシー、機密情報のマスキングがない状態で、実際の顧客データに対して有効にしないでください。

## 5. 既存のリソースとCI/CD

既存のFoundryプロジェクトを再利用するには、サンプルの [既存リソースに関する手順](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md#use-existing-resources)に従ってください。 `AZURE_EXISTING_AIPROJECT_RESOURCE_ID` を設定するとデプロイ経路が変わります。この場合、テンプレートはApplication InsightsやAI Searchを作成しません。依存関係、ロールの割り当て、モデルのデプロイを明示的に確認してください。

の `pipeline.variables` セクションは、生成されるパイプラインに渡す値を制御するものであり、シークレットの保管場所ではなく、Azureリソースも作成しません。アプリではマネージドIDを、CI/CDではOIDCを優先してください。AZDの環境ファイルは平文なので、コミットしないでください。

AZDでは、信頼できるローカルで用意したdotenvファイルをインポートできます。

```bash
azd env set --file .env
```

インポートする前にそのファイルを確認してください。また、シークレットを含む環境ファイルを共有ターミナルやCIログに出力しないでください。

## 6. 理解度を確認する

- どの `azure.yaml` サービスがアプリケーションをデプロイしますか？
- 変更した各値は、どのインフラストラクチャパラメーターに反映されますか？
- どの変更に、デプロイだけでなくプロビジョニングが必要ですか？
- 選択したリージョンとサブスクリプションは、そのモデルとクォータに対応していますか？
- すべてのセットアップフックは成功しましたか。また、デプロイされたアプリケーションの動作を確認できますか？

次は [テンプレートのカスタマイズ](5-Customize-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->