# 独自の azd テンプレートを作成する

**章のナビゲーション:**
- **📚 コースのホーム**: [初心者向け AZD](../../README.md)
- **📖 現在の章**: 第4章 - Infrastructure as Code とデプロイ
- **⬅️ 前へ**: [デプロイガイド](deployment-guide.md)
- **🚀 次へ**: [第5章：マルチエージェントソリューション](../chapter-05-multi-agent/README.md)

> レビュー基準日： `azd 1.37.2` (2026年11月)。これは <strong>一部のファイルを使った作成手順</strong>, であり、完全なテンプレートではありません。デプロイする前に、アプリケーションコードと `modules/web.bicep` 環境、レジストリ、Container App、出力を含むインフラストラクチャを用意する必要があります。このレビューでは Azure のプロビジョニングは実行していません。

## はじめに

これまでに <em>利用してきたのは</em> テンプレートでした。 `azd init --template <name>`しかし、チームが気に入ったプロジェクト構成（たとえば、Cosmos DB と適切な監視機能を備えた Container App）ができたら、それを再利用可能な独自のテンプレートにしたいと思うでしょう。テンプレートとは、azd が読み取れる予測可能な構造を持つ Git リポジトリにすぎません。このレッスンでは、テンプレートを一から作成し、テストして、 (必要に応じて) コミュニティギャラリーに公開する方法を説明します。

## 学習目標

このレッスンを終えると、次のことができるようになります。
- フォルダーが「azd テンプレート」となる条件を理解する
- 必須のファイルとフォルダー構成を把握する
- を追加し、 `azure.yaml` と `infra/` 他の人が再利用できるようにする
- 共有する前にテンプレートをローカルでテストする
- 公開して、 (必要に応じて) Awesome AZD に提出する

## 学習成果

このレッスンを終えると、次のことができるようになります。
- 新しいテンプレートリポジトリのひな形を作成する
- どのサブスクリプションでも動作するようにインフラストラクチャをパラメーター化する
- を使ってテンプレートを検証する `azd init` と `azd up`
- コミュニティギャラリーで必要なメタデータを追加する

---

## テンプレートとは何か？

azd テンプレートとは、最低限、次のものを含む **Git リポジトリ** です。

| ファイル / フォルダー | 用途 | 必須？ |
|---------------|---------|-----------|
| `azure.yaml` | サービス、ホスト、インフラストラクチャプロバイダーを記述する | ✅ はい |
| `infra/` | Bicep または Terraform のプロビジョニング定義 | この明示的な IaC の例では必須。生成されたインフラストラクチャを使うプロジェクトでは省略可能 |
| `src/` (またはコード) | azd がデプロイするアプリケーションコード | ソースベースのサービスでは必須。すべてのテンプレートにアプリケーションコードが含まれるわけではない |
| `README.md` | テンプレートの使用方法 | ✅ 強く推奨 |
| `.azdo/` または `.github/` | CI/CD パイプライン定義 | 任意 |
| `.devcontainer/` | 再現可能な開発環境 | 任意 |
| `azure.yaml` `metadata` | テンプレートの識別情報/テレメトリ情報 | 推奨。Git リポジトリの公開に必須ではない |

ここには魔法のような仕組みがあるわけではありません。`azd init --template you/your-repo` を実行すると、azd はそのリポジトリをクローンし、`azure.yaml` を読み込みます。

---

## ステップ1：リポジトリのひな形を作成する

フォルダー構成を手作業で作るか、最小限のテンプレートを基に編集します。

```bash
mkdir my-azd-template && cd my-azd-template
git init

# Create the standard layout
mkdir -p src infra
```

一般的な完成後の構成は次のようになります。

```
my-azd-template/
├── azure.yaml              # ← template definition
├── README.md               # ← how to use it
├── infra/
│   ├── main.bicep          # entry point
│   ├── main.parameters.json
│   └── modules/
│       └── web.bicep
├── src/
│   └── app/                # your application code
└── .github/
    └── workflows/
        └── azure-dev.yml   # optional CI/CD
```

