# パスワードレス Azure OpenAI チャット

この中級サンプルでは、 **専用の Microsoft Foundry アカウント、プロジェクト、
およびモデル デプロイを作成し、**, その後、マシン上で Python のチャット CLI を実行します。
Microsoft Entra サインインと OpenAI **v1 Responses API**. API キー、パスワード、
Key Vault シークレット、またはホストされたチャット アプリケーションは必要ありません。

既定値は `gpt-6.1-sol`、バージョン `2026-09-29`, `GlobalStandard`、容量 10 です。
Azure モデル カタログでは、このバージョンは `GenerallyAvailable` East US 2 で
2026 年 12 月 10 日に利用可能と報告されていました。利用可能性とクォータはサブスクリプションによって異なります。デプロイ前に
最新のカタログと [モデルのライフサイクルに関するガイダンス](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
を確認し、非推奨または廃止されたバージョンは選択しないでください。

## 学習内容

- azd と/Bicep を使って、分離された Foundry プロジェクトとモデルをプロビジョニングする
- サインイン済みの ID に `Cognitive Services OpenAI User` アクセス権を付与する。
- アプリケーションに資格情報を保存せず、自動トークン更新を使用する。
- 会話履歴をローカルに保持し、コストを捏造せずに使用量を解釈する。

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## 前提条件

最新の安定版 [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(リリース（確認済み： **1.40.2**)）、Azure CLI、Python **3.11+**. デプロイを実行するアカウントには、
Foundry リソース、モデル デプロイ、ロール割り当てを作成する権限が必要です。推論では、リソース管理の
アクセス許可だけではなく、サインイン済みの ID が使用されます。
。

```bash
azd auth login
az login
azd version
az version
```

各ツールで使用するサブスクリプションを選択してください。トークンやアカウント
の詳細をソース、スクリーンショット、課題の報告、PR の説明にコピーしないでください。

## プロビジョニングと実行

リポジトリのルートから、サンプルの環境を初期化します。

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

リソースとロール割り当ての変更内容を確認してから、承認してください。
にはアプリケーション サービスは `azure.yaml`; `azd provision` インフラストラクチャが作成されます。
プロジェクトの名前は `chat-learning` 新しく作成されたアカウント内に付けられます。

**Bash:**

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

**PowerShell:**

```powershell
$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT
$env:AZURE_OPENAI_MODEL = azd env get-value AZURE_OPENAI_MODEL
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r src\requirements.txt
python src\chat.py
```

想定される結果：モデル名とトークン上限が表示され、その後に `You:`が表示されます。
短いあいさつを尋ねてください。成功すると、テキストとゼロではないトークン数が返されます。
SDK は `DefaultAzureCredential` を使用し、トークンを自動的に更新します。
アカウントではローカル キー認証が無効になっています。

コマンド： `stats`, `clear`、および `quit`/`exit`. `clear` は会話履歴を削除しますが、
セッションの使用量合計は保持します。リクエストでは `store=False`を設定します。アプリケーションは
履歴をメモリ内だけに保持します。これは、サービス側での
ログ記録や保持が一切ないことを保証するものではありません。サービスのデータ処理ポリシーを確認してください。

## 構成とコスト

| 実行時変数 | 意味 |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | 必須。API パスを含まない HTTPS リソース エンドポイント |
| `AZURE_OPENAI_MODEL` | デプロイ名。既定値は `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | 推論を含む出力トークン予算。既定値は 4096、範囲は 1～32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | 入力トークン 1,000 個あたりの任意の USD 単価 |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | 出力トークン 1,000 個あたりの任意の USD 単価 |

価格を <strong>両方</strong> 設定するか、どちらも設定しないでください。設定しない場合、CLI は `not configured`,
誤解を招くゼロドルの見積もりを表示せず、料金未設定であることを報告します。料金はデプロイ名から
推測されることはありません。設定した見積もりには、キャッシュされた入力の割引、SKU、/リージョン間の
違い、再試行、税金は考慮されません。 [最新の料金](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

を確認してください。別の現行モデルを選択するには、 `openAIModelName`, `openAIModelVersion`,
と `openAICapacity` を `infra/main.bicep`変更し、カタログのライフサイクル、/SKU、/クォータを確認してから、
再プロビジョニングしてください。実行時のモデル変数で選択できるのは、既存のデプロイのみです。
このサンプルでは、すべての推論モデルがサポートしているわけではないため、temperature を意図的に省略しています。代わりに
を使用し、従来の `max_output_tokens` ではなく `max_tokens`.

## 検証とトラブルシューティング

```bash
python -m unittest discover -s tests -p "test_*.py"
```

これはモックを使った回帰テストであり、クラウド推論の証明ではありません。ライブ推論は、プロビジョニング後に CLI を実行して
確認してください。コンテキストをテストするには、まず覚えておくよう指示し、
`cedar`次に、指定した単語を尋ねます。モデルによって正確な表現は異なります。

- **403:** サインイン済みのテナントと `Cognitive Services OpenAI User` ロールを確認してください。
  新しいロール割り当てが反映されるまで、数分かかることがあります。
- **404:** エンドポイント、デプロイ名、モデルの状態、選択した環境を確認してください。
- **429:** 待機してリージョンのクォータを確認してください。失敗したターンはローカル履歴に追加されません。
- **応答が不完全:** な場合は、出力トークンの予算を増やすか、コンテンツ フィルターを確認してください。
- **会話が長い場合は、:** を使用してください。 `clear`このサンプルではコンテキストをトリミングしません。

学習用としてパブリック エンドポイントを有効にしています。ホスト型サービスを構築する前に、アプリケーション認証、ネットワーク
制御、評価、監視、永続化を追加してください。
このプロジェクトでは、エージェント、自動フェールオーバー、本番環境向けの強化はデプロイされません。

## クリーンアップ

このサンプルのディレクトリから、確認するリソースを正確に確認してから実行してください。

```bash
azd down
```

**移行:** 以前のリビジョンでは、API キーを使用する OpenAI アカウントと Key
Vault が作成されていました。このリビジョンでは、別のパスワードレス アカウントと/プロジェクト トポロジが作成されます。
を使用して <strong>新しい環境を</strong>, 作成し、その後、古い環境を個別に確認して削除してください。
増分再デプロイでは、古い Key Vault や/シークレットは自動的に削除されません。

[v1 API と認証](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [サンプル一覧](../README.md) · [コースのホーム](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->