# 第5章：マルチエージェントAIソリューション

**📚 コース**: [AZD入門](../../README.md) | **⏱️ 所要時間**: 2～3時間 | **⭐ 難易度**: 上級

---

## 概要

この章では、高度なマルチエージェントアーキテクチャのパターン、エージェントのオーケストレーション、本番環境へのデプロイに必要な設計作業について説明します。

> **レビュー範囲:** 章のコマンドに関する説明は、次の内容に照らして確認しました： `azd 1.37.2`
> 11月に。 [12月のサンプル検証](../../examples/VALIDATION.md)
> を使用しており `azd 1.40.2`、小売モデルの呼び出しは、動作するマルチエージェントアプリケーションを保証するものではありません。

## 学習目標

この章を修了すると、次のことができるようになります。
- マルチエージェントアーキテクチャのパターンを理解する
- 連携するAIエージェントシステムをデプロイする
- エージェント間通信を実装する
- 本番環境に移行する前に、実装要件と運用要件を特定する

---

## 📚 レッスン

| # | レッスン | 説明 | 所要時間 |
|---|--------|-------------|------|
| 1 | [マルチエージェントの基礎](multi-agent-basics.md) | ハンズオン：次を使用して、動作するマルチエージェントアプリをデプロイします： `azd up` | 45分 |
| 2 | [調整パターン](../chapter-06-pre-deployment/coordination-patterns.md) | エージェントのオーケストレーション戦略 (は第6章で続きます) | 30分 |
| 3 | [ARMテンプレートのデプロイ](../../examples/retail-multiagent-arm-template/README.md) | インフラストラクチャのひな形と合成モデルのチェック。エージェントアプリケーションは含まれません | プランによる |

> **レッスン1から始めましょう.** この章で唯一、完全なハンズオン形式でデプロイできるレッスンです。レッスン2は第6章にあります (事前デプロイ計画でも共有されているため)、また [リテール・マルチエージェントソリューション](../../examples/retail-scenario.md) はアーキテクチャの設計図であり、1つのコマンドで使えるテンプレートではなく、設計の参考資料です。

---

## 🚀 クイックスタート

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **どの方法?** を使って、動作するサンプルから始めましょう。次を使って `azd init --template` 対話形式で操作するか、 `azd ai agent init` を使って最新のエージェントプロジェクトを採用してください。 `azd ai agent init --template <path-to-azure.yaml>` バージョン要件と評価の移行については、 [AZD AI CLIリファレンス](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) を参照してください。

これらの方法は、それぞれ空のフォルダーで実行してください。GA Foundryワークフローには次が必要です： `azd >= 1.37.0`。この対話型フローでは、調整レッスンにあるカスタムService Busパイプラインは生成されません。ローカルテスト、コードのデプロイ、新規プロジェクトと既存プロジェクトのクリーンアップについては、次の手順に従ってください： [ホステッドエージェントのチュートリアル](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 マルチエージェントアーキテクチャ

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 注目のソリューション：リテール・マルチエージェント

次の [リテール・マルチエージェントソリューション](../../examples/retail-scenario.md) は次のアーキテクチャを提案しています。これらのエージェントは、プレースホルダーの
コンテナーでは実装されていません：
以下のアーキテクチャを提案しています。これらのエージェントは、プレースホルダーのコンテナーでは実装されていません：

- <strong>顧客エージェント</strong>: ユーザーとのやり取りと設定を処理します
- <strong>在庫エージェント</strong>: 在庫と注文処理を管理します
- <strong>オーケストレーター</strong>: エージェント間を調整します
- <strong>共有メモリ</strong>: エージェント間のコンテキスト管理

### 使用するサービス

| サービス | 用途 |
|---------|---------|
| Microsoft Foundry Models | 言語理解 |
| Azure AI Search | 製品カタログ |
| Cosmos DB | エージェントの状態とメモリ |
| Container Apps | エージェントのホスティング |
| Application Insights | 監視 |

---

## 🔗 ナビゲーション

| 方向 | 章 |
|-----------|---------|
| <strong>前へ</strong> | [第4章：インフラストラクチャ](../chapter-04-infrastructure/README.md) |
| <strong>次へ</strong> | [第6章：デプロイ前](../chapter-06-pre-deployment/README.md) |

---

## 📖 関連リソース

- [AIエージェントガイド](../chapter-02-ai-development/agents.md)
- [本番AIの実践](../chapter-08-production/production-ai-practices.md)
- [AIのトラブルシューティング](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->