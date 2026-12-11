# インストールとセットアップガイド

**章ナビゲーション:**
- **📚 コースホーム**: [AZD For Beginners](../../README.md)
- **📖 現在の章**: 第1章 - 基礎とクイックスタート
- **⬅️ 前へ**: [AZDの基本](azd-basics.md)
- **➡️ 次へ**: [最初のプロジェクト](first-project.md)
- **🚀 次の章**: [第2章：AIファースト開発](../chapter-02-ai-development/microsoft-foundry-integration.md)

## はじめに

この包括的なガイドでは、Azure Developer CLIのインストールと設定の手順を説明します (azd) お使いのシステムに導入する方法を学びます。さまざまなオペレーティングシステムに対応した複数のインストール方法、認証の設定、Azureへのデプロイに向けた開発環境の初期設定を取り上げます。

## 学習目標

このレッスンを終えると、次のことができるようになります。
- お使いのオペレーティングシステムにAzure Developer CLIを正常にインストールする
- 複数の方法でAzure認証を設定する
- 必要な前提条件を満たした開発環境をセットアップする
- さまざまなインストール方法と、それぞれの使いどころを理解する
- よくあるインストールおよびセットアップの問題を解決する

## 学習成果

このレッスンを完了すると、次のことができるようになります。
- お使いのプラットフォームに適した方法でazdをインストールする
- azd auth loginを使ってAzureにサインインする
- インストールを確認し、azdの基本的なコマンドを試す
- azdを最適に利用できるよう開発環境を設定する
- よくあるインストールの問題を自力で解決する

このガイドでは、オペレーティングシステムや開発環境を問わず、お使いのシステムにAzure Developer CLIをインストールして設定する方法を説明します。

## 前提条件

