# Azure OpenAI Chat — ローカル CLI と AZD インフラストラクチャ

**レベル:** 中級 · **所要時間:** セットアップを含めて35～60分

このサンプルでは **Azure OpenAI リソースと Key Vault**, をプロビジョニングし、
対話型の Python チャット CLI <strong>をお使いのマシンで実行します</strong>. Web アプリケーションはホストしません
または Container App。デフォルトのモデルは `gpt-4.1`gpt-4o-mini `2025-04-14`2024-07-18
`GlobalStandard` デプロイ容量は20です。プロビジョニングの前に、
選択したリージョンで現在の提供状況とクォータを確認してください。モデルのライフサイクル日程は変更される場合があります。

## 学習目標

- Bicep と azd を使用してモデルのインフラストラクチャをプロビジョニングする。
- デプロイ出力に含めずに、Key Vault から API キーを取得する。
- Chat Completions リクエストを送信し、会話履歴を維持する。
- トークン数とコスト見積もりの制約を理解する。

```mermaid
flowchart LR
    Deploy[azd provision + Bicep] --> AOAI[Azure OpenAI deployment]
    Deploy --> KV[Key Vault stores endpoint + API key]
    Shell[Your authenticated Azure CLI] -->|Read secret into local environment| KV
    Chat[Local Python chat CLI] -->|HTTPS + API key| AOAI
```

このサンプルには、マネージド ID のランタイム統合、マルチリージョン フェールオーバー、カスタム
レート制限、ストリーミング モード、ホスト型コンピューティングはありません。OpenAI SDK は
再試行可能な失敗に対して最大2回再試行します。CLI は残りのエラーを報告します。

## 前提条件

