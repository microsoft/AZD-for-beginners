# 小売マルチエージェント基盤のスキャフォールド

**高度なアーキテクチャ例 — 動作するマルチエージェントアプリケーションではありません.**

[コースホーム](../../README.md) ·
[第5章](../../docs/chapter-05-multi-agent/README.md) ·
[アーキテクチャ設計図](../retail-scenario.md)

## このデプロイで作成されるもの

このディレクトリには、ARM テンプレート、パラメーター、Bash デプロイスクリプトが含まれています。
ここには **ありません `azure.yaml` 小売アプリケーションのソースコードは**.

| リソース | プロビジョニング後の実際の状態 |
|---|---|
| プライマリ Azure OpenAI アカウント | `chat` を使用したデプロイ `gpt-6.1-sol` バージョン `2026-09-29`, `GlobalStandard` |
| セカンダリ OpenAI アカウント (省略可能) | `inventory` デプロイ、モデル `gpt-5.4-mini` バージョン `2026-03-17`, `GlobalStandard` |
| 埋め込みアカウント (省略可能) | `embedding` デプロイ、 `text-embedding-3-small` バージョン `1`, `GlobalStandard`。インデックス作成パイプラインはありません |
| 評価用 OpenAI アカウント | `grader` デプロイ、モデル `gpt-6.1-sol` バージョン `2026-09-29`, `GlobalStandard`。評価機能はありません |
| AI Search | 空のサービス。インデックスもドキュメントもありません |
| ストレージ | 空の `documents` および `uploads` BLOB コンテナー |
| Cosmos DB | サーバーレスアカウント、 `chathistory` データベース、 `conversations` でパーティション分割されたコンテナー `/userId`、アイテムの TTL は30日 |
| Container Apps | ルーターとフロントエンドはいずれも `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` ポート80で実行 |
| Key Vault (省略可能) | 空の RBAC 対応ボールト。 <strong>シークレットもロール割り当てもありません</strong> |
| Application Insights / Log Analytics (省略可能) | リソースと環境のログ収集。カスタムアプリの計装、アラート、ダッシュボードはありません |
| Document Intelligence | S0 アカウント。ドキュメント処理ワークフローはありません |

従来の Bing Search v7 は2025年8月11日に廃止されており、 <strong>プロビジョニングされません</strong>.
代替の Web グラウンディング統合は実装されていません。

**含まれていないもの:** 顧客/在庫エージェント、ルーター `/chat` API、フロントエンドのチャット UI、
検索スキーマまたは取り込みスクリプト、Azure Container Registry、プライベート エンドポイント、
マネージド ID、RBAC 割り当て、自動フェールオーバー、Front Door、レッドチーム
スキャナー、評価 CLI、認証、または CI/CD。

ARM の成功メッセージで確認できるのは、リソースのプロビジョニングだけです。
アプリケーションの機能、セキュリティ、可用性、本番環境への対応を保証するものではありません。

## 前提条件とコスト

- Bash (Git Bash/Windows 上の WSL) および
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, として利用可能 `python3`読み取り専用のモデル ライフサイクル/SKU/クォータ
  の事前確認に使用します。Python 標準ライブラリのみを使用します。