azdをインストールする前に、以下をご用意ください。
- **Azureサブスクリプション** - [無料アカウントを作成](https://azure.microsoft.com/free/)
- **Azure CLI** (任意) 明示的に実行する例では `az`を使います。azdは独立して認証します
- **Git** テンプレートのクローン作成とバージョン管理に使用
- **Docker** (任意) コンテナー化されたアプリケーションに使用

**第2章 Foundry GA向けの方法:** AZD **1.37.0以降**, バンドルをインストールするには `azd ext install microsoft.foundry`を使用し、Python **3.13+** と最新の **uv** をホスト型エージェントのサンプルに使用します。コードデプロイモードではリモートでビルドするため、ローカルでDockerビルドを行う必要はありません。Foundryのアクセス許可、リージョンでのモデル提供状況、クォータは引き続き必要です。 [ホスト型エージェントのセットアップ](../chapter-02-ai-development/microsoft-foundry-integration.md#1-prepare-and-initialize).

## インストール方法

### Windows

#### オプション1：Windows Package Manager (推奨)
```cmd
winget install microsoft.azd
```

#### オプション2：PowerShellインストールスクリプト
```powershell
# Useful when winget is unavailable
powershell -ex AllSigned -c "Invoke-RestMethod 'https://aka.ms/install-azd.ps1' | Invoke-Expression"
```

#### オプション3：Chocolatey
```cmd
choco install azd
```

#### オプション4：手動インストール
1. 最新リリースをダウンロードします： [GitHub](https://github.com/Azure/azure-dev/releases)
2. 次の場所に展開します： `C:\Program Files\azd\`
3. PATH環境変数に追加します

### macOS

#### オプション1：Homebrew (推奨)
```bash
brew tap azure/azd
brew install azd
```

#### オプション2：インストールスクリプト
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### オプション3：手動インストール
お使いのmacOSアーキテクチャに対応するアーカイブをダウンロードします： [リリースアセット](https://github.com/Azure/azure-dev/releases)から展開し、次を追加します： `azd` バイナリを次に追加します： `PATH`.

### Linux

#### オプション1：インストールスクリプト (推奨)
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### オプション2：パッケージマネージャー

**リリースアセットから手動でインストールする:**
```bash
# Download the latest archive for your Linux architecture from:
# https://github.com/Azure/azure-dev/releases
# Then extract it and add the azd binary to your PATH.
```

### GitHub Codespaces

一部のCodespacesや開発コンテナー環境には、すでに `azd`が含まれています。ただし、あるものと決めつけず、確認してください。

```bash
azd version
```

が見つからない場合は、その環境用の標準スクリプトを使ってインストールします。 `azd` が見つからない場合は、その環境用の標準スクリプトを使ってインストールします。

### Docker

```bash
# Run azd in a container
docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest

# Create an alias for easier use
alias azd='docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest azd'
```

この一時的なコンテナーでは、実行ごとにログイン状態が保持されません。繰り返しデプロイする場合は、 [開発コンテナーのセットアップ](dev-containers.md)を使用してください。また、コンテナービルドには、コンテナー内からアクセスできるDockerデーモンが必要です。

## ✅ インストールの確認

インストール後、azdが正しく動作することを確認します。

```bash
# Check version
azd version

# View help
azd --help

# List available templates
azd template list
```

期待される出力：
```
azd version 1.x.x (commit xxxxxx)
```

<strong>注</strong>: 実際のバージョン番号は異なる場合があります。最新バージョンは [Azure Developer CLIのリリース](https://github.com/Azure/azure-dev/releases) を確認してください。

**✅ インストール完了チェックリスト:**
- [ ] `azd version` エラーなしでバージョン番号が表示される
- [ ] `azd --help` コマンドのドキュメントが表示される
- [ ] `azd template list` 利用可能なテンプレートが表示される
- [ ] テスト用ディレクトリを作成し、次を実行できる `azd init` 正常に実行される

**すべての確認項目に合格したら、次の [最初のプロジェクト](first-project.md)!**

## 認証のセットアップ

### 初心者におすすめのセットアップ

AZDを中心に使う場合は、次を使ってサインインします： `azd auth login`.

```bash
# Required for AZD commands such as azd up
azd auth login

# Verify AZD authentication status
azd auth login --check-status
```

コース中にAzure CLI `az` コマンドを自分で実行する予定がある場合にのみ、Azure CLIでサインインしてください。

### Azure CLI認証 (任意)
```bash
# Install Azure CLI if not already installed
# Windows: winget install Microsoft.AzureCLI
# macOS: brew install azure-cli
# Linux: see the Azure CLI install docs for your distribution

# Login to Azure
az login

# Verify authentication
az account show
```

### どのサインイン方法を使うべきですか？

- 次を使用します： `azd auth login` 初心者向けのAZD手順に沿っていて、主に `azd` コマンドを実行する場合。
- 次も使用します： `az login` や `az account show` などのAzure CLIコマンドを実行したり、リソースを直接確認したりする場合。
- 演習に `azd` と `az` の両方のコマンドが含まれている場合は、開始時に両方のサインインコマンドを一度実行してください。

### デバイスコード認証
ヘッドレスシステムを使用している場合や、ブラウザーに問題がある場合：
```bash
azd auth login --use-device-code
```

### サービスプリンシパル (CI/CD)
自動化された環境の場合：
```bash
azd auth login \
  --client-id "<client-id>" \
  --client-secret "<client-secret>" \
  --tenant-id "<tenant-id>"
```

### セットアップ全体の検証

第1章を始める前に手早く準備状況を確認する場合：

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

## 構成

### グローバル構成
```bash
# Set default subscription
azd config set defaults.subscription "<subscription-id>"

# Set default location
azd config set defaults.location eastus2

# View all configuration
azd config show
```

### 環境変数
シェルプロファイルに追加します (`.bashrc`, `.zshrc`, `.profile`):
```bash
# Azure configuration
export AZURE_SUBSCRIPTION_ID="your-subscription-id"
export AZURE_LOCATION="eastus2"

# Enable diagnostics per command rather than relying on undocumented variables
azd version --debug
```

## IDEとの連携

### Visual Studio Code
Azure Developer CLI拡張機能をインストールします。
1. VS Codeを開く
2. 拡張機能に移動する (Ctrl+Shift+X)
3. 「Azure Developer CLI」を検索する
4. 拡張機能をインストールする

機能：
- azure.yamlのIntelliSense
- 統合ターミナルのコマンド
- テンプレートの閲覧
- デプロイの監視

### GitHub Codespaces
次を作成します： `.devcontainer/devcontainer.json`:
```json
{
  "name": "Azure Developer CLI",
  "image": "mcr.microsoft.com/devcontainers/base:ubuntu",
  "features": {
    "ghcr.io/azure/azure-dev/azd:latest": {}
  },
  "postCreateCommand": "azd version"
}
```

### IntelliJ/JetBrains
1. Azureプラグインをインストールする
2. Azureの資格情報を設定する
3. 統合ターミナルでazdコマンドを使用する

## 🐛 インストールのトラブルシューティング

### よくある問題

#### アクセス許可が拒否される (Windows)
```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### PATHの問題
azdを手動でPATHに追加します。

**Windows:**
```cmd
setx PATH "%PATH%;C:\Program Files\azd\"
```

**macOS/Linux:**
```bash
echo 'export PATH=$PATH:/usr/local/bin' >> ~/.bashrc
source ~/.bashrc
```

#### ネットワーク/プロキシの問題
```bash
# Configure standard proxy environment variables for the current Bash session
export HTTP_PROXY="http://proxy:8080"
export HTTPS_PROXY="http://proxy:8080"
# Use your organization's trusted CA configuration; do not disable TLS validation.
```

#### バージョンの競合
```bash
# Remove old installations
# Windows: winget uninstall microsoft.azd
# macOS: brew uninstall azd
# Linux: remove the previous azd binary or symlink before reinstalling

# Clean configuration
rm -rf ~/.azd
```

### さらにサポートが必要な場合
```bash
# Enable debug logging
azd show --debug

# View current configuration
azd config show

# View current deployment status
azd show
```

## azdの更新

### 更新の確認
azdは新しいリリースがあると警告します。また、現在のビルドは次のコマンドで確認できます。
```bash
azd version
```

### 手動更新

**Windows (winget):**
```cmd
winget upgrade microsoft.azd
```

**macOS (Homebrew):**
```bash
brew upgrade azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

## 💡 よくある質問

<details>
<summary><strong>azdとaz CLIの違いは何ですか？</strong></summary>

**Azure CLI (az)**: 個々のAzureリソースを管理するための低レベルツール
- `az webapp create`, `az storage account create`
- 一度に1つのリソース
- インフラストラクチャ管理に重点

**Azure Developer CLI (azd)**: アプリケーション全体をデプロイするための高レベルツール
- `azd up` すべてのリソースを含むアプリ全体をデプロイする
- テンプレートベースのワークフロー
- 開発者の生産性に重点

<strong>これらは独立しています</strong>: azdは既定で独自の認証を使用します。Azure CLIのインストールとサインインが必要なのは、 `az` コマンドを実行する場合、または明示的に `azd config set auth.useAzCliAuth true`.
</details>

<details>
<summary><strong>既存のAzureリソースでazdを使えますか？</strong></summary>

はい! 次のことができます。
1. 既存のリソースをazd環境にインポートする
2. Bicepテンプレートで既存のリソースを参照する
3. 既存のインフラストラクチャと並行して、新しいデプロイにazdを使用する

詳しくは [構成ガイド](../chapter-03-configuration/configuration.md) をご覧ください。
</details>

<details>
<summary><strong>Azure GovernmentやAzure Chinaでazdを使えますか？</strong></summary>

はい。クラウドを設定してください。
```bash
# Azure Government (azd)
azd config set cloud.name AzureUSGovernment
azd auth login

# Azure China (alternative)
azd config set cloud.name AzureChinaCloud
azd auth login
```

Azure CLIも使用する場合は、 `az cloud set --name ...` を別途設定してください。テンプレートのサービスとモデルの提供状況はクラウドによって異なります。
</details>

<details>
<summary><strong>CI/CDパイプラインでazdを使えますか？</strong></summary>

もちろんです! azdは自動化を想定して設計されています。
- GitHub Actionsとの連携
- Azure DevOpsのサポート
- サービスプリンシパル認証
- 非対話モード

CI [デプロイガイド](../chapter-04-infrastructure/deployment-guide.md) CDのパターンについては/をご覧ください。
</details>

<details>
<summary><strong>azdの利用にかかる費用はいくらですか？</strong></summary>

azd自体は <strong>完全に無料</strong> のオープンソースです。費用がかかるのは次のものだけです。
- デプロイするAzureリソース
- Azureの利用料金 (コンピューティング、ストレージなど)

次を使用して `azd provision --preview` デプロイ予定のリソースを確認し、次のツールで費用を見積もってください： [Azure料金計算ツール](https://azure.microsoft.com/pricing/calculator/)プレビューでは料金は計算されません。
</details>

## 次のステップ

1. <strong>認証を完了する</strong>: Azureサブスクリプションにアクセスできることを確認する
2. <strong>最初のデプロイを試す</strong>: 次のガイドに従います： [最初のプロジェクトのガイド](first-project.md)
3. <strong>テンプレートを探す</strong>: 次のコマンドで利用可能なテンプレートを閲覧します： `azd template list`
4. **IDEを設定する**: 開発環境をセットアップする

## サポート

問題が発生した場合：
- [公式ドキュメント](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [問題を報告](https://github.com/Azure/azure-dev/issues)
- [コミュニティでのディスカッション](https://github.com/Azure/azure-dev/discussions)
- [Azureサポート](https://azure.microsoft.com/support/)
- [**Azure Agent Skills**](https://skills.sh/microsoft/github-copilot-for-azure) - エディターでAzureコマンドのガイダンスを直接利用できます： `npx skills add microsoft/github-copilot-for-azure`

---

**章ナビゲーション:**
- **📚 コースホーム**: [AZD For Beginners](../../README.md)
- **📖 現在の章**: 第1章 - 基礎とクイックスタート
- **⬅️ 前へ**: [AZDの基本](azd-basics.md) 
- **➡️ 次へ**: [最初のプロジェクト](first-project.md)
- **🚀 次の章**: [第2章：AIファースト開発](../chapter-02-ai-development/microsoft-foundry-integration.md)

**✅ インストール完了!** 次に進みます： [最初のプロジェクト](first-project.md) azdでの開発を始めましょう。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
