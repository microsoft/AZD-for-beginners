# 第2章: AIファースト開発

**📚 コース**: [初心者向け AZD](../../README.md) | **⏱️ 所要時間**: ワークショップを含めて4～5時間 | **⭐ 難易度**: 中級

---

## 概要

この章では、Azure Developer CLI と Microsoft Foundry サービスを使用して、AI を活用したアプリケーションをデプロイする方法に焦点を当てます。シンプルな AI チャットアプリから、ツールを備えたインテリジェントエージェントまでを扱います。

> **Foundry GA アップデート (2026-11-09):** `microsoft.foundry` 1.0 バンドルは[一般提供](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)されています。`azd >= 1.37.0` を使用してください。評価機能は引き続き別途インストールが必要です。[ホステッドエージェントのウォークスルー](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)では、ローカルでの Agent Inspector によるテストと、リモートへのコードデプロイについて説明しています。これはドキュメントのレビューであり、実際のデプロイ検証ではありません。オプションのプレビュー機能は、それぞれ独自のステータスを維持します。

## 学習目標

この章を修了すると、次のことができるようになります。
- 事前構築済みの AZD テンプレートを使用して AI アプリケーションをデプロイする
- Microsoft Foundry と AZD の統合について理解する
- GA バンドルをインストールし、ホステッドエージェントのソースを Foundry にデプロイする前にローカルでテストする
- `azure.yaml`、評価アセット、新規プロジェクトと再利用プロジェクトのクリーンアップを確認する
- ツールを備えた AI エージェントを構成し、カスタマイズする
- RAG (検索拡張生成) アプリケーションをデプロイする

---

## 📚 レッスン

| # | レッスン | 説明 | 時間 |
|---|--------|-------------|------|
| 1 | [Microsoft Foundry の統合](microsoft-foundry-integration.md) | GA バンドル、ホステッドエージェントのローカルからクラウドへのワークフロー、評価 | 60 分 |
| 2 | [AI エージェントガイド](agents.md) | ツールを備えたインテリジェントエージェントをデプロイする | 45 分 |
| 3 | [AI モデルのデプロイ](ai-model-deployment.md) | AI モデルをデプロイして構成する | 30 分 |
| 4 | [AI ワークショップラボ](ai-workshop-lab.md) | 実践: テンプレートを調べ、変換を計画する | 2～3 時間 |

---

## 🚀 クイックスタート

新しい空のディレクトリで、いずれかのオプションを選択します。末尾の `.` は現在のディレクトリを初期化します。それ以外の場合、AZD はシェルの作業ディレクトリを変更せずにサブディレクトリを作成できます。

<strong>GA ホステッドエージェントのコードデプロイ手順</strong>では、[ガイド付きウォークスルー](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)から始めてください。AZD 1.37.0 以降、最新の uv、Python 3.13 以降、Foundry のアクセス許可、およびモデルのクォータが必要です。以下の完全なアプリケーションテンプレートは代替手段であり、このウォークスルーの前提条件ではありません。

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

## 🤖 注目の AI テンプレート

| テンプレート | 説明 | サービス |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | 引用付き RAG チャット | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | ツールを備えた AI エージェント | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 基本的な AI チャット | OpenAI + Container Apps |

---

## 💰 コストへの注意

これらは見積もりや上限ではなく、参考範囲です。モデルのトラフィック、Search/コンピューティングの SKU、リージョン、オプション機能によっては、これらの範囲を超えることがあります。プロビジョニングの前に、選択したサンプルの最新の価格ガイダンスを確認してください。

| 環境 | 月額費用の見積もり |
|-------------|----------------------|
| 開発 | $80-150 |
| ステージング | $150-300 |
| 本番 | $300-3,500+ |

**クリーンアップ:** 確定する前に `azd down` を確認してください。新しく作成した Foundry プロジェクトの場合、リソース グループとその中のすべてが削除されます。再利用した Foundry プロジェクトの場合、プロジェクトとエージェントのリソースはそのまま残ります。不要なリソースを個別に削除するには、[ウォークスルーのクリーンアップガイダンス](microsoft-foundry-integration.md#7-clean-up-deliberately)に従ってください。

---

## 🔗 ナビゲーション

| 方向 | 章 |
|-----------|---------|
| <strong>前へ</strong> | [第1章: 基礎](../chapter-01-foundation/README.md) |
| <strong>次へ</strong> | [第3章: 構成](../chapter-03-configuration/README.md) |
| <strong>スキップ先</strong> | [第8章: 本番環境のパターン](../chapter-08-production/README.md) |

---

## 📖 関連リソース

- [AI のトラブルシューティング](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [本番環境での AI の実践](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
