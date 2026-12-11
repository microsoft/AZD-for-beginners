# 既存プロジェクトに azd を追加する

**章のナビゲーション:**
- **📚 コースのホーム**: [AZD 初心者向けガイド](../../README.md)
- **📖 現在の章**: 第1章 — 基礎とクイックスタート
- **⬅️ 前へ**: [最初のプロジェクト](first-project.md)
- **➡️ 次へ**: [開発コンテナーと Codespaces](dev-containers.md)

> コマンドと構成のレビュー対象日： `azd 1.37.2` (2026年11月)。生成されるファイルは検出されたアプリによって異なります。このレビューでは Azure へのデプロイは実行していません。

## はじめに

「 [最初のプロジェクト](first-project.md) では、テンプレートから始めてアプリをデプロイしました。しかし多くの場合、すでに <em>持っている</em> アプリがあります。Node.js API、Python Flask サービス、.NET Web アプリなどが、マシン上のフォルダーに置かれているはずです。このレッスンでは、その既存のコードに azd を追加して、 `azd up`テンプレートを使わずにデプロイする方法を説明します。

## 学習目標

このレッスンを終えると、次のことができるようになります。
- azd プロジェクトを開始する3つの方法を理解する
- 既存のコードベース内で `azd init` を実行する
- と `azure.yaml` がアプリで果たす役割を理解する `infra/` フォルダー
- azd にインフラストラクチャを生成させる場合と、自分で作成する場合を判断する
- 既存のアプリを Azure にデプロイする `azd up`

## 学習成果

このレッスンを完了すると、次のことができるようになります。
- 既存のプロジェクトで azd を初期化する
- 基本的な `azure.yaml` ファイルを読み、編集する
- 初期インフラストラクチャを生成する `azd infra generate`
- アプリに適した Azure のホスティング先を選ぶ
- 自分のアプリケーションをデプロイしてクリーンアップする

---

## azd プロジェクトを始める3つの方法

| 開始時の状態 | コマンド | 利用する場面 |
|----------------|---------|-------------|
| <strong>テンプレートから</strong> | `azd init --template <name> .` (空のディレクトリ) | 学習する場合、または実績のあるサンプルから新しいアプリを始める場合 |
| <strong>既存のコードから</strong> | `azd init` (プロジェクトフォルダー内で) | すでにアプリがあり、それをデプロイしたい場合 |
| **Git リポジトリから** | `azd init --from-code` (クローンしたリポジトリ内で) | 既存のリポジトリに azd を導入する場合 |

最初の方法はすでに練習しました。このレッスンでは、実際の現場で最もよくある2つ目の方法を扱います。

---

## 手順1：プロジェクトで `azd init` を実行する

ターミナルを開き、 <strong>既存のプロジェクトフォルダー内で</strong> 次のコマンドを実行します。

```bash
cd my-existing-app
azd init
```

azd は初期化方法を尋ねます。次を選択してください。

```
? How do you want to initialize your app?
> Use code in the current directory
  Select a template
```

「 **"現在のディレクトリのコードを使用."** 」を選択すると、azd がフォルダーをスキャンし、言語とフレームワークを検出して、ホスティング先を提案します。

### azd が検出する内容

azd は、次のようなアプリケーションの兆候を探します。 `package.json`, `requirements.txt`, `pom.xml`, `*.csproj`や `Dockerfile`。コードから始めるフローは、サポートされているすべてのデプロイ先から選ぶ汎用ウィザードではありません。

| アプリ | 検出される可能性が高いホスティング先 |
|----------|----------------------|
| サポート対象の Node.js アプリ / Python アプリ / .NET Web アプリ | 通常は Azure Container Apps。生成された定義を確認してください |
| コンテナー化されたアプリ (`Dockerfile`) | Azure Container Apps |
| Functions アプリまたは Static Web Apps プロジェクト | 適切なテンプレートを使うか、 `azure.yaml` およびインフラストラクチャを作成してください。コードから始める方法でその構成がサポートされない場合 |

検出されたサービスを確認する(。)すると、azd が必要なファイルをひな形として生成します。

---

## 手順2：azd が作成したものを理解する

初期化後、 `azure.yaml`を確認してください。生成されたインフラストラクチャを使うフローでは、 `azd infra generate`を実行するまでインフラストラクチャの定義が明示されない場合があります。 `infra/` がすでに存在すると決めつけないでください。

```
my-existing-app/
├── azure.yaml          # ← NEW: tells azd what to deploy and where
├── infra/              # Materialized with azd infra generate when using implicit infrastructure
│   ├── main.bicep
│   └── main.parameters.json
├── src/ (your code)    # unchanged
└── ...                 # your existing files, untouched
```

