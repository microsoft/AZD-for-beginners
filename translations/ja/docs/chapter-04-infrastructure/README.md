# 第4章：Infrastructure as Codeとデプロイ

**📚 コース**: [AZD For Beginners](../../README.md) | **⏱所要時間**: 読了まで2～3時間。デプロイ演習には追加の時間を確保してください | **⭐ 難易度**: 中級

---

## 概要

この章ではInfrastructure as Code (IaC) のパターン、Bicepテンプレート、リソースのプロビジョニング、Azure Developer CLIを使用したデプロイ戦略を扱います。

> **レビュー範囲:** この章のコマンドは、 `azd 1.37.2` 11月にレビューされました。
> 別途実施された [12月のサンプル検証](../../examples/VALIDATION.md) では
> `azd 1.40.2` 一部のライブAzureチェックを実施しましたが、すべてのレッスンの断片を対象としたものではありません。

## 学習目標

この章を完了すると、次のことができるようになります。
- Bicepテンプレートの構造と構文を理解する
- を使用してAzureリソースをプロビジョニングする `azd provision`
- を使用してアプリケーションをデプロイする `azd deploy`
- ブルーグリーンおよびローリングデプロイ戦略を実装する

---

## 📚 レッスン

| # | レッスン | 説明 | 時間 |
|---|--------|-------------|------|
| 1 | [リソースのプロビジョニング](provisioning.md) | AZDを使用したAzureリソース管理 | 45分 |
| 2 | [デプロイガイド](deployment-guide.md) | アプリケーションのデプロイ戦略 | 45分 |
| 3 | [独自のテンプレートを作成する](custom-templates.md) | 再利用可能なazdテンプレートを作成して公開する | 30分 |

---

## 🚀 クイックスタート

リポジトリのルートから、Dockerを起動した状態で、メンテナンスされているFlaskサンプルを使用します。
まずプレビューを行い、次に選択した学習環境でのみプロビジョニングとデプロイを実行してください。

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new infrastructure-practice

# Preview what will be created
azd provision --preview

# Provision infrastructure only
azd provision

# Deploy code only
azd deploy

# Verify the application, not just provisioning
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

または、 `azd up` はプロビジョニングとデプロイをまとめて実行します。次のものとして実行しないでください。
追加で必須となる手順です。検証後、選択した環境のリソースを確認し、 `azd down` 削除を確認してください。
。

---

## 📁 AZDプロジェクトの構造

```
my-project/
├── azure.yaml            # ← Project definition
├── infra/                # ← Infrastructure as Code
│   ├── main.bicep        # Entry point
│   ├── main.parameters.json
│   └── modules/          # Reusable components
│       ├── web.bicep
│       └── database.bicep
└── src/                  # Application code
    └── api/
```

---

## 🔧 基本コマンド

| コマンド | 説明 |
|---------|-------------|
| `azd init` | プロジェクトを初期化する |
| `azd provision` | Azureリソースを作成する |
| `azd deploy` | アプリケーションコードをデプロイする |
| `azd up` | プロビジョニング＋デプロイ |
| `azd down` | 選択した環境の管理対象リソースを確認して削除する |

---

## 🔗 ナビゲーション

| 方向 | 章 |
|-----------|---------|
| <strong>前へ</strong> | [第3章：構成](../chapter-03-configuration/README.md) |
| <strong>次へ</strong> | [第5章：マルチエージェントソリューション](../chapter-05-multi-agent/README.md) |

---

## 📖 関連リソース

- [デプロイ前のチェック](../chapter-06-pre-deployment/README.md)
- [コンテナーアプリの例](../../examples/container-app/README.md)
- [データベースアプリの例](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->