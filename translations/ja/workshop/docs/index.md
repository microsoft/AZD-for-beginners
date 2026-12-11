# AI開発者向けAZDワークショップ

> ソースのガイダンスは、2026年11月4日にAZD 1.37.2に照らして確認済みです。スクリーンショットはイメージです。サービスの提供状況、ポータルのラベル、テンプレートの既定値は変更される場合があります。

> [!IMPORTANT]  
> **このワークショップには、ローカルブラウザーでプレビューできるワークショップガイドが用意されています。始めるには、MkDocsをインストールしたGitHub Codespaces、開発コンテナー、またはローカルクローンでリポジトリを開き、VS Codeのターミナルがアクティブになるまで待ってから、入力します:**  
> コースのリポジトリのルートから、次をインストールし `requirements-dev.txt`をインストールしてから、次を実行します `python -m mkdocs serve --config-file workshop/mkdocs.yml` フォアグラウンドで実行します。
> **ブラウザーでプレビューページを開くためのポップアップダイアログが表示されます.**

Azure Developer CLIを学ぶ実践型ワークショップへようこそ (AZD) AIアプリケーションのデプロイに焦点を当てています。このワークショップでは、3つのステップでAZDテンプレートの実践的な理解を深めます。

1. <strong>探索</strong> - 自分に合ったテンプレートを見つけます。
1. <strong>デプロイ</strong> - デプロイして、正常に動作することを検証します
1. <strong>カスタマイズ</strong> - 変更を加え、反復して自分に合ったものにします!

このワークショップでは、エンドツーエンドの開発プロセスを効率化できるよう、主要な開発者ツールやワークフローについても学びます。

| | | 
|:---|:---|
| **📚 コースホーム**| [AZD For Beginners](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md)|
| **📖 ドキュメント** | [AIテンプレートを始める](https://learn.microsoft.com/en-us/azure/ai-foundry/how-to/develop/ai-template-get-started)|
| **🛠AIテンプレート** | [Microsoft Foundryテンプレート](https://ai.azure.com/templates) |
|**🚀 次のステップ** | [チャレンジに挑戦](instructions/7-Wrap-up.md#4-workshop-challenge) |
| | |

## ワークショップの概要

**所要時間:** 3～4時間  
**レベル:** 初級～中級  
**前提条件:** Azure、AIの概念、VS Code、コマンドラインツールに関する基本的な知識。

このワークショップは、実際に手を動かしながら学ぶ実践型のワークショップです。演習を完了したら、SecurityとProductivityのベストプラクティスについて学び続けるために、AZD For Beginnersのカリキュラムを確認することをお勧めします。

| 時間| モジュール  | 目的 |
|:---|:---|:---|
| 15分 | はじめに | 概要を把握し、目標を理解する |
| 30分 | AIテンプレートを選択 | 選択肢を確認し、出発点となるテンプレートを選ぶ | 
| 30分 | AIテンプレートを検証 | 既定のソリューションをAzureにデプロイする |
| 30分 | AIテンプレートを分解して理解 | 構造と構成を確認する |
| 30分 | AIテンプレートを構成 | 利用可能な機能を有効にして試す |
| 30分 | AIテンプレートをカスタマイズ | テンプレートをニーズに合わせる |
| 30分 | インフラストラクチャを削除 | リソースをクリーンアップして解放する |
| 15分 | まとめと次のステップ | 学習リソース、ワークショップのチャレンジ |
| | |

## 学習内容

AZDテンプレートを、Microsoft Foundryでのエンドツーエンド開発に役立つさまざまな機能やツールを試せる学習用サンドボックスと考えてください。このワークショップを終える頃には、この分野のさまざまなツールや概念について、直感的に理解できるようになるはずです。

| 概念  | 目的 |
|:---|:---|
| **Azure Developer CLI** | ツールのコマンドとワークフローを理解する|
| **AZDテンプレート**| プロジェクトの構造と構成を理解する|
| **Azure AI Agent**| Microsoft Foundryプロジェクトをプロビジョニングしてデプロイする  |
| **Azure AI Search**| エージェントによるコンテキストエンジニアリングを有効にする |
| <strong>可観測性</strong>| トレース、監視、評価を確認する |
| <strong>レッドチーミング</strong>| 敵対的テストと緩和策を確認する |
| | |

## ワークショップのモジュール

始める準備はできましたか？ワークショップのモジュールを順に進めてください。

- [モジュール1：AIテンプレートを選択](instructions/1-Select-AI-Template.md)
- [モジュール2：AIテンプレートを検証](instructions/2-Validate-AI-Template.md) 
- [モジュール3：AIテンプレートを分解して理解](instructions/3-Deconstruct-AI-Template.md)
- [モジュール4：AIテンプレートを構成](instructions/4-Configure-AI-Template.md)
- [モジュール5：AIテンプレートをカスタマイズ](instructions/5-Customize-AI-Template.md)
- [モジュール6：インフラストラクチャを削除](instructions/6-Teardown-Infrastructure.md)
- [モジュール7：まとめと次のステップ](instructions/7-Wrap-up.md)

## ご意見・ご感想をお寄せください

このリポジトリにIssueを投稿し (タグを付けてください `Workshop`) または [Discord](https://aka.ms/foundry/discord) に参加して、こちらの `#get-help` チャンネルに投稿してください

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->