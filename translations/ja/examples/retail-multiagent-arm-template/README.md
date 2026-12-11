# 小売マルチエージェント基盤のスキャフォールド

**高度なアーキテクチャ例 — 動作するマルチエージェントアプリケーションではありません.**

[コースホーム](../../README.md) ·
[第5章](../../docs/chapter-05-multi-agent/README.md) ·
[アーキテクチャ設計図](../retail-scenario.md)

## デプロイされる内容

このディレクトリには、ARM テンプレート、パラメーター、Bash デプロイスクリプトが含まれています。
ありません **なし `azure.yaml` または小売アプリケーションのソースコード**.

| リソース | プロビジョニング後の実際の状態 |
|---|---|
| プライマリ Azure OpenAI アカウント | `gpt-4.1-chat` デプロイ。使用する `gpt-4.1` バージョン `2025-04-14`, `GlobalStandard` |
| セカンダリ OpenAI アカウント (オプション) | `gpt-4.1-mini-inventory`、モデル `gpt-4.1-mini` バージョン `2025-04-14`, `GlobalStandard` |
| 埋め込み用アカウント (オプション) | `text-embedding-ada-002` バージョン `2`, `Standard`。インデックス作成パイプラインはありません |
| 採点用 OpenAI アカウント | `gpt-4.1-grader`、モデル `gpt-4.1` バージョン `2025-04-14`, `GlobalStandard`。評価機能はありません |
| AI Search | 空のサービス。インデックスもドキュメントもありません |
| Storage | 空 `documents` および `uploads` BLOB コンテナー |
| Cosmos DB | サーバーレスアカウント、 `chathistory` データベース、 `conversations` 次でパーティション分割されたコンテナー `/userId`、アイテムの TTL は30日 |
| Container Apps | ルーターとフロントエンドはどちらも `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` ポート80で実行 |
| Key Vault (オプション) | 空の RBAC 対応ボールト。 <strong>シークレットもロール割り当てもありません</strong> |
| Application Insights / Log Analytics (オプション) | リソースと環境のログ収集。カスタムアプリのインストルメンテーション、アラート、ダッシュボードはありません |
| Document Intelligence | S0 アカウント。ドキュメント処理ワークフローはありません |

旧 Bing Search v7 は2025年8月11日に廃止されており、 <strong>プロビジョニングされません</strong>.
代替となる Web グラウンディング統合は実装されていません。

**含まれないもの:** 顧客向け/在庫エージェント、ルーター `/chat` API、フロントエンドのチャット UI、
検索スキーマまたは取り込みスクリプト、Azure Container Registry、プライベート エンドポイント、
マネージド ID、RBAC 割り当て、自動フェールオーバー、Front Door、レッドチーム
スキャナー、評価 CLI、認証、CI/CD。

ARM の成功メッセージで確認できるのは、リソースがプロビジョニングされたことだけです。
アプリケーションの機能、セキュリティ、可用性、本番環境への準備状況を保証するものではありません。

## 前提条件とコスト

