# 第2章：AIファースト開発

**📚 コース**: [AZD初心者向け](../../README.md) | **⏱所要時間**: ワークショップを含めて4～5時間 | **⭐ 難易度**: 中級

---

## 概要

この章では、Azure Developer CLI と Microsoft Foundry サービスを使用した、AI搭載アプリケーションのデプロイに焦点を当てます。シンプルなAIチャットアプリから、ツールを備えたインテリジェントエージェントまでを扱います。

> **Foundry の一般提供開始に関する更新 (2026-11-09):** この `microsoft.foundry` 1.0バンドルは [一般提供されています](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)。使用してください `azd >= 1.37.0`。評価機能は引き続き別途インストールが必要です。その [ホスト型エージェントの手順](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) では、Agent Inspector を使ったローカルテストと、コードのリモートデプロイを扱います。これはドキュメントのレビューであり、実際のデプロイ検証ではありません。オプションのプレビュー機能は、それぞれのステータスが適用されます。

> **検証サンプル (2026-12-10):** 次の [azd 1.40.2 の検証記録](../../examples/VALIDATION.md)
> には、パスワードレスでのローカルチャットCLI推論が含まれています。ただし、これは次の項目の検証にはなりません。
> ホスト型エージェントの手順、評価機能、または完全な外部RAG/エージェントアプリケーション。

## 学習目標

この章を完了すると、次のことができるようになります。
- 事前構築済みのAZDテンプレートを使用してAIアプリケーションをデプロイする
- Microsoft FoundryとAZDの統合について理解する
- GAバンドルをインストールし、ホスト型エージェントをローカルでテストしてから、そのソースをFoundryにデプロイする
- 確認する `azure.yaml`、評価用アセット、および新規プロジェクトと既存プロジェクトのクリーンアップ
- ツールを備えたAIエージェントを構成してカスタマイズする
- RAG (検索拡張生成) アプリケーションをデプロイする

---

## 📚 レッスン

| # | レッスン | 説明 | 時間 |
|---|--------|-------------|------|
| 1 | [Microsoft Foundryとの統合](microsoft-foundry-integration.md) | GAバンドル、ホスト型エージェントのローカルからクラウドへのワークフロー、評価機能 | 60分 |
| 2 | [AIエージェントガイド](agents.md) | ツールを備えたインテリジェントエージェントをデプロイする | 45分 |
| 3 | [AIモデルのデプロイ](ai-model-deployment.md) | AIモデルをデプロイして構成する | 30分 |
| 4 | [AIワークショップラボ](ai-workshop-lab.md) | 実践：テンプレートを調べ、変換計画を立てる | 2～3時間 |

---

## 🚀 クイックスタート

新しい空のディレクトリで、いずれかのオプションを選択します。末尾の `.` は現在のディレクトリを初期化します。これを省略すると、AZDはシェルの作業ディレクトリを変更せずにサブディレクトリを作成できます。

次の **GA対応のホスト型エージェントのコードデプロイ手順**, では、まず [ガイド付き手順](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)を確認してください。AZD 1.37.0以降、最新のuv、Python 3.13以降、Foundryのアクセス許可、およびモデルクォータが必要です。以下の完全なアプリケーションテンプレートは代替手段であり、この手順の前提条件ではありません。

```bash
# Option 1: RAG Chat Application
azd init --template azure-search-openai-demo .
azd up

# Option 2: AI Agents
azd init --template get-started-with-ai-agents .
azd up

# Option 3: Quick Chat App
azd init --template openai-chat-app-quickstart .
azd up
```

---

## 🤖 注目のAIテンプレート

| テンプレート | 説明 | サービス |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | 引用付きのRAGチャット | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | ツールを備えたAIエージェント | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 基本的なAIチャット | OpenAI + Container Apps |

---

## 💰 コストに関する注意

以下は参考価格の範囲であり、見積もりや上限ではありません。モデルのトラフィック、Searchの/コンピューティングSKU、リージョン、オプション機能によっては、この範囲を超える場合があります。プロビジョニングの前に、選択したサンプルの最新の価格ガイダンスを確認してください。

| 環境 | 月額推定コスト |
|-------------|----------------------|
| 開発 | $80-150 |
| ステージング | $150-300 |
| 本番環境 | $300-3,500+ |

**クリーンアップ:** 確認してください `azd down` 確定する前に：新規作成したFoundryプロジェクトの場合、リソースグループとその中のすべてのリソースが削除されます。既存のFoundryプロジェクトを再利用する場合は、プロジェクトとエージェントのリソースはそのまま残ります。不要なリソースを個別に削除するには、次の手順に従ってください。 [手順のクリーンアップガイダンス](microsoft-foundry-integration.md#7-clean-up-deliberately) 。

---

## 🔗 ナビゲーション

| 方向 | 章 |
|-----------|---------|
| <strong>前へ</strong> | [第1章：基礎](../chapter-01-foundation/README.md) |
| <strong>次へ</strong> | [第3章：構成](../chapter-03-configuration/README.md) |
| <strong>スキップ先</strong> | [第8章：本番環境のパターン](../chapter-08-production/README.md) |

---

## 📖 関連リソース

- [AIのトラブルシューティング](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [本番環境でのAIの実践](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->