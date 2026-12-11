# AZD For Beginners への貢献

AZD For Beginners コースへの貢献にご関心をお寄せいただき、ありがとうございます！このドキュメントでは、コントリビューター向けのガイドラインと情報を提供します。

## 貢献方法

### 問題の報告

バグや誤りを見つけた場合、または改善案がある場合：

1. <strong>既存の問題を確認する</strong>: 重複を避けるため、[既存の問題](https://github.com/microsoft/azd-for-beginners/issues)を検索します
2. <strong>新しい問題を作成する</strong>: 適切な問題テンプレートを使用します
3. <strong>詳細を提供する</strong>: 再現手順、期待される動作、該当する場合はスクリーンショットを含めます

### 変更の提案

1. <strong>リポジトリをフォークする</strong>: プロジェクトをご自身のフォークとして作成します
2. <strong>ブランチを作成する</strong>: 変更用の機能ブランチを作成します
3. <strong>変更を加える</strong>: コーディングおよびドキュメントの標準に従います
4. <strong>変更をテストする</strong>: すべてのリンクが機能し、コンテンツが正しく表示されることを確認します
5. <strong>プルリクエストを送信する</strong>: 変更内容を明確に説明します

### 貢献の種類

以下のような貢献を歓迎します：

#### コンテンツの改善
- 誤字、文法、書式の問題を修正する
- 既存のドキュメントをより分かりやすくする
- 古くなった情報を更新する
- 不足している説明や背景情報を追加する

#### 新しい例
- 実際のデプロイシナリオを追加する
- 一般的なユースケース向けの新しい AZD テンプレートを作成する
- 追加のコードサンプルや演習を提供する

#### 翻訳のサポート
- 既存の翻訳の維持に協力する
- 翻訳の品質を改善する
- 新しいコンテンツの翻訳を追加する

#### バグ報告
- 壊れたリンクや誤ったコード例を報告する
- ドキュメントの不整合を特定する
- アクセシビリティの問題を指摘する

## 貢献ガイドライン

### ドキュメントの標準

- 明確で初心者にも分かりやすい言葉を使う
- 学習目標と成果を含める
- 期待される出力を示した手順を順を追って提供する
- 関連コンテンツへのナビゲーションリンクを追加する
- 一貫した書式と Markdown スタイルを使う

### コード例

- すべてのコード例がテスト済みで、正常に動作することを確認する
- 重要な概念を説明するコメントを含める
- Azure および AZD のベストプラクティスに従う
- 該当する場合は期待される出力を示す

### 英語ドキュメントの検証

リポジトリのルートから、既存の開発要件をインストールして、次を実行します：

```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s .github/scripts -p "test_*.py"
python .github/scripts/check_links.py
python -m mkdocs build --strict --config-file workshop/mkdocs.yml
```

オフラインリンクチェッカーは、英語の Markdown/HTML パス、見出し、明示的なアンカー、空のリンクプレースホルダーを確認します。生成された `translations/` と `translated_images/`（これらのディレクトリへのリンクを含む）は対象外です。外部ウェブサイトへのアクセスや Azure デプロイの検証は行いません。別途ネットワークチェックを行うには、`--json <report-path>` を使って失敗項目と外部 URL の一覧をエクスポートします。技術的な手順を変更する際は、現在のアップストリームコマンドとサンプルの前提条件を確認し、テスト済みのアプリケーションと設計図を区別してください。

### コミットメッセージ

明確で内容が伝わるコミットメッセージを使用してください：
- `docs: fix typo in installation guide`
- `feat: add new container app example`
- `fix: correct broken link in chapter 2`

## 行動規範

誰もが歓迎され、包括的なコミュニティを維持するため、[行動規範](CODE_OF_CONDUCT.md)をお読みになり、遵守してください。

## ヘルプを得る

- <strong>質問</strong>: [GitHub の問題](https://github.com/microsoft/AZD-for-beginners/issues)を検索するか、新しく作成してください
- <strong>コミュニティ</strong>: [Azure Discord](https://discord.gg/microsoft-azure)に参加してください
- <strong>ドキュメント</strong>: [Azure Developer CLI のドキュメント](https://learn.microsoft.com/azure/developer/azure-developer-cli/)を確認してください

## ライセンス

このリポジトリに貢献することで、あなたの貢献が[MIT License](../../LICENSE)の下でライセンスされることに同意したものとみなされます。

---

AZD For Beginners をコミュニティにとってより良い学習リソースにするため、ご協力いただきありがとうございます！

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->