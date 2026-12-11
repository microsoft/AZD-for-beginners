# 7. まとめと次のステップ

> [!TIP]
> <strong>主なポイント</strong>

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. 達成したこと

おめでとうございます！このワークショップでは、次のことを達成しました。

| モジュール | 達成したこと |
|:---|:---|
| **モジュール 1** | Azure Developer CLI を知り、AI テンプレートを選択した |
| **モジュール 2** | 完全な AI エージェント ソリューションをデプロイして検証した |
| **モジュール 3** | テンプレートを分解して、そのアーキテクチャを理解した |
| **モジュール 4** | `azure.yaml` の構成とライフサイクル フックを調べた |
| **モジュール 5** | 独自のシナリオに合わせてテンプレートをカスタマイズした |
| **モジュール 6** | インフラストラクチャを安全に削除し、リソースを管理した |

---

## 2. 習得した重要な概念

### Azure Developer CLI (azd)
- `azd init` - テンプレートからプロジェクトを初期化する
- `azd up` - 1 つのコマンドでプロビジョニングとデプロイを行う
- `azd env` - 環境変数を管理する
- `azd down` - リソースを安全にクリーンアップする

### AZD テンプレートの構造
- `azure.yaml` - 構成とデプロイのフック
- `infra/` - Bicep による Infrastructure as Code
- `src/` - アプリケーションのソース コード
- `scripts/` - 自動化とセットアップのスクリプト

### Microsoft Foundry の機能
- インテリジェント アシスタント向けの AI Agent Service
- 知識検索のための File Search と Azure AI Search
- 組み込みのトレース、監視、評価
- AI の安全性検証のためのレッドチーミング

---

## 3. 学習を続ける

### 次のステップとしておすすめ

| 学習パス | リソース | 所要時間 |
|:---|:---|:---|
| <strong>コースを完了する</strong> | [AZD 初心者向けカリキュラム](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | 自分のペースで |
| <strong>別のテンプレートを試す</strong> | [Microsoft Foundry テンプレート](https://ai.azure.com/templates) | 1-2 時間 |
| <strong>詳しく学ぶ</strong> | [Azure Developer CLI のドキュメント](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | 継続的 |
| <strong>コミュニティ</strong> | [Azure Discord](https://aka.ms/foundry/discord) | 今すぐ参加！ |

### 次に試すおすすめのテンプレート

1. **[AI チャットを始める](https://github.com/Azure-Samples/get-started-with-ai-chat)** - 独自のデータを使った基本的なチャット
2. **[Azure Search OpenAI デモ](https://github.com/Azure-Samples/azure-search-openai-demo)** - 高度な RAG パターン
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - エンタープライズ向け小売シナリオ

---

## 4. ワークショップの課題

スキルを試してみませんか？次の課題に挑戦してみましょう。

| 課題 | 説明 | 難易度 |
|:---|:---|:---|
| **1. マルチエージェントのシナリオ** | 別の業界（医療、金融など）向けにデプロイしてカスタマイズする | ⭐⭐ |
| **2. カスタム ナレッジ ベース** | 独自のデータ ファイルを追加し、カスタム検索インデックスを作成する | ⭐⭐⭐ |
| **3. 本番環境へのデプロイ** | `azd pipeline config` を使って GitHub Actions で CI/CD を設定する | ⭐⭐⭐⭐ |

---

## 5. フィードバックを共有する

フィードバックは、このワークショップの改善に役立ちます！

- **GitHub Issues**: [フィードバックを投稿](https://github.com/microsoft/azd-for-beginners/issues) - `Workshop` のタグを付けてください
- **Discord**: [Microsoft Foundry Discord](https://aka.ms/foundry/discord) に参加 - `#get-help` に投稿してください
- <strong>コントリビューション</strong>: プルリクエストを送信して、ワークショップの改善にご協力ください！

---

## ありがとうございました！🎉

AZD for AI Developers Workshop を修了いただき、ありがとうございます。この体験を通じて、Azure 上で AI アプリケーションを構築およびデプロイするためのスキルと自信を身につけていただけたことを願っています。

**これからも構築と学習を続け、Azure AI 開発者コミュニティへようこそ！**

---

| | |
|:---|:---|
| **📚 コースのホーム** | [AZD 初心者向け](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 ドキュメント** | [Azure Developer CLI のドキュメント](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ AI テンプレート** | [Microsoft Foundry テンプレート](https://ai.azure.com/templates) |
| **💬 コミュニティ** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->