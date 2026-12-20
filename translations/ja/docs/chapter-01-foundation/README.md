# 第1章：基礎とクイックスタート

**📚 コース**: [初心者向け AZD](../../README.md) | **⏱所要時間**: 初回デプロイを含めて75～120分。追加の演習にはさらに時間がかかります | **⭐ 難易度**: 初級

---

## 概要

この章では Azure Developer CLI (azd) の基礎を紹介します。基本概念を学び、ツールをインストールして、最初のアプリケーションを Azure にデプロイします。

> **レビュー範囲:** この章のコマンドは、11月に `azd 1.37.2` を基に確認しました。
> 別途実施した [12月のサンプル検証](../../examples/VALIDATION.md) では
> `azd 1.40.2` を使用し、すべてのレッスンの断片ではなく、一部について Azure 上でのライブチェックを実施しています。

## 学習目標

この章を終えると、次のことができるようになります。
- Azure Developer CLI とは何か、Azure CLI とどう違うのかを理解する
- 使用するプラットフォームに AZD をインストールして設定する
- Azure に最初のアプリケーションをデプロイする `azd up`
- でリソースをクリーンアップする `azd down`

---

## 📚 レッスン

| # | レッスン | 説明 | 所要時間 |
|---|--------|-------------|------|
| 1 | [AZD の基本](azd-basics.md) | 基本概念、用語、プロジェクト構成 | 15分 |
| 2 | [インストールとセットアップ](installation.md) | プラットフォーム別のインストールガイド | 10分 |
| 3 | [最初のプロジェクト](first-project.md) | 実践：Web アプリを Azure にデプロイする | 20分 |
| 4 | [既存アプリを使用する](bring-your-own-app.md) | 既存のプロジェクトに azd を追加する | 15分 |
| 5 | [Dev Containers と Codespaces](dev-containers.md) | Dev Containers を使った再現可能な azd 環境 | 15分 |

---

## ✅ ここから始める：セットアップを検証する

始める前に、お使いのマシンが第1章のテンプレートに対応できる状態であることを確認してください。

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

スクリプトで不足しているツールが報告された場合は、先にそれらを準備してから章を進めてください。

---

## 🚀 クイックスタート

Docker を起動した状態で、リポジトリのルートから次の Bash コマンドを実行します。
メンテナンスされているローカルの Flask サンプルを使用してください。以前の todo テンプレートはアーカイブされています。

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

正常な場合のヘルスチェック応答：HTTP 200 と `"status": "healthy"`。CRUD の確認には
[サンプルガイド](../../../../examples/container-app/simple-flask-api) を参照してください。
Azure でリソースが削除されたことを確認してください。既定の方法として force や purge を使用しないでください。

---

## ✅ 完了条件

この章を終えると、次のことができるようになります。

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 ナビゲーション

| 方向 | 章 |
|-----------|---------|
| <strong>次へ</strong> | [第2章：AI ファースト開発](../chapter-02-ai-development/README.md) |
| <strong>スキップ先</strong> | [第3章：構成](../chapter-03-configuration/README.md) |

---

## 📖 関連リソース

- [コマンド早見表](../../resources/cheat-sheet.md)
- [よくある質問](../../resources/faq.md)
- [用語集](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->