# よくある質問 (FAQ)

<strong>章別のヘルプ</strong>
- **📚 コースホーム**: [AZD For Beginners](../README.md)
- **🚆 インストールの問題**: [第1章：インストールとセットアップ](../docs/chapter-01-foundation/installation.md)
- **🤖 AIに関する質問**: [第2章：AIファースト開発](../docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🔧 トラブルシューティング**: [第7章：トラブルシューティングとデバッグ](../docs/chapter-07-troubleshooting/common-issues.md)

## はじめに

この包括的なFAQでは、Azure Developer CLI (azd) とAzureへのデプロイに関するよくある質問に回答します。一般的な問題の迅速な解決策を見つけ、ベストプラクティスを理解し、azdの概念やワークフローに関する疑問を解消できます。

## 学習目標

このFAQを読むことで、次のことができます。
- Azure Developer CLIに関するよくある質問や問題への回答を素早く見つける
- 実践的なQ&A形式で主要な概念と用語を理解する
- 頻繁に発生する問題やエラーのトラブルシューティング方法を確認する
- 最適化に関するよくある質問を通じてベストプラクティスを学ぶ
- 専門的な質問を通じて高度な機能や可能性を知る
- コスト、セキュリティ、デプロイ戦略に関するガイダンスを効率的に参照する

## 学習成果

このFAQを定期的に参照することで、次のことができるようになります。
- 提示された解決策を使って、Azure Developer CLIの一般的な問題を自力で解決する
- デプロイ戦略や構成について、十分な情報に基づいて判断する
- azdと他のAzureツールやサービスとの関係を理解する
- コミュニティの経験や専門家の推奨事項に基づくベストプラクティスを適用する
- 認証、デプロイ、構成の問題を効果的にトラブルシューティングする
- FAQの知見や推奨事項を活用してコストとパフォーマンスを最適化する

## 目次

- [はじめに](#getting-started)
- [認証とアクセス](#authentication--access)
- [テンプレートとプロジェクト](#templates--projects)
- [デプロイとインフラストラクチャ](#deployment--infrastructure)
- [構成と環境](#configuration--environments)
- [トラブルシューティング](#troubleshooting)
- [コストと課金](#cost--billing)
- [ベストプラクティス](#best-practices)
- [高度なトピック](#advanced-topics)

---

## はじめに

### Q: Azure Developer CLIとは (azd)?
**A**: Azure Developer CLI (azd) は、ローカル開発環境からAzureへアプリケーションを移行するまでの時間を短縮する、開発者向けのコマンドラインツールです。テンプレートを通じてベストプラクティスを提供し、デプロイのライフサイクル全体を支援します。

### Q: azdはAzure CLIとどう違いますか？
**A**: 
- **Azure CLI**: Azureリソースを管理するための汎用ツール
- **azd**: アプリケーションのデプロイワークフローに特化した開発者向けツール
- azdには独自の認証およびデプロイワークフローがあり、Azure CLIは別の相補的なツールです
- azdにはテンプレート、環境管理、デプロイの自動化が含まれます

### Q: azdを使うにはAzure CLIのインストールが必要ですか？
**A**: AZDの基本的なワークフローには必要ありません。認証には `azd auth login`を使います。テンプレートのフックや演習で `az` のコマンドを明示的に実行する場合は、Azure CLIを別途インストールしてください。

### Q: azdはどのプログラミング言語をサポートしていますか？
**A**: azdは言語に依存しません。以下に対応しています。
- Node.js/JavaScript/TypeScript
- Python
- .NET/C#
- Java
- Go
- PHP
- 静的Webサイト
- コンテナー化されたアプリケーション

### Q: 既存のプロジェクトでazdを使えますか？
**A**: はい! 次のいずれかの方法があります。
1. 次を使って `azd init` 既存のプロジェクトにazdの構成を追加する
2. 既存のプロジェクトをazdテンプレートの構造に合わせて変更する
3. 既存のアーキテクチャに基づいてカスタムテンプレートを作成する

### Q: Foundry拡張機能の一般提供開始に伴い、何が変わりましたか？
**A**: 次の `microsoft.foundry` バンドルはバージョン1.0に達し、2026年11月5日に一般提供されました。AZD 1.37.0以降では、次を使って `azd ext install microsoft.foundry` agents、connections、inspector、projects、routines、skills、toolboxesの7つのコア拡張機能をインストールします。これは新しいコマンド名前空間ではなく、各コンポーネントは個別にバージョン管理されています。evaluations、datasets、fine-tuning、custom modelsは別途インストールします。バンドルが一般提供されても、オプションのプレビュー機能が一般提供になるわけではありません。

次の [ホスト型エージェントのウォークスルー](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) では、Python 3.13以降と最新のuvを使用します。 `azd ai agent run` はAgent Inspectorをローカルで開きますが、モデルの呼び出しには引き続きAzureが使用され、料金が発生します。コードモードの `azd deploy` は、ローカルでコンテナーをビルドせずに、リモートビルド用のソースをアップロードします。

### Q: 次のコマンドは `azd down` 既存のFoundryプロジェクトからホスト型エージェントを削除しますか？
**A**: ホスト型エージェントのクイックスタートで説明されている既存プロジェクトを再利用する方法では削除しません。プロジェクト、ホスト型エージェント、その他のリソースは残ります。不要なリソースは、共有リソースを削除しないように別途削除してください。環境によって新しいFoundryプロジェクトが作成された場合は、 `azd down` によってそのリソースグループとその中のすべてが削除されます。確定する前に [クリーンアップのガイダンス](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately) と削除確認のメッセージを確認してください。

---

## 認証とアクセス

### Q: azdを使ってAzureで認証するにはどうすればよいですか？
**A**: 次を使うと、 `azd auth login` Azure認証用のブラウザーウィンドウが開きます。CI/CDのシナリオでは、サービスプリンシパルまたはマネージドIDを使用します。

### Q: azdを複数のAzureサブスクリプションで使えますか？
**A**: はい。次を使って `azd env set AZURE_SUBSCRIPTION_ID <subscription-id>` 環境ごとに使用するサブスクリプションを指定します。

### Q: azdでデプロイするにはどのようなアクセス許可が必要ですか？
**A**: 通常、次のものが必要です。
- **Contributor** ロールをリソースグループまたはサブスクリプションに対して付与
- **User Access Administrator** はロールの割り当てが必要なリソースをデプロイする場合に必要
- 必要な具体的なアクセス許可は、テンプレートとデプロイするリソースによって異なります

### Q: azdをCI/CDパイプラインで使えますか？
**A**: もちろんです! azdはCI/CDとの統合を想定して設計されています。認証にはサービスプリンシパルを使用し、構成には環境変数を設定します。

### Q: GitHub Actionsで認証を処理するにはどうすればよいですか？
**A**: ワークロードIDフェデレーション (OIDC)を優先し、次で構成してください。 `azd pipeline config`生成されたワークフローはAZDをインストールし、フェデレーションIDを使ってAZDを直接認証します。次の `azure/login` ステップだけではAZDへのログインは成立しません。既存のジョブ内でのログインステップの例は次のとおりです。
```yaml
permissions:
  contents: read
  id-token: write
steps:
  - uses: actions/checkout@v7
  - uses: Azure/setup-azd@v2
  - run: >-
      azd auth login
      --client-id "${{ vars.AZURE_CLIENT_ID }}"
      --tenant-id "${{ vars.AZURE_TENANT_ID }}"
      --federated-credential-provider github
```

ログイン後、使用するAZD環境、サブスクリプション、場所を構成したうえでプロビジョニングまたはデプロイを行います。IDのフェデレーション資格情報は、ワークフローのリポジトリ/refまたはGitHub環境を信頼する必要があり、そのAzureロールは要求される操作を許可する必要があります。

---

## テンプレートとプロジェクト

### Q: azdテンプレートはどこで見つけられますか？
**A**: 
- 公式およびコミュニティのテンプレート： [Awesome AZD](https://azure.github.io/awesome-azd/)
- コミュニティテンプレート：GitHubで「azd-template」を検索
- 次を使って `azd template list` 利用可能なテンプレートを参照する

### Q: カスタムテンプレートを作成するにはどうすればよいですか？
**A**: 
1. 既存のテンプレート構造を基にする
2. 次を変更し、 `azure.yaml`インフラストラクチャファイルとアプリケーションコードも変更する
3. 次を使って十分にテストする： `azd up`
4. 適切なタグを付けてGitHubに公開する

### Q: テンプレートなしでazdを使えますか？
**A**: はい。次を `azd init` 既存のプロジェクトで使い、必要な構成ファイルを作成します。次のファイルと `azure.yaml` インフラストラクチャファイルは手動で構成する必要があります。

### Q: 公式テンプレートとコミュニティテンプレートの違いは何ですか？
**A**: 
- <strong>公式テンプレート</strong>: Microsoftが保守し、定期的に更新され、包括的なドキュメントが提供されます
- <strong>コミュニティテンプレート</strong>: 開発者が作成し、特定のユースケースに対応している場合があります。品質や保守状況はさまざまです

### Q: プロジェクト内のテンプレートを更新するにはどうすればよいですか？
**A**: テンプレートは自動更新されません。次の方法があります。
1. 元のテンプレートの変更を手動で比較してマージする
2. 次を使い、 `azd init` 更新されたテンプレートで新たに開始する
3. 更新されたテンプレートから特定の改善点を選んで取り込む

---

## デプロイとインフラストラクチャ

### Q: azdではどのAzureサービスをデプロイできますか？
**A**: azdでは、Bicep/ARMテンプレートを通じて、以下を含むあらゆるAzureサービスをデプロイできます。
- App Services、Container Apps、Functions
- データベース (SQL、PostgreSQL、Cosmos DB)
- Storage、Key Vault、Application Insights
- ネットワーク、セキュリティ、監視リソース

### Q: 複数のリージョンにデプロイできますか？
**A**: はい。Bicepテンプレートで複数のリージョンを構成し、環境ごとに場所パラメーターを適切に設定します。

### Q: データベーススキーマの移行はどのように処理しますか？
**A**: 次のファイル内のデプロイフックを使用します。 `azure.yaml`:
```yaml
hooks:
  postdeploy:
    posix:
      run: ./scripts/migrate-database.sh
    windows:
      run: ./scripts/migrate-database.ps1
```

### Q: アプリケーションを除き、インフラストラクチャだけをデプロイできますか？
**A**: はい。次を使うと、 `azd provision` テンプレートで定義されたインフラストラクチャコンポーネントだけをデプロイできます。

### Q: 既存のAzureリソースにデプロイするにはどうすればよいですか？
**A**: テンプレートが対応していれば可能です。Bicepの次の `existing` 宣言またはテンプレートに記載された既存リソース用パラメーターを使って既存リソースを参照し、アプリケーションサービスを目的のターゲットに対応付けます。これによって所有権がインポートされたり、不足しているアクセス許可が自動的に作成されたりすることはありません。デプロイ前にテンプレートを確認してください。

### Q: Bicepの代わりにTerraformを使えますか？
**A**: はい。AZDはBicepに加えてTerraformもサポートしています。Terraformベースのテンプレートを選択するか、次の設定を `infra.provider: terraform` 次のファイル内で構成してください： `azure.yaml`。適切なTerraformファイルと状態/バックエンドの構成も必要です。次の [Terraformワークフロー](https://learn.microsoft.com/azure/developer/azure-developer-cli/use-terraform-for-azd).

---

## 構成と環境

### Q: 異なる環境を管理するにはどうすればよいですか (開発、ステージング、本番)?
**A**: 次を使って個別の環境を作成し、 `azd env new <environment-name>` それぞれに異なる設定を構成します。
```bash
azd env new development
azd env new staging  
azd env new production
```

### Q: 環境構成はどこに保存されますか？
**A**: プロジェクトディレクトリ内の次の `.azure` フォルダーに保存されます。各環境には、構成ファイルを含む専用のフォルダーがあります。

### Q: 環境固有の構成を設定するにはどうすればよいですか？
**A**: 次を使って `azd env set` 環境変数を構成します。
```bash
azd env set AZURE_LOCATION eastus
azd env set DATABASE_TIER Basic
```

### Q: 環境構成をチームメンバー間で共有できますか？
**A**: 次の `.azure` フォルダーには機密情報が含まれるため、バージョン管理にコミットしないでください。代わりに次の方法を使います。
1. 必要な環境変数を文書化する
2. デプロイスクリプトを使って環境をセットアップする
3. 機密性の高い構成にはAzure Key Vaultを使用する

### Q: テンプレートの既定値を上書きするにはどうすればよいですか？
**A**: テンプレートパラメーターに対応する環境変数を設定します。
```bash
azd env set AZURE_LOCATION westus2
azd env set SKU_NAME "B1"
```

テンプレートで使用される変数だけがデプロイに影響します。 `SKU_NAME` 上記はカスタム入力の例であり、AZD共通の設定ではありません。

---

## トラブルシューティング

### Q: なぜ `azd up` が失敗するのですか？
**A**: 一般的な原因：
1. <strong>認証の問題</strong>: 次を実行する： `azd auth login`
2. <strong>アクセス許可の不足</strong>: Azureのロール割り当てを確認する
3. <strong>リソース名の競合</strong>: 競合するリソースとテンプレートの名前付け用入力を確認し、分離が必要な場合は次を使って `azd env new` 別の環境を作成する
4. **クォータ/容量の問題**: リージョンでの利用可能状況を確認する
5. <strong>テンプレートエラー</strong>: Bicepテンプレートを検証する

### Q: デプロイの失敗をデバッグするにはどうすればよいですか？
**A**: 
1. 次を使って `azd deploy --debug` 詳細な出力を表示する
2. Azureポータルでデプロイ履歴を確認する
3. Azureポータルでアクティビティログを確認する
4. 次を使って `azd show` 現在の環境の状態を表示する

### Q: 環境変数が機能しないのはなぜですか？
**A**: 次を確認してください。
1. 変数名がテンプレートパラメーターと完全に一致している
2. 値にスペースが含まれる場合、適切に引用符で囲まれている
3. 環境が選択されている： `azd env select <environment>`
4. 変数が正しい環境に設定されている

### Q: 失敗したデプロイをクリーンアップするにはどうすればよいですか？
**A**: 
```bash
azd down
```
まず、選択した環境と削除確認の内容を確認してください。これによりプロビジョニングされたAzureリソースが削除されますが、ローカルの `.azure` 環境構成は削除されません。 `--purge` はさらに、対応する論理削除済みリソースの完全削除を要求しますが、保持/消去保護によってブロックされる場合があります。これは通常の復旧手順ではありません。

### Q: デプロイ後にアプリケーションにアクセスできないのはなぜですか？
**A**: 次を確認してください。
1. デプロイが正常に完了した
2. アプリケーションが実行されている (Azureポータルでログを確認)
3. ネットワークセキュリティグループがトラフィックを許可している
4. DNS/カスタムドメインが正しく構成されている

---

## コストと課金

### Q: azdによるデプロイにはどのくらいの費用がかかりますか？
**A**: 費用は次の要素によって異なります。
- デプロイされたAzureサービス
- サービスレベル/選択したSKU
- リージョンごとの料金差
- 使用パターン

見積もりには [Azure料金計算ツール](https://azure.microsoft.com/pricing/calculator/) を使用してください。

### Q: azdによるデプロイのコストを抑えるにはどうすればよいですか？
**A**: 
1. 開発環境には下位レベルのSKUを使用する
2. Azureの予算とアラートを設定する
3. 次を使って `azd down` 不要になったリソースを削除する
4. 適切なリージョンを選択する (費用は場所によって異なります)
5. Azure Cost Managementツールを使用する

### Q: azd テンプレートに無料枠のオプションはありますか？
**A**: 一部のサービスには、適用資格、ホスティング プラン、リージョン、サブスクリプションの制限に応じて、無料 SKU または月間付与枠があります。ただし、テンプレート全体が無料になるわけではありません。データベース、検索、ネットワーク、レジストリ、テレメトリ、モデル推論には、それぞれ個別に料金が発生する場合があります。デプロイ前に、[Azure の無料サービス一覧](https://azure.microsoft.com/free/)と各リソースの最新の料金を確認してください。

### Q: デプロイ前にコストを見積もるにはどうすればよいですか？
**A**: 
1. テンプレートの `main.bicep` を確認し、作成されるリソースを把握する
2. Azure 料金計算ツールで具体的な SKU を指定する
3. まず開発環境にデプロイし、実際のコストを監視する
4. Azure Cost Management で詳細なコスト分析を行う

---

## ベスト プラクティス

### Q: azd プロジェクトの構造に関するベスト プラクティスは何ですか？
**A**: 
1. アプリケーション コードとインフラストラクチャを分離する
2. `azure.yaml` で意味のあるサービス名を使用する
3. ビルド スクリプトで適切なエラー処理を実装する
4. 環境ごとに異なる構成を使用する
5. 包括的なドキュメントを用意する

### Q: azd で複数のサービスをどのように整理すればよいですか？
**A**: 推奨される構造を使用してください。
```
├── src/
│   ├── web/          # Frontend service
│   ├── api/          # Backend service  
│   └── worker/       # Background service
├── infra/            # Infrastructure templates
├── azure.yaml        # azd configuration
└── README.md         # Project documentation
```

### Q: `.azure` フォルダーをバージョン管理にコミットすべきですか？
**A**: **いいえ！** `.azure` フォルダーには機密情報が含まれています。`.gitignore` に追加してください。
```gitignore
.azure/
```

### Q: シークレットや機密性の高い構成はどのように扱えばよいですか？
**A**: 
1. シークレットには Azure Key Vault を使用する
2. アプリケーション構成で Key Vault のシークレットを参照する
3. シークレットをバージョン管理にコミットしない
4. サービス間の認証にはマネージド ID を使用する

### Q: azd で CI/CD を行う場合の推奨される方法は何ですか？
**A**: 
1. 各ステージ（dev/staging/prod）に個別の環境を使用する
2. デプロイ前に自動テストを実施する
3. 認証にはサービス プリンシパルを使用する
4. 機密性の高い構成をパイプラインのシークレット/変数に保存する
5. 本番環境へのデプロイに承認ゲートを設ける

---

## 高度なトピック

### Q: azd をカスタム機能で拡張できますか？
**A**: はい、`azure.yaml` のデプロイ フックを使用して拡張できます。
```yaml
hooks:
  predeploy:
    run: ./scripts/custom-setup.sh
  postdeploy:
    run: ./scripts/custom-config.sh
```

### Q: azd を既存の DevOps プロセスに統合するにはどうすればよいですか？
**A**: 
1. 既存のパイプライン スクリプトで azd コマンドを使用する
2. チーム全体で azd テンプレートを標準化する
3. 既存の監視およびアラート機能と統合する
4. パイプラインとの統合に azd の JSON 出力を使用する

### Q: azd を Azure DevOps で使用できますか？
**A**: はい。azd はあらゆる CI/CD システムで動作します。azd コマンドを使用する Azure DevOps パイプラインを作成してください。

### Q: azd への貢献やコミュニティ テンプレートの作成はどのように行いますか？
**A**: 
1. **azd ツール**: [Azure/azure-dev](https://github.com/Azure/azure-dev) に貢献する
2. <strong>テンプレート</strong>: [Awesome AZD ギャラリーへの貢献手順](https://github.com/Azure/awesome-azd#3-contribute-to-gallery)に従う
3. <strong>ドキュメント</strong>: [MicrosoftDocs/azure-dev-docs](https://github.com/MicrosoftDocs/azure-dev-docs) のドキュメントに貢献する

### Q: azd のロードマップを確認するにはどうすればよいですか？
**A**: 予定されている機能や改善については、[公式ロードマップ](https://github.com/Azure/azure-dev/projects)を確認してください。

### Q: 他のデプロイ ツールから azd に移行するにはどうすればよいですか？
**A**: 
1. 現在のデプロイ アーキテクチャを分析する
2. 同等の Bicep テンプレートを作成する
3. `azure.yaml` を現在のサービスに合わせて構成する
4. 開発環境で十分にテストする
5. 環境を段階的に移行する

---

## まだ質問がありますか？

### <strong>まず検索</strong>
- [公式ドキュメント](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)を確認する
- 同様の問題がないか[GitHub のイシュー](https://github.com/Azure/azure-dev/issues)を検索する

### <strong>サポートを受ける</strong>
- [GitHub Discussions](https://github.com/Azure/azure-dev/discussions) - コミュニティ サポート
- [Stack Overflow](https://stackoverflow.com/questions/tagged/azure-developer-cli) - 技術的な質問
- [Azure Discord](https://discord.gg/azure) - コミュニティとのリアルタイム チャット

### <strong>問題を報告</strong>
- [GitHub Issues](https://github.com/Azure/azure-dev/issues/new) - バグ報告や機能リクエスト
- 関連するログ、エラー メッセージ、再現手順を含める

### <strong>詳細情報</strong>
- [Azure Developer CLI ドキュメント](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

---

*技術ガイダンスの確認日: 2026 年 11 月 4 日。クラウドの提供状況と料金は、ご利用のサブスクリプションおよびリージョンで確認してください。*

---

<strong>ナビゲーション</strong>
- <strong>前のレッスン</strong>: [用語集](glossary.md)
- <strong>次のレッスン</strong>: [学習ガイド](study-guide.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->