---

## ステップ2：を書く `azure.yaml`

これはテンプレートの中核です。azd に何をどのようにデプロイするかを伝えます。

```yaml
# azure.yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: my-azd-template
metadata:
  template: my-azd-template@1.0.0   # name@version — used by the gallery and telemetry
infra:
  provider: bicep                   # built-in alternative: terraform
  path: infra
services:
  web:
    project: ./src/app
    language: js                    # js | python | dotnet | java | go
    host: containerapp              # appservice | containerapp | function | aks | staticwebapp
```

> `metadata.template` フィールドは、ギャラリーのテレメトリにおいて利用状況をカウントするために使用されます。`name@version` という形式に従ってください。

---

## ステップ3：インフラストラクチャをパラメーター化する

「再利用可能」なテンプレートを作成する上で最も重要なルールは、**名前、リージョン、あるいは特定のサブスクリプションに固有の値をハードコーディングしないこと**です。パラメーターやリソース・トークン・パターンを活用することで、誰のサブスクリプション環境であっても同じテンプレートが機能するようにします。

```bicep
// infra/main.bicep
targetScope = 'subscription'

@minLength(1)
@description('Primary location for all resources')
param location string

@minLength(1)
@maxLength(64)
@description('Name of the environment (used to generate resource names)')
param environmentName string

// Generate globally-unique, stable names from the environment + subscription
var resourceToken = uniqueString(subscription().id, environmentName, location)
var tags = { 'azd-env-name': environmentName }

resource rg 'Microsoft.Resources/resourceGroups@2021-04-01' = {
  name: 'rg-${environmentName}'
  location: location
  tags: tags
}

module web 'modules/web.bicep' = {
  name: 'web'
  scope: rg
  params: {
    name: 'app-${resourceToken}'
    location: location
    tags: tags
  }
}

output SERVICE_WEB_ENDPOINT_URL string = web.outputs.uri
```

このテンプレートを使いやすくする要素は2つあります。

1. **`azd-env-name` タグ** — azd はこれを使って、環境ごとにリソースを追跡し、クリーンアップします。
2. **`uniqueString(...)` リソーストークン** — 衝突を減らすための安定したハッシュ接尾辞を生成します。ただし、グローバルな一意性を保証するものではありません。

不足している `modules/web.bicep` は、`name`、`location`、および `tags` を受け取る必要があります。また、Container Apps 環境、レジストリ、およびアプリをプロビジョニングし、アプリに `azd-service-name: web` というタグを付与した上で、`uri` を出力（エクスポート）しなければなりません。さらに、選択したビルド／デプロイフローで必要となるレジストリ関連の値（ルートモジュールから渡される `AZURE_CONTAINER_REGISTRY_ENDPOINT` など）も公開する必要があります。なお、エンドポイントを出力するだけでは、サービスディスカバリ、アプリケーション設定、あるいはレジストリ認証の構成までは行われません。

azd が環境から挿入する値を読み込む、対応するパラメーターファイルを用意します。

次の内容を `infra/main.parameters.json`:

```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": { "value": "${AZURE_ENV_NAME}" },
    "location": { "value": "${AZURE_LOCATION}" }
  }
}
```

azd は自動的に `${AZURE_ENV_NAME}` と `${AZURE_LOCATION}` を現在の環境から代入します。

---

## ステップ4：テンプレートをローカルでテストする

共有する前に、クリーンな状態からテンプレートが動作することを確認します。

<strong>ローカルフォルダーからテストする</strong> (Git への push は不要):

```bash
# From an empty directory, initialize using your local template path
mkdir /tmp/test-run && cd /tmp/test-run
azd init --template /path/to/my-azd-template .

# Provision + deploy end to end
azd auth login
azd up
```

**次に、削除処理をテストする**—優れたテンプレートは、すべてを完全にクリーンアップします。

