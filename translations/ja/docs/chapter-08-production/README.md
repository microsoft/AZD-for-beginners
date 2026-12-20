# 第8章：本番環境とエンタープライズ向けパターン

**📚 コース**: [AZD for Beginners](../../README.md) | **⏱所要時間**: 2～3時間 | **⭐ 難易度**: 上級

---

## 概要

この章では、本番環境の AI ワークロード向けに、エンタープライズ対応のデプロイパターン、セキュリティ強化、監視、コスト最適化について説明します。

これはアーキテクチャの参考資料であり、そのままデプロイできる完全な本番環境用テンプレートではありません。例では、各自のアプリケーションで補完し、テストする必要がある統合の詳細を省略しています。チェックリストを読んでも、本番環境への準備が整ったことの証明にはなりません。

> **Foundry GA に関する更新 (2026-11-09):** Foundry ワークフローでは `azd >= 1.37.0` と一般提供されている `microsoft.foundry` 1.0 バンドルを使用してください。評価機能は別途インストールします。以下を参照してください。 [リリース対象範囲と移行](production-ai-practices.md#recent-release-changes-and-fixes) および [認証済みパイプラインの例](production-ai-practices.md#cicd-pipeline-configuration)。これはドキュメントのレビューであり、実際のデプロイ検証でも、任意のプレビュー機能が一律に GA であることを示すものでもありません。

> **サンプルの検証結果 (2026-12-10):** 具体的な稼働中のアプリケーションチェックと残存する課題については、 [azd 1.40.2 の検証記録](../../examples/VALIDATION.md)
> を参照してください。これらのチェックによって、
> ここで紹介するパターンの本番環境への適合性、回復性、またはデプロイが確認されるわけではありません。

## 学習目標

この章を修了すると、次のことができるようになります。
- マルチリージョンの回復性に優れたアプリケーションをデプロイする
- エンタープライズ向けのセキュリティパターンを実装する
- 包括的な監視を構成する
- 大規模環境でコストを最適化する
- CI のセットアップ/AZD による CD パイプライン

---

## 📚 レッスン

| # | レッスン | 説明 | 時間 |
|---|--------|-------------|------|
| 1 | [本番環境の AI 運用](production-ai-practices.md) | エンタープライズ向けデプロイパターン | 90分 |

---

## 🚀 本番環境チェックリスト

- [ ] 回復性を高めるマルチリージョンデプロイ
- [ ] 認証にマネージド ID を使用 (キー不要)
- [ ] 監視に Application Insights を使用
- [ ] コスト予算とアラートを構成
- [ ] セキュリティスキャンを有効化
- [ ] CI/CD パイプライン統合
- [ ] ディザスターリカバリ計画

---

## 🏗️ アーキテクチャパターン

### パターン1：マイクロサービス型 AI

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### パターン2：イベント駆動型 AI

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 セキュリティのベストプラクティス

```bicep
// Illustrative properties from different resources, NOT a standalone Bicep file.
// Attach identity to the application host:
identity: {
  type: 'SystemAssigned'
}

// AI account properties (also require private endpoints, DNS and app connectivity):
properties: {
  publicNetworkAccess: 'Disabled'
  networkAcls: {
    defaultAction: 'Deny'
  }
}
```

---

## 💰 コスト最適化

| 戦略 | 主な制約 |
|----------|---------|
| ゼロへのスケール (Container Apps) | 適切なトリガーが必要です。他のサービスでは引き続きコストが発生します |
| 開発環境では従量課金プランを使用 | 選択したサービスの料金とワークロードを比較 |
| スケジュールに基づくスケーリング | サポート対象のインフラストラクチャを通じたスケール/自動化 |
| 予約/プロビジョニング済み容量 | サポートされている場合に限ります。契約によってアイドル時のコストが増加する可能性があります |

以下を使用してください： [予算リソースの完全なパターン](production-ai-practices.md#2-cost-monitoring-and-budgets) 有効な開始日、課金スコープ、受信者、権限を設定します。予算はアラートを送信しますが、支出に上限を設けるものではありません。節約額は実測された使用率に左右され、一定の割合が保証されるものではありません。

---

## 📊 監視の設定

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 ナビゲーション

| 方向 | 章 |
|-----------|---------|
| <strong>前へ</strong> | [第7章：トラブルシューティング](../chapter-07-troubleshooting/README.md) |
| <strong>コース修了</strong> | [コースホーム](../../README.md) |

---

## 📖 関連リソース

- [AI エージェントガイド](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [マルチエージェントソリューション](../chapter-05-multi-agent/README.md)
- [マイクロサービスの例](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->