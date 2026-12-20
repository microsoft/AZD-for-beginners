# 第3章：構成と認証

**📚 コース**: [AZD For Beginners](../../README.md) | **⏱️ 所要時間**: 統合演習を含めて90～150分 | **⭐ 難易度**: 中級

---

## 概要

この章では、Azure Developer CLI のデプロイにおける環境構成、認証パターン、セキュリティのベストプラクティスについて説明します。

> **レビュー対象:** この章のコマンドは、 `azd 1.37.2` 11月にレビューされました。
> 別途実施した [12月のサンプル検証](../../examples/VALIDATION.md) では
> `azd 1.40.2` 一部のライブ Azure チェックを実施していますが、すべてのレッスンの断片を対象としているわけではありません。

## 学習目標

この章を修了すると、次のことができるようになります。
- AZD の構成階層を理解する
- 複数の環境を管理する (開発、ステージング、本番)
- マネージド ID を使用した安全な認証を実装する
- 環境固有の設定を構成する

---

## 📚 レッスン

| # | レッスン | 説明 | 時間 |
|---|--------|-------------|------|
| 1 | [構成ガイド](configuration.md) | 環境のセットアップと管理 | 30分 |
| 2 | [認証とセキュリティ](authsecurity.md) | マネージド ID と RBAC のパターン | 30分 |

---

## 🚀 クイックスタート

次のコマンドは、 **初期化済みの azd アプリケーション**, のルートから実行してください。コースのリポジトリから実行しないでください。これらがすでに存在する場合は、未使用の環境名を使ってください。

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` は説明用です。テンプレートが明示的に使用している場合にのみ、インフラストラクチャに影響します。通常の `azd env set` 値はローカルに平文で保存され、安全なシークレットストレージではありません。

---

## 🔧 構成階層

次の3種類の構成領域は、別々に扱ってください。グローバル設定 (`azd config`)、プロジェクト構造 (`azure.yaml`)、環境ごとの値 (`azd env`)。フラグで上書きされるのは、そのフラグが実際にサポートする設定だけです。任意の環境変数が `azure.yaml` や Bicep に一律に反映されるわけではありません。

---

## 🔐 セキュリティのベストプラクティス

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## 🔗 ナビゲーション

| 方向 | 章 |
|-----------|---------|
| <strong>前へ</strong> | [第2章：AI 開発](../chapter-02-ai-development/README.md) |
| <strong>次へ</strong> | [第4章：インフラストラクチャ](../chapter-04-infrastructure/README.md) |

---

## 📖 関連リソース

- [デプロイ前のチェック](../chapter-06-pre-deployment/README.md)
- [トラブルシューティング](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->