```bash
azd down --force --purge
```

`azd down` を実行してもリソースが残ってしまう場合は、環境やリソースグループの検出状況、外部リソースや共有リソース、権限、ロック、および削除保護（パージ保護）の設定を確認してください。なお、`--purge` オプションを使用しても、ローカルの `.azure/` ディレクトリ内の状態は削除されません。

> **ヒント:** 不足しているファイルをすべて用意したら、まず `azd provision --preview` を実行してください。プレビューの前にフックを確認しましょう。副作用のあるコマンドが実行されることがあります。プレビューは費用の見積もりではなく、プロビジョニングの成功を保証するものでもありません。

---

## ステップ5：テンプレートを公開する

リポジトリを GitHub に push する (他の人に使ってもらう場合は公開する):

```bash
# Return to the SOURCE template folder, not /tmp/test-run.
# Review .gitignore and staged content; never commit .azure/ or secrets.
git add azure.yaml infra src README.md .gitignore
git commit -m "Add reusable azd template"
gh repo create my-azd-template --public --source=. --push
```

これで誰でも使用できます。

```bash
azd init --template your-github-username/my-azd-template .
```

---

## ステップ6 (任意)：Awesome AZD に提出する

[Awesome AZDギャラリー](https://azure.github.io/awesome-azd/)には、コミュニティによるテンプレートが掲載されています。掲載されるためには、リポジトリに以下が含まれている必要があります。

- ✅ 明確な `README.md` 前提条件、アーキテクチャ図、費用に関する注記を含む
- ✅ 動作する `azure.yaml` と `metadata.template`
- ✅ 新しいサブスクリプションで問題なくプロビジョニングできるインフラストラクチャ
- ✅ `LICENSE` ファイル
- ✅ (推奨) ワンクリックの Codespaces 起動に使える `.devcontainer/` 。

寄稿ガイドに従って、ギャラリーのデータファイルにテンプレートを追加するプルリクエストを、次の [Awesome AZD リポジトリ](https://github.com/Azure/awesome-azd).

---

## よくある落とし穴

| 落とし穴 | 対処方法 |
|---------|-----|
| リソース名のハードコード | を使う `uniqueString()` リソーストークン |
| `azd down` リソースが残る | すべてのリソースにタグを付ける (またはリソースグループに) を付ける `azd-env-name` |
| 自分の環境では動くが、他の人の環境では動かない | サブスクリプション ID、テナント ID、リージョンの前提を取り除く |
| 出力がアプリに接続されていない | を一致させ、 `azd-service-name`/`resourceName` デプロイ用に、出力をアプリ設定に明示的にマッピングする |
| ギャラリーへの提出が却下される | を追加し、 `README.md`, `LICENSE`と `metadata.template` |

---

## まとめ

- テンプレートとは、次を含む Git リポジトリにすぎません。 `azure.yaml`, `infra/`、そしてコードです。
- 名前、リージョン、ID などすべてをパラメーター化し、どこでも実行できるようにします。
- リソースには必ず `azd-env-name` を付け、 `azd down` が機能するようにします。
- 公開前に `azd init --template <local-path>` を使ってローカルでテストします。
- Awesome AZD に提出するには、メタデータと README を追加します。

---

## 🔗 ナビゲーション

| 方向 | リソース |
|-----------|----------|
| <strong>前へ</strong> | [デプロイガイド](deployment-guide.md) |
| <strong>章のホーム</strong> | [第4章：Infrastructure as Code](README.md) |
| <strong>次の章</strong> | [第5章：マルチエージェントソリューション](../chapter-05-multi-agent/README.md) |

## 📖 関連リソース

- [リソースのプロビジョニング](provisioning.md)
- [Awesome AZD ギャラリー](https://azure.github.io/awesome-azd/)
- [azd テンプレートの公式ドキュメント](https://learn.microsoft.com/azure/developer/azure-developer-cli/make-azd-compatible)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
