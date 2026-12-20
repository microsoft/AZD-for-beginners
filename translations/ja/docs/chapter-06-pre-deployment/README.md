# 第6章：デプロイ前の計画と検証

**📚 コース**: [AZD初心者向け](../../README.md) | **⏱️ 所要時間**: 読了まで2～4時間、ラボの応用には追加の時間が必要 | **⭐ 難易度**: 中級～上級

---

## 概要

この章では、アプリケーションをデプロイする前に必要となる計画と検証の手順を説明します。適切な容量計画、SKUの選択、デプロイ前チェックを行い、コストのかかるミスを防ぐ方法を学びます。

> **確認範囲:** 章のコマンドに関する説明は、 `azd 1.37.2`
> 11月に確認しました。これとは別に、 [12月のサンプル検証](../../examples/VALIDATION.md)
> では `azd 1.40.2` を使用しており、プレビューやクォータは容量の予約ではないことを示しています。長いレッスンの断片は、完全なデプロイプロジェクトではありません。
> 長いレッスンの断片は、完全なデプロイプロジェクトではありません。

## 学習目標

この章を修了すると、次のことができるようになります。
- デプロイ前チェックを実行する
- 容量を計画し、必要なリソースを見積もる
- コスト最適化に適したSKUを選択する
- 監視用にApplication Insightsを構成する
- マルチエージェントの連携パターンと、それらのデプロイ要件を理解する

---

## 📚 レッスン

| # | レッスン | 説明 | 時間 |
|---|--------|-------------|------|
| 1 | [デプロイ前チェック](preflight-checks.md) | デプロイ前に構成を検証する | 15分 |
| 2 | [容量計画](capacity-planning.md) | 必要なリソースを見積もる | 20分 |
| 3 | [SKUの選択](sku-selection.md) | 適切な価格レベルを選択する | 15分 |
| 4 | [Application Insights](application-insights.md) | 監視を構成する | 20分 |
| 5 | [連携パターン](coordination-patterns.md) | 高度なマルチエージェント・オーケストレーション設計 | 60～75分 |

---

## 🚀 クイックスタート

```bash
# Check subscription quotas
az vm list-usage --location eastus --output table

# Preview infrastructure changes (inspect template hooks before running)
azd provision --preview

# Validate Bicep syntax
az bicep build --file infra/main.bicep

# Check environment configuration
azd env get-values
```

---

## ☑️ デプロイ前チェックリスト

### 実行前 `azd provision`

- [ ] リージョンのクォータを確認済み
- [ ] 適切なSKUを選択済み
- [ ] コスト見積もりを確認済み
- [ ] 命名規則に一貫性がある
- [ ] セキュリティ/RBACを構成済み

### 実行前 `azd deploy`

- [ ] 環境変数を設定済み
- [ ] シークレットをKey Vaultに格納済み
- [ ] 接続文字列を確認済み
- [ ] ヘルスチェックを構成済み

---

## 💰 SKU選択ガイド

| ワークロード | 開発 | 本番 |
|----------|-------------|------------|
| Container Apps | 従量課金 | 実測負荷に基づく従量課金または専用ワークロードプロファイル |
| App Service | B1/B2 | P1v3以上 |
| Azure OpenAIモデル | サポート対象の従量課金デプロイタイプ | 従量課金またはプロビジョニング済みスループット。モデルと/リージョンに依存 |
| AI Search | Free/制限内でのBasic | インデックス、レプリカ、クエリ負荷に合わせたBasicまたはStandardレベル |

---

## 🔗 ナビゲーション

| 方向 | 章 |
|-----------|---------|
| <strong>前へ</strong> | [第5章：マルチエージェント](../chapter-05-multi-agent/README.md) |
| <strong>次へ</strong> | [第7章：トラブルシューティング](../chapter-07-troubleshooting/README.md) |

---

## 📖 関連リソース

- [構成ガイド](../chapter-03-configuration/configuration.md)
- [デプロイガイド](../chapter-04-infrastructure/deployment-guide.md)
- [よくある問題](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->