- Bash (Windows の Git Bash/WSL) および
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- 一覧にあるすべてのリソースを作成する権限を持つサブスクリプション。
- 各モデルの **各/バージョン/SKU が、選択した各リージョンで利用できるか確認してください。** また、
  サブスクリプションのクォータも確認してください。既定値は例であり、利用が保証されるものではありません。
  以下を参照してください： [モデルの利用可能状況](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- テスト後に削除できる専用のリソース グループを選択してください。

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

既定の場所：プライマリ `eastus2`、セカンダリ `westus2`、埋め込み用 `francecentral`;
採点用アカウントは、 `graderLocation` が指定されない限り、プライマリ リージョンが既定になります。
`--no-multi-region` セカンダリ アカウントと埋め込み用アカウントはスキップしますが、
採点用アカウントはスキップしません。

Search は空の状態でもプロビジョニング中は課金されます。Container Apps の最小レプリカ数、
Storage の冗長性、Cosmos DB のリクエスト/とストレージ、モデル トークン、Document Intelligence の
呼び出し、ログ取り込み/とストレージによって料金が追加されることがあります。 **固定または検証済みの
月額合計はありません。**. 正確な SKU の費用を
[Azure 料金計算ツール](https://azure.microsoft.com/pricing/calculator/) で見積もり、
デプロイ前に予算を設定してください。

### デプロイ モード

これらの設定はリソースのサイズを表すものであり、 **本番環境や SLA の認定ではありません**:

| モード | チャット / mini / 埋め込み / 採点用の容量ユニット | ルーターのレプリカ数 | フロントエンドのレプリカ数 | Search のプラン | Storage |
|---|---|---|---|---|---|
| 最小 | 10 / 10 / 20 / 5 | 0–3 | 1–2 | basic、レプリカ1個 | Standard_LRS |
| standard | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standard、レプリカ1個 | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2、レプリカ2個 | Standard_GRS |

モデルの容量ユニットはモデルの/SKU ごとに異なります。普遍的な TPM
保証として合算しないでください。Premium でも Container Apps のゾーン冗長性は有効になりません。それには
追加のネットワーク設計が必要です。Basic Search は、サービスの制限内でベクトル検索をサポートします。
ベクトル検索と本質的に互換性がないわけではありません。

## 🚀 クイック デプロイ

最初に `azuredeploy.json` と `azuredeploy.parameters.json` を確認してください。以下のコマンドは
課金対象の Azure リソースを <strong>作成します</strong>; オフラインでのチェックではありません。

リポジトリのルートから実行します：

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

このスクリプトは自身のディレクトリからの相対パスを使用し、ログイン状態、/ツール、/引数を確認し、
リソース グループが存在しない場合は作成して、デプロイを検証し、プロビジョニングを実行して、
シークレットを含まない出力を表示します。 `jq`もデータの投入もシークレットの取得も
デプロイ後のアプリケーション設定も、必要なく、実行されません。

スクリプトの既定のコマンドライン値は、
パラメーター ファイル内の対応する値を上書きします。セカンダリや/ターシャリ
リージョンなどの設定はパラメーター ファイルを編集してください。任意のパラメーターを上書きする必要がある場合は、CLI から直接デプロイしてください：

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

プロビジョニングには15～45分以上かかる場合があり、リージョンのクォータや
モデルのライフサイクル制限によって失敗することがあります。考えずに再試行せず、まず失敗した操作を確認してください。

## 構成オプション

| パラメーター | テンプレートの既定値 | 意味 |
|---|---|---|
| `projectName` | 必須 (`retail` パラメーター ファイル内) | 小文字3～10文字/数字 |
| `location` | リソース グループの場所 | プライマリ リージョン (`eastus2` パラメーター ファイル内) |
| `secondaryLocation` | `westus2` | Mini モデル アカウントのリージョン |
| `tertiaryLocation` | `francecentral` | 埋め込み用アカウントのリージョン |
| `graderLocation` | プライマリ リージョン | 独立した採点用アカウントのリージョン |
| `environmentName` | `dev` | `dev`, `staging`または `prod`。名前のみ。セキュリティ強化の切り替えではありません |
| `deploymentMode` | `standard` | SKU/容量の選択 |
| `enableMultiRegion` | `true` | セカンダリ アカウントと埋め込み用アカウントを追加 |
| `enableMonitoring` | `true` | Insights を追加/ワークスペースと環境のログ収集 |
| `enableSecurity` | `true` | 空の RBAC 対応ボールトのみを作成 |

誤解を招く `openAiApiVersion` パラメーターは削除されました。データプレーンの API バージョンは、
ARM リソースのバージョンやモデルのバージョンを制御しません。モデル名と/バージョンの組み合わせ
は `variables.modelDeployments`にあります。デプロイ SKU と併せて確認してください。

## プロビジョニングを確認する

スクリプトの出力にあるデプロイ名を使用するか、 `az deployment group list`.
上記の直接デプロイの場合：

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

想定値：デプロイ状態は `Succeeded`。失敗した場合は、操作のエラー
詳細を調べてください。リソース一覧の出力だけでは、プロビジョニング状態を確実に確認できません。

プレースホルダーの <strong>ルートを</strong>, 存在しないエージェント エンドポイントではなく、テストします：

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

想定値：HTTP 200 の Hello World ページ。 <strong>チャット応答ではありません</strong>. HTTP エラーは
検証の成功とは見なされません。

実際のプライマリ モデル推論をテストするには (課金対象):

```bash
OPENAI_ENDPOINT=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.openAiEndpointPrimary.value -o tsv)
OPENAI_NAME=$(az cognitiveservices account list -g "$RG" \
  --query "[?kind=='OpenAI' && contains(name, '-openai-primary-')].name | [0]" -o tsv)
OPENAI_KEY=$(az cognitiveservices account keys list -g "$RG" -n "$OPENAI_NAME" \
  --query key1 -o tsv)
curl --fail-with-body \
  "${OPENAI_ENDPOINT%/}/openai/deployments/gpt-4.1-chat/chat/completions?api-version=2024-10-21" \
  -H "Content-Type: application/json" -H "api-key: $OPENAI_KEY" \
  -d '{"messages":[{"role":"user","content":"Say hello"}],"max_tokens":20}'
unset OPENAI_KEY
```

想定値：次を含む JSON `choices` および `usage`。デプロイ名は
`gpt-4.1-chat`であり、基盤となるモデル名ではありません `gpt-4.1`.

## 🔧 デプロイ後：次のステップ

これは完成済みの課題ではなく、 <strong>開発バックログ</strong>, です：

1. 認証済みの顧客向け/在庫エージェントとルーターの契約を実装します。
2. フロントエンドを実装し、その構成を検証します。
3. 次元と/が一致するプロファイルを持つ検索インデックスを作成してデータを投入し、
   埋め込みモデルに合わせ、ドキュメントの失敗や更新を処理します。
4. レジストリを作成し、イメージ取得用 ID の/権限を構成します。
5. 実際のイメージをビルドしてプッシュします。テスト前に、Container App のイングレス ポートとプローブを
   それらのイメージに合わせて変更してください。ここでのポート80はプレースホルダー用です。
6. シークレットまたはマネージド ID と、スコープを限定したデータプレーンのロールを構成します。
   このテンプレートはアプリケーションのシークレットを作成しないため、存在しないシークレット名を参照しないでください。
7. アプリケーションを計測し、アラートを構成し、障害/復旧をテストし、
   代表的な正解データと人によるレビューを用いて結果を評価します。

設計上の境界については、 [アーキテクチャ設計図](../retail-scenario.md) を参照してください。

## トラブルシューティングとセキュリティ上の境界

- **モデルを利用できない:** モデルの/バージョン/SKU、リージョン、サブスクリプションのクォータを確認してください。
  このスクリプトはモデル カタログの事前チェックを行いません。
- **モニタリングが無効:** 環境ログの送信先は `none`であり、
  無効な空の Log Analytics 構成ではありません。
- **プレースホルダーのみ:** `/chat`、エージェント評価、ファイル取り込みは実装されていません。
- **ネットワークと/ID:** パブリック エンドポイントとローカル認証が有効です。
  Key Vault で RBAC を有効にしただけでは、ロール割り当ても ID も作成されません。
- **本番環境では:** 認証、スコープを限定した ID、シークレット管理、
  適切なプライベート ネットワーク、可用性設計、運用テストを追加してください。
  複数リージョンのモデル アカウントだけではフェールオーバーは実現しません。

## クリーンアップ

ここには AZD プロジェクトはありません。 `azd down` はクリーンアップ コマンドではありません。
グループに学習用リソースしか含まれていないことを確認してから：

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

削除完了後の想定値： `false`。Key Vault と Cognitive Services の
論理削除されたリソースは名前を保持する場合があります。消去には適切な権限が必要です。
遅れて計上される使用料金については、Cost Management を確認してください。

[問題を報告](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->