### `azure.yaml` — プロジェクト定義

これは azd プロジェクトの中核です。次の **App Service 定義の例** を使うには、それに対応する App Service インフラストラクチャが必要です。インフラストラクチャを変更せずに、生成された Container Apps のホスティング先を変更する理由にはなりません。

```yaml
# azure.yaml
name: my-existing-app
services:
  web:
    project: ./src           # path to your app code
    language: js             # js | python | dotnet | java
    host: appservice         # appservice | containerapp | function | staticwebapp
```

の `services` ブロックが重要です。各項目は、コードのフォルダーを Azure のホスティング先に対応付けます。アプリにフロントエンドと API の両方がある場合は、サービスが2つになります。

### `infra/` — Azure リソースをコードとして定義するもの

の `infra/` フォルダーには、アプリに必要な Azure リソースを定義する Bicep ファイルが格納されています (App Service、データベースなど)。これらを手作業で作成する必要はありません。azd が動作するひな形を生成します。後から <em>編集して</em> リソースを追加したり、セキュリティを強化したりできます (第4章で [説明します](../chapter-04-infrastructure/README.md)).

> **ヒント:** デプロイ前に、生成されたインフラストラクチャを確認またはカスタマイズしたいですか？次を実行してください。 `azd infra generate` (これは `azd infra synth`) としても利用でき、IaC をディスクに書き出して確認し、バージョン管理できます。

---

## 手順3：必須の構成を設定する

アプリで設定値やシークレットが必要な場合 (たとえば接続文字列や API キーなど)は、コードに直接書き込まないでください。環境変数を使います。

```bash
# Create an environment
azd env new dev

# Set a non-secret value
azd env set API_VERSION 1.0.0
```

これはローカルの値のみを保存します。アプリに反映するには、インフラストラクチャのパラメーター、サポート対象のサービス設定、またはフックで明示的に値を使用してください。任意の変数を設定しただけでは、デプロイされたランタイムは構成されません。

実際のシークレットは Key Vault に保存し、インフラストラクチャから参照してください。詳しくは [第3章：構成と認証](../chapter-03-configuration/authsecurity.md).

---

## 手順4：デプロイする

ここでは、すでに知っている同じワークフローを使います。

```bash
# Authenticate (required for azd)
azd auth login

# Preview the resources that will be created
azd provision --preview

# Provision infrastructure and deploy your code
azd up
```

完了すると、azd がアプリの URL を表示します。azd アプリと同じ方法で動作を確認してください。

```bash
azd show           # show endpoints
azd monitor --logs # check logs if needed
```

---

## 初回によくある問題

| 症状 | 考えられる原因 | 解決方法 |
|---------|--------------|-----|
| azd がアプリを検出しなかった | マニフェストがない (例： `package.json`) | マニフェストを追加するか、 `azd init` |
| の実行中にビルドが失敗する `azd up` | アプリにビルド手順が必要 | アプリのパッケージスクリプトまたはサービスを構成する `prepackage` フックを使う。 `dist` はデプロイ出力に使用する `buildCommand`/`outputPath` |
| アプリは起動するがエラーが返る | 構成値が不足している/シークレット | 値をランタイムのアプリ設定または Key Vault の参照に接続してください。 `azd env set` だけでは不十分です |
| 誤ったホスティング先が選択された | 自動検出の結果が要件に合わない | と `host:` 対応するインフラストラクチャの両方を変更するか、適切なテンプレートを選択してください |

詳しくは [第7章：トラブルシューティング](../chapter-07-troubleshooting/README.md).

---

## クリーンアップ

```bash
azd down --force --purge
```

---

## まとめ

- `azd init` → **"「現在のディレクトリのコードを使用」"** を選ぶと、既存のアプリに azd を追加できます。
- `azure.yaml` はコードのフォルダーを Azure のホスティング先に対応付けます。 `infra/` はリソースを Bicep で定義します。
- `azd infra generate` を使うと、生成されたインフラストラクチャを確認またはカスタマイズできます。
- 初期化すると、既存のアプリもテンプレートベースのアプリとまったく同じ `azd up` / `azd down` ワークフローを使います。

---

## 🔗 ナビゲーション

| 方向 | レッスン |
|-----------|--------|
| <strong>前へ</strong> | [最初のプロジェクト](first-project.md) |
| <strong>次へ</strong> | [開発コンテナーと Codespaces](dev-containers.md) |

## 📖 関連リソース

- [AZD の基礎](azd-basics.md)
- [第4章：Infrastructure as Code](../chapter-04-infrastructure/README.md)
- [構成と認証](../chapter-03-configuration/authsecurity.md)
- [コマンド早見表](../../resources/cheat-sheet.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->