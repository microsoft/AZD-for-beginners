# 第5章: マルチエージェント AI ソリューション

**📚 コース**: [初心者向け AZD](../../README.md) | **⏱️ 所要時間**: 2-3 時間 | **⭐ 難易度**: 上級

---

## 概要

この章では、複雑なシナリオに対応する高度なマルチエージェント アーキテクチャ パターン、エージェントのオーケストレーション、そして本番環境に対応した AI デプロイについて説明します。

> コマンドに関するガイダンスは、リリース済みの `azd 1.37.2` リファレンスに照らして確認済みです。クラウドへのデプロイは実行していません。

## 学習目標

この章を修了すると、次のことができるようになります。
- マルチエージェント アーキテクチャ パターンを理解する
- 連携する AI エージェント システムをデプロイする
- エージェント間通信を実装する
- 本番環境に対応したマルチエージェント ソリューションを構築する

---

## 📚 レッスン

| # | レッスン | 説明 | 時間 |
|---|--------|-------------|------|
| 1 | [マルチエージェントの基礎](multi-agent-basics.md) | 実践: `azd up` を使って動作するマルチエージェント アプリをデプロイ | 45 分 |
| 2 | [調整パターン](../chapter-06-pre-deployment/coordination-patterns.md) | エージェントのオーケストレーション戦略（第6章に続く） | 30 分 |
| 3 | [ARM テンプレートのデプロイ](../../examples/retail-multiagent-arm-template/README.md) | ワンクリック デプロイの例 | 30 分 |

> **レッスン 1 から始めましょう。** この章で、完全に実践的でデプロイ可能なレッスンはこれだけです。レッスン 2 は第6章にあります（デプロイ前の計画と共通です）。また、[小売業向けマルチエージェント ソリューション](../../examples/retail-scenario.md)はアーキテクチャの青写真であり、設計の参考資料であって、1つのコマンドで使えるテンプレートではありません。

---

## 🚀 クイック スタート

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **どの方法を選ぶべきですか？** 動作するサンプルから始めるには `azd init --template` を使用します。対話形式で進めるには `azd ai agent init` を、既存のエージェント プロジェクトを利用するには `azd ai agent init --template <path-to-azure.yaml>` を使用します。バージョン要件と評価版からの移行については、[AZD AI CLI リファレンス](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions)を参照してください。

これらの方法は、それぞれ別の空のフォルダーで実行してください。GA Foundry ワークフローには `azd >= 1.37.0` が必要です。対話型フローでは、調整レッスンで使用するカスタム Service Bus パイプラインは生成されません。ローカル テスト、コードのデプロイ、新規プロジェクトと再利用プロジェクトのクリーンアップについては、[ホステッド エージェントの手順](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)に従ってください。

---

## 🤖 マルチエージェント アーキテクチャ

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 注目のソリューション: 小売業向けマルチエージェント

[小売業向けマルチエージェント ソリューション](../../examples/retail-scenario.md)では、次の機能を紹介しています。

- **カスタマー エージェント**: ユーザーとのやり取りや好みに対応
- <strong>在庫エージェント</strong>: 在庫と注文処理を管理
- <strong>オーケストレーター</strong>: エージェント間の連携を調整
- <strong>共有メモリ</strong>: エージェント間のコンテキストを管理

### 使用するサービス

| サービス | 目的 |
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
| <strong>前へ</strong> | [第4章: インフラストラクチャ](../chapter-04-infrastructure/README.md) |
| <strong>次へ</strong> | [第6章: デプロイ前](../chapter-06-pre-deployment/README.md) |

---

## 📖 関連リソース

- [AI エージェント ガイド](../chapter-02-ai-development/agents.md)
- [本番環境向け AI のプラクティス](../chapter-08-production/production-ai-practices.md)
- [AI のトラブルシューティング](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->