- 一覧にあるすべてのリソースを作成する権限を持つサブスクリプション。
- 各モデルの **各バージョン/の/SKU が選択した各リージョンで利用可能か** 、および
  サブスクリプションのクォータを確認してください。既定値は例であり、利用を保証するものではありません。
  こちらを参照してください： [モデルの利用可能性](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- テスト後に削除できる専用のリソース グループを選択してください。

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

既定の場所：プライマリ `eastus2`、セカンダリ `westus3`、埋め込み `francecentral`;
評価用アカウントは、指定がない限りプライマリ リージョンを既定値とします。 `graderLocation` が指定されている場合。
`--no-multi-region` セカンダリ アカウントと埋め込みアカウントは省略されますが、
評価用アカウントは省略されません。

Search は空の状態でも、プロビジョニング中は課金されます。Container Apps の最小レプリカ数、
ストレージの冗長性、Cosmos DB の要求/ストレージ、モデル トークン、Document Intelligence の
呼び出し、ログ取り込み/ストレージにより、追加料金が発生する場合があります。 **固定または検証済みの
月額合計はありません**. 正確な SKU を見積もるには、
[Azure 料金計算ツール](https://azure.microsoft.com/pricing/calculator/) を使用し、
デプロイ前に予算を設定してください。

### デプロイ モード

これらの設定はリソース サイズを示すものであり、 **本番環境や SLA の認定ではありません**:

| モード | チャット / mini / 埋め込み / 評価用容量ユニット | ルーターのレプリカ数 | フロントエンドのレプリカ数 | Search レベル | ストレージ |
|---|---|---|---|---|---|
| 最小 | 10 / 10 / 20 / 5 | 0–3 | 1–2 | basic、レプリカ1個 | Standard_LRS |
| 標準 | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standard、レプリカ1個 | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2、レプリカ2個 | Standard_GRS |

モデル容量ユニットはモデルの/SKU 固有です。汎用的な TPM
保証として合算しないでください。Premium でも Container Apps のゾーン冗長性は有効になりません。有効化には
追加のネットワーク設計が必要です。Basic Search は、
サービス制限の範囲内でベクトル検索をサポートします。ベクトルと本質的に互換性がないわけではありません。

`GlobalStandard` 処理はアカウントのリージョン内に限定されません。
データ所在地の要件がある場合は、サポート対象のリージョン/データゾーン SKU を選択し、
使用前にデプロイと対応する事前確認の両方を更新してください。

## 🚀 クイック デプロイ

まず `azuredeploy.json` と `azuredeploy.parameters.json` を確認してください。以下のコマンドは
課金対象の Azure リソースを **作成するものであり、**; オフラインでの確認ではありません。

リポジトリのルートから実行します。

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

スクリプトは自身のディレクトリを基準とするパスを使用し、ログイン状態、/ツール、/引数を確認し、
リージョンの一般提供対象として一覧にないモデルを拒否し、/SKU を確認し、
利用可能なクォータに対するモデル容量の合計を確認して、存在しない場合はリソース グループを作成し、
デプロイを検証してプロビジョニングを行い、
シークレットを含まない出力を表示します。 `jq`も、データの投入も、シークレットの取得も、
デプロイ後のアプリケーション設定も、必要ではなく実行もされません。

を使用して `--subscription "$SUBSCRIPTION_ID"` Azure CLI の共有既定値を変更せずにサブスクリプションを指定できます。読み取り専用のモデル確認には、
を実行します。オフラインの回帰テストは
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
で実行します。
`python3 -m unittest discover -s . -p "test_*.py"`.

スクリプトの既定のコマンドライン値は、対応するパラメーター ファイルの値を上書きします。
セカンダリなどの設定を変更するには、パラメーター ファイルを編集してください。/および第3の
リージョン。任意のパラメーター上書きが必要な場合は、CLI から直接デプロイしてください。

```bash
az group create --name retail-learning-rg --location eastus2
az deployment group create \
  --resource-group retail-learning-rg \
  --name retail-learning \
  --template-file azuredeploy.json \
  --parameters azuredeploy.parameters.json \
  --parameters projectName=retail environmentName=dev \
    deploymentMode=minimal enableMultiRegion=false
```

プロビジョニングには15～45分以上かかることがあり、リージョンのクォータや
モデルのライフサイクル制限により失敗する場合があります。むやみに再試行せず、まず失敗した操作を確認してください。

## 構成オプション

| パラメーター | テンプレートの既定値 | 意味 |
|---|---|---|
| `projectName` | 必須 (`retail` パラメーター ファイル内) | 小文字3～10文字/数字 |
| `location` | リソース グループの場所 | プライマリ リージョン (`eastus2` パラメーター ファイル内) |
| `secondaryLocation` | `westus3` | Mini モデル アカウントのリージョン |
| `tertiaryLocation` | `francecentral` | 埋め込みアカウントのリージョン |
| `graderLocation` | プライマリ リージョン | 独立した評価用アカウントのリージョン |
| `environmentName` | `dev` | `dev`, `staging`、または `prod`。名前のみで、セキュリティ強化の切り替えではありません |
| `deploymentMode` | `standard` | SKU/容量の選択 |
| `enableMultiRegion` | `true` | セカンダリ アカウントと埋め込みアカウントを追加 |
| `enableMonitoring` | `true` | Insights を追加/ワークスペースと環境のログ収集 |
| `enableSecurity` | `true` | 空の RBAC 対応ボールトのみを作成 |

誤解を招く `openAiApiVersion` パラメーターは削除されました。データプレーン API バージョンは、
ARM リソースのバージョンやモデルのバージョンを制御しません。モデル名と/バージョンの組み合わせは
に記載されています。 `variables.modelDeployments`デプロイ SKU と併せて確認してください。

## プロビジョニングの確認

スクリプトの出力にあるデプロイ名を使用するか、 `az deployment group list`.
上記の直接デプロイの場合は、

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

想定値：デプロイ状態は `Succeeded`です。失敗した場合は、操作エラーの
詳細を調べてください。リソース一覧の出力だけでは、プロビジョニング状態を確実に確認できません。

プレースホルダーの <strong>ルート</strong>, をテストしてください。存在しないエージェント エンドポイントではありません。

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

想定値：HTTP 200 の Hello World ページ。 <strong>チャット応答ではありません</strong>. HTTP エラーは
検証の成功とはみなされません。

4つすべてのモデル デプロイをテストするには、 <strong>合成入力のみを使用する</strong> (課金対象の),
パスワードレスのスモーク チェッカーを使用します。サインイン済みの ID には、
次のような推論 **Cognitive Services OpenAI User**, ロールを新しいアカウントまたは
専用グループにスコープ設定して割り当てる必要があります。管理プレーンの権限だけでは、モデルの
推論は許可されません。テンプレートはこのロールを割り当てません。

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

リージョンをまたぐ **デプロイ後、このサンプル ディレクトリから実行してください。** 単一リージョンのクイック スタートでは、在庫と埋め込みが意図的に省略されるため、
4つのデプロイすべてを対象とするこの確認には合格できません。次を設定してください。
と `SUBSCRIPTION_ID` は、 `RG` 安全に扱ってください。
値やデプロイ出力をコミットしないでください。

想定結果：完了したチャット、/在庫、/および正のトークン使用量を伴う評価チェックと、
有限かつゼロではない、次元数1,536の埋め込みベクトルが2つ。 在庫チェックでは架空の商品を使用し、
SKU を検証します。チェッカーは有効期間の短い Entra
トークンをメモリ内で使用し、API キーを取得せず、リダイレクトを拒否し、
エンドポイント、リソース識別子、モデル テキスト、埋め込み値を出力しません。

応答リクエストでは `store: false`が設定されます。これは Azure の該当する
サービスのログ記録や不正使用監視ポリシーを無効にするものではありません。合成テスト
リクエストは Azure に送信され、 `GlobalStandard` 処理がアカウントのリージョン外で行われる場合があります。
推論トークンは出力上限に含まれます。不完全な応答は
HTTP のみのテストが成功したことにはならず、チェック失敗です。これらはデプロイのスモーク テストであり、
エージェント、在庫統合、検索パイプラインが実装されている証拠でも、
リージョン間のフェールオーバーの証拠でもありません。

## 🔧 デプロイ後：次のステップ

これは完成した演習ではなく、 <strong>開発バックログ</strong>, です。

1. 認証済みの顧客向け/在庫エージェントとルーターの契約を実装する。
2. フロントエンドを実装し、その構成を検証する。
3. 次元/プロファイルが
   埋め込みモデルと一致する検索インデックスを作成してデータを投入し、ドキュメントの失敗と更新を処理する。
4. レジストリを作成し、イメージのプルに使用する ID の/アクセス許可を設定する。
5. 実際のイメージをビルドしてプッシュする。テスト前に Container App のイングレス ポートとプローブを
   そのイメージに合わせる。このプレースホルダーでのポート80はダミー用です。
6. シークレットまたはマネージド ID と、スコープを限定したデータプレーン ロールを構成する。
   架空のシークレット名を参照しないでください。このテンプレートはアプリケーション シークレットを作成しません。
7. アプリケーションを計装し、アラートを構成し、障害/復旧をテストして、
   代表的な正解データと人によるレビューで結果を評価する。

設計上の境界については、 [アーキテクチャ設計図](../retail-scenario.md) を参照してください。

## トラブルシューティングとセキュリティ上の境界

- **モデルを利用できない:** モデルの/バージョン、/SKU、リージョンをまとめて更新してください。スクリプトは
  ライフサイクル、SKU、またはクォータを確認できない場合、リソース作成前に停止します。
  直接の `az deployment` コマンドでは、スクリプトのモデル事前確認が省略されます。
- **Search のリージョン容量不足は、:** `InsufficientResourcesAvailable` ARM 検証に成功した
  後でも発生する可能性があります。失敗したデプロイ操作を確認してください。モデルの
  クォータ確認では Search の容量は予約されません。承認済みのサポート対象リージョンを使用するか、
  容量が変化した後にのみ再試行し、部分的に作成されたテスト リソースを削除してください。
- **監視は無効です:** 環境ログの送信先は `none`であり、
  無効な空の Log Analytics 構成ではありません。
- **プレースホルダーのみです:** `/chat`評価やファイル取り込みは実装されていません。
- **ネットワークと/ID：:** パブリック エンドポイントとローカル認証が有効になっています。
  Key Vault の RBAC を有効にしただけでは、ロール割り当ても ID も作成されません。
- **本番環境では、:** 認証、スコープを限定した ID、シークレット管理、
  適切なプライベート ネットワーク、可用性設計、運用テストを追加してください。
  複数リージョンのモデル アカウントだけでは、フェールオーバーは実現しません。

## クリーンアップ

ここには AZD プロジェクトがありません。 `azd down` はクリーンアップ コマンドではありません。
グループに学習用リソースだけが含まれていることを確認してから、次を実行してください。

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

削除完了後の想定値： `false`。Key Vault と Cognitive Services の
論理削除されたリソースは名前を保持する場合があります。完全削除には適切な権限が必要です。
遅れて計上される使用料金を Cost Management で確認してください。

[問題を報告](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->