- 現在の安定版 [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (レビュー時点で公開されているリリース：1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.10+** (3.11 を推奨) および仮想環境。
- Cognitive Services と Key Vault のリソース作成、モデルのデプロイ、
  および Key Vault のシークレット読み取り権限を持つ Azure サブスクリプション。
- リージョンごとの提供状況と `GlobalStandard` クォータは `gpt-4.1`によって異なります。アクセス要件
  はサブスクリプションや機能によって異なり、承認までの期間は保証されません。

```bash
azd version
az version
python --version
azd auth login
az login
```

これらは別々の認証セッションです。以下のコマンドを実行する前に、両方の
ツールで同じサブスクリプションを選択してください。

## クイック スタート (Bash)

リポジトリのルートから実行します：

```bash
cd examples/azure-openai-chat
azd env new myopenai
azd provision
```

サポートされているリージョンを選択します。プロビジョニングにより、リソース グループ、OpenAI アカウント、
モデル デプロイ、Key Vault、および `openai-endpoint`/`openai-api-key` シークレットが作成されます。
デプロイする <strong>サービスはありません</strong> 。 `azure.yaml`.

シークレットではない出力を読み込み、シークレットを現在のシェルに取得します：

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
KV_NAME="$(azd env get-value AZURE_KEY_VAULT_NAME)"
export AZURE_OPENAI_API_KEY="$(az keyvault secret show \
  --vault-name "$KV_NAME" --name openai-api-key --query value --output tsv)"

python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

PowerShell では、次のコマンドで有効化し、 `.\.venv\Scripts\Activate.ps1` 環境
変数を次のコマンドで設定します。 `$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT`
(モデルについても同様に)取得します。次のコマンドで API キーを取得します。
`$env:AZURE_OPENAI_API_KEY = az keyvault secret show --vault-name $KV_NAME --name openai-api-key --query value -o tsv`.
最初に `$KV_NAME = azd env get-value AZURE_KEY_VAULT_NAME` 設定してください。

API キーを表示、コミット、または課題報告に貼り付けないでください。CLI はプロセスの
環境変数を読み取ります。 **Key Vault のシークレットを取得したり、** ファイルを読み込んだり `.env` はしません。
`config.py` は起動時にエンドポイント、トークン上限、温度を検証します。

想定される出力 (内容と使用量は異なります):

```text
Azure OpenAI Chat Application
Model: gpt-4.1
...
You: Say hello in one sentence.
Assistant: Hello! How can I help you today?
[Tokens: ... | Cost: $...]
```

コマンド： `stats` 合計を表示し、 `clear` 会話履歴を消去し、
`quit`/`exit` セッションを `--stream`, `--show-tokens`, `tokens`,
または `cost` で終了します。

## デプロイを確認する

上記のシェル変数を読み込んだ後：

```bash
curl --fail-with-body \
  "${AZURE_OPENAI_ENDPOINT%/}/openai/deployments/${AZURE_OPENAI_MODEL}/chat/completions?api-version=2024-10-21" \
  -H "Content-Type: application/json" \
  -H "api-key: $AZURE_OPENAI_API_KEY" \
  -d '{"messages":[{"role":"user","content":"Say hello!"}],"max_tokens":50}'

az keyvault secret list --vault-name "$KV_NAME" --query "[].name" -o table
```

成功：API が HTTP 200 と `choices[0].message.content` および `usage`;
Key Vault に `openai-api-key` と `openai-endpoint`が返されます。ARM デプロイが成功した
だけでは、推論が検証されたことにはなりません。

## ファイルと構成

```text
azure.yaml                         # Infrastructure-only AZD project
infra/main.bicep                   # Subscription deployment
infra/main.parameters.json         # Environment, location, principal ID
infra/resources/openai.bicep       # Account + model
infra/resources/keyvault.bicep     # Vault + deploying user's secret access policy
infra/resources/secrets.bicep      # Writes secrets, no key output
src/chat.py                        # Interactive CLI
src/config.py                      # Environment validation
src/requirements.txt               # Python packages
```

プロビジョニングするモデルの/バージョンや/容量を変更するには、
`infra/main.bicep` のデフォルト値を編集して `azd provision`を実行します。 `AZURE_OPENAI_MODEL` を
シェルで設定すると、 <strong>既存のデプロイ名</strong>; が選択されるだけで、別のモデルがデプロイされるわけではありません。

| ランタイム変数 | デフォルト値 / ／ソース |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | 必須。azd のシークレットではない出力 |
| `AZURE_OPENAI_API_KEY` | 必須。Key Vault から取得 |
| `AZURE_OPENAI_MODEL` | `gpt-4.1`。Azure のデプロイ名 |
| `AZURE_OPENAI_MAX_TOKENS` | 800 (検証範囲：1～4096) |
| `AZURE_OPENAI_TEMPERATURE` | 0.7 (範囲：0～2) |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | 0.002 USD。キャッシュされていない入力の参考レート |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | 0.008 USD。出力の参考レート |

## コストとセキュリティ上の制約

コスト表示は **見積もりであり、**, Azure の請求額ではありません。API のトークン
使用量に設定されたレートを掛けたもので、キャッシュ入力の割引、
リージョンや/SKU の違い、税金、価格変更、失敗して/再試行された呼び出しは考慮されません。
別のモデルや SKU を使用する場合は、 <strong>両方のレートを</strong> 上書きし、現在の
[Azure OpenAI の料金](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

を確認してください。例として、リクエスト100件で、それぞれキャッシュされていない入力トークン500個と出力トークン200個を使用した場合、
デフォルトのレートでは費用は `100 × (500/1000 × .002 + 200/1000 × .008) = $0.26`.
Key Vault の操作と/ストレージには別途料金がかかります。固定の $50/月額
料金はこのローカル CLI にはなく、テンプレートにホスト型コンピューティングもありません。

Key Vault はデプロイを実行するプリンシパルにアクセス ポリシーを使用します。これは RBAC や
マネージド ID を使ったアプリケーションの例ではありません。学習用にパブリック エンドポイントと API キー認証を
使用しています。権限を制限し、適切な ID および/ネットワーク
制御を追加してから、本番環境向けに変更してください。

## 実践演習

### 1. コンテキストを確認してリセットする

**開始:** して CLI を実行します。 **目標:** 履歴を確認する。
「cedar という単語を覚えて」と伝えてから、「覚えておくように頼んだ単語は何？」と尋ねます。
実行 `stats`すると、成功した2ターンが交換メッセージ2件としてカウントされます。
実行 `clear` および `stats`を実行すると、交換メッセージ数はゼロになります。 (トークンの合計は).
モデルの回答は毎回同じとは限りません。

### 2. 応答上限を変更する

**開始:** して CLI を終了します。同じシェルを使ってください。
実行 `export AZURE_OPENAI_MAX_TOKENS=100`し、 `python src/chat.py`を再起動して、azd の
簡単な説明を求めます。バナーに100と表示されることを確認してください。
次のコマンドで元に戻します `unset AZURE_OPENAI_MAX_TOKENS`。応答上限を小さくしても、
すでに送信された履歴のトークン数は減りません。

### よくある問題

- **環境変数が見つからない:** プロビジョニングしてもシェル変数はエクスポートされません。
  エクスポート手順をもう一度実行してください。新しいターミナルでは再度設定が必要です。
- **Key Vault の読み取り時に403エラー:** Azure CLI のサブスクリプションと/ログイン、およびプリンシパルが
  Key Vault のアクセス ポリシーに含まれていることを確認してください。ポリシー変更の反映には時間がかかる場合があります。
- **推論時に404エラー:** デプロイ名、エンドポイント、デプロイの状態を確認してください。
- **推論時に429エラー:** レート制限がリセットされるまで待ち、リージョンのモデル クォータを確認してください。
  CLI は失敗したターンを履歴から削除するため、再試行しても重複しません。
- **コンテキスト長:** このサンプルでは長い会話は切り詰められません。次を使用してください `clear`.
- **モデルが利用できない／/廃止された場合：:** 現在のモデル提供状況を確認し、
  モデル/バージョンと/SKU を併せて更新してください。API バージョンとモデル バージョンは別の設定です。

## クリーンアップと次のステップ

```bash
azd down
unset AZURE_OPENAI_API_KEY
```

Key Vault の論理削除の保持期間は7日間です。完全削除には別の権限が必要です。
コミット済みのテスト スイートはありません。存在しない `pytest tests/` コマンドを実行しないでください。
コードを拡張する前に、モック API テストを追加してください。

[コンテナーの例](../../../../examples/container-app) · [小売アーキテクチャのブループリント](../retail-scenario.md) ·
[コースのホーム](../../README.md) · [問題を報告](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->