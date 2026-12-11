# azd 向け Dev Containers と GitHub Codespaces

**章のナビゲーション:**
- **📚 コースのホーム**: [AZD For Beginners](../../README.md)
- **📖 現在の章**: 第1章 - 基礎とクイックスタート
- **⬅️ 前へ**: [Bring Your Own App](bring-your-own-app.md)
- **🚀 次の章**: [第2章: AI ファースト開発](../chapter-02-ai-development/README.md)

> コマンドと構成のレビュー対象: `azd 1.37.2`（2026年11月）。このレビューの一環として、コンテナーのビルドと Azure へのデプロイは実行していません。

## はじめに

すべてのマシンに azd、適切な言語ランタイム、Docker、Azure CLI をインストールするのは手間がかかります。そして、チュートリアルが「自分のマシンでは動く」のに他の人には失敗する最大の原因です。<strong>開発コンテナー</strong>は、ツールチェーン全体をファイルに記述することでこの問題を解決します。VS Code または GitHub Codespaces でプロジェクトを開いた人は誰でも、azd がインストール済みの、まったく同じ環境を利用できます。このレッスンでは、その追加方法を説明します。

## 学習目標

このレッスンを終えると、次のことができるようになります。
- 開発コンテナーとは何か、また azd でどのように役立つかを理解する
- プロジェクトに最小限の `.devcontainer/devcontainer.json` を追加する
- Dev Container の *features* を通じて azd、Azure CLI、Docker を含める
- GitHub Codespaces または VS Code でプロジェクトを開く

## 学習成果

このレッスンを完了すると、次のことができるようになります。
- azd プロジェクト用の `devcontainer.json` を作成する
- 手動でインストールせずに azd と Azure ツールを追加する
- コンテナーまたは Codespace 内から `azd up` を実行する

---

## Dev Container とは？

開発コンテナーは、リポジトリ内の `.devcontainer/devcontainer.json` ファイルで定義される、Docker ベースの開発環境です。プロジェクトを開くと、次のようになります。

- **VS Code**（Dev Containers 拡張機能を使用）はコンテナーをビルドし、そこに接続します。
- **GitHub Codespaces** はクラウドで同じコンテナーをビルドし、ブラウザーベースのエディターを提供します。

どちらの場合も、すべてのコントリビューターが同一のツールを利用できるため、「azd をインストールした？」というトラブルシューティングは不要です。

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## 手順 1: devcontainer ファイルを作成する

プロジェクトのルートに `.devcontainer/devcontainer.json` を作成します。

```json
{
  "name": "azd-project",
  "image": "mcr.microsoft.com/devcontainers/base:bookworm",
  "features": {
    "ghcr.io/devcontainers/features/azure-cli:1": {},
    "ghcr.io/azure/azure-dev/azd:0": { "version": "1.37.2" },
    "ghcr.io/devcontainers/features/docker-in-docker:2": {},
    "ghcr.io/devcontainers/features/node:1": {}
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-azuretools.azure-dev",
        "ms-azuretools.vscode-bicep"
      ]
    }
  },
  "forwardPorts": [3000],
  "postCreateCommand": "azd version"
}
```

各項目の役割:

| キー | 目的 |
|-----|---------|
| `image` | コンテナーのベース OS |
| `features` | 事前構築済みのインストーラー（ここでは Azure CLI、**azd**、Docker、Node.js） |
| `customizations.vscode.extensions` | azd と Bicep の VS Code 拡張機能を自動インストールする |
| `forwardPorts` | アプリのポートをブラウザーに公開する |
| `postCreateCommand` | コンテナーのビルド後に一度実行する（ここでは健全性チェック） |

> feature のバージョン（`azd:0`）とインストールされる CLI のバージョンは異なります。CLI のバージョンを固定するには、feature の `version` オプションを `"1.37.2"` に設定してください。CLI のバージョンを feature のタグとして使用しないでください。

---

## 手順 2: feature をアプリの言語に合わせる

`node` feature を、アプリで使用するものに置き換えます。

```jsonc
// Python project
"ghcr.io/devcontainers/features/python:1": {},

// .NET project
"ghcr.io/devcontainers/features/dotnet:2": {},

// Java project
"ghcr.io/devcontainers/features/java:1": {},

// Go project
"ghcr.io/devcontainers/features/go:1": {}
```

イメージをローカルでビルドする場合は `docker-in-docker` を残します。リモート ACR ビルドの構成（`docker.remoteBuild: true`）も代替手段です。ホストの種類だけで常にローカル Docker が必要になるわけではありません。

---

## 手順 3: 開く

**VS Code の場合:**
1. **Dev Containers** 拡張機能をインストールします。
2. プロジェクトフォルダーを開きます。
3. メッセージが表示されたら **Reopen in Container** をクリックします（または *Dev Containers: Reopen in Container* を実行します）。

**GitHub Codespaces の場合:**
1. リポジトリを GitHub にプッシュします。
2. **Code → Codespaces → Create codespace on main** をクリックします。
3. コンテナーがビルドされるまで待ちます。ターミナルですぐに azd を使えます。

---

## 手順 4: コンテナー内からデプロイする

コンテナーには azd がプリインストールされているため、通常のワークフローをそのまま使えます。

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **`--use-device-code` を使う理由:** リモートコンテナーや Codespace にはリダイレクト先となるローカルブラウザーがないため、デバイスコードでのログインが確実な方法です。サインインを完了するには、コードをブラウザーのタブに貼り付けます。

---

## よくある問題

| 問題 | 解決方法 |
|---------|-----|
| `azd up` でイメージをビルドできない | `docker-in-docker` feature を追加する |
| Codespaces でブラウザーのログインが停止する | `azd auth login --use-device-code` を使う |
| チームメイト間でツールが異なる | azd feature の `version` オプションで CLI のバージョンを固定し、言語ランタイムのバージョンも固定する |
| ブラウザーからアプリにアクセスできない | `forwardPorts` にポートを追加する |

---

## まとめ

- 開発コンテナーを使うと、azd のツールチェーンを全員が再現できるようになります。
- Dev Container の *features* を通じて azd、Azure CLI、Docker を追加します。
- 言語の feature をアプリに合わせ、コンテナーホストには `docker-in-docker` を残します。
- Codespaces 内で実行する場合は、デバイスコードでログインします。

---

## 🔗 ナビゲーション

| 方向 | リソース |
|-----------|----------|
| <strong>前へ</strong> | [Bring Your Own App](bring-your-own-app.md) |
| <strong>章のホーム</strong> | [第1章: 基礎とクイックスタート](README.md) |
| <strong>次の章</strong> | [第2章: AI ファースト開発](../chapter-02-ai-development/README.md) |

## 📖 関連リソース

- [インストールとセットアップ](installation.md)
- [コマンド早見表](../../resources/cheat-sheet.md)
- [Dev Containers 公式仕様](https://containers.dev/)
- [azd Dev Container feature](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
