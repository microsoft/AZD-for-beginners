# 学習ガイド - 総合的な学習目標

<strong>学習パスのナビゲーション</strong>
- **📚 コースホーム**: [初心者向け AZD](../README.md)
- **📖 学習を始める**: [第1章：基礎とクイックスタート](../README.md#-chapter-1-foundation--quick-start)
- **🎯 進捗の追跡**: [コースの修了](../README.md#-course-completion--certification)

## はじめに

この総合学習ガイドでは、Azure Developer CLI の習得に役立つよう、体系的な学習目標、重要な概念、演習、評価教材を紹介します (azd)。このガイドを使って進捗を確認し、重要なトピックをすべて学習したことを確かめてください。

## 学習目標

この学習ガイドを完了すると、次のことができるようになります。
- Azure Developer CLI の基礎概念と応用概念をすべて習得する
- Azure アプリケーションのデプロイと管理に関する実践的なスキルを身につける
- デプロイのトラブルシューティングと最適化に自信を持つ
- 本番環境に対応したデプロイ手法とセキュリティ上の考慮事項を理解する

## 学習成果

この学習ガイドのすべてのセクションを完了すると、次のことができるようになります。
- azd を使用して、アプリケーションのアーキテクチャ全体を設計、デプロイ、管理する
- 包括的な監視、セキュリティ、コスト最適化の戦略を実装する
- 複雑なデプロイの問題を自力でトラブルシューティングする
- カスタムテンプレートを作成し、azd コミュニティに貢献する

## 8章構成の学習構造

このガイドとともに [日付入りのサンプル検証記録](../examples/VALIDATION.md) を使用してください。
このガイドの12月時点のベースラインは **azd 1.40.2**; であり、Foundry バンドルの
**最低要件である1.37.0** は、最新版を示すものではありません。スモークテストとは、実行中のサービスのヘルス応答などを確認する簡単なテストです。ビルドが成功しただけでは、サービスがデプロイされ、動作することの証明にはなりません。
ビルドが成功しただけでは、サービスがデプロイされ、動作することの証明にはなりません。
—

まずは [ローカルアプリケーションの学習パス](../examples/README.md#recommended-learning-path).
から始めてください。保存済みの API
キーや実際の顧客データではなく、生成された入力と Microsoft Entra ID 認証を使用してください。リテールのスキャフォールドと外部プロジェクトには、それぞれ異なる実装、パッケージネットワーク、デプロイ上の制限があります。すべての例が変更なしで実行できると想定せず、記録された証拠に基づいて演習を選んでください。
それぞれ異なる実装、パッケージネットワーク、デプロイ上の制限があります。記録された証拠に基づいて演習を選び、
すべての例が変更なしで実行できると想定しないでください。
—

### 第1章：基礎とクイックスタート (第1週)
<strong>所要時間</strong>: 初回デプロイを含めて75～120分 | <strong>難易度</strong>: ⭐

#### 学習目標
- Azure Developer CLI の中核となる概念と用語を理解する
- 開発環境に AZD を正しくインストールして構成する
- 既存のテンプレートを使って最初のアプリケーションをデプロイする
- AZD のコマンドラインインターフェイスを効果的に操作する

#### 習得すべき重要な概念
- AZD プロジェクトの構造と構成要素 (azure.yaml、infra/, src/)
- テンプレートベースのデプロイワークフロー
- 環境構成の基礎
- リソースグループとサブスクリプションの管理

#### 実践演習
1. <strong>インストールの確認</strong>: AZD をインストールし、次のコマンドで確認する `azd version`
2. <strong>初回デプロイ</strong>: 次をデプロイする [ローカル Flask API](../../../examples/container-app/simple-flask-api) をデプロイし、ヘルス応答と CRUD 応答を確認してください。アーカイブ済みの todo テンプレートから始めないでください
3. <strong>環境のセットアップ</strong>: 最初の環境変数を構成する
4. <strong>リソースの確認</strong>: Azure Portal でデプロイ済みリソースを確認する
5. <strong>開発環境</strong>: 次を確認する `azd version` 内の [開発コンテナー](../docs/chapter-01-foundation/dev-containers.md)。イメージのビルド成功と、作成後のセットアップおよび対話型の起動を区別してください
6. <strong>クリーンアップの確認</strong>: 次を確認する `azd down` 対象の環境について、リソースが消去されることを確認してください。再利用しているプロジェクトを自動的に完全消去または削除しないでください

#### 理解度確認の質問
- AZD プロジェクトの中核となる構成要素は何ですか？
- テンプレートから新しいプロジェクトを初期化するにはどうすればよいですか？
- 次の違いは何ですか？ `azd up` と `azd deploy`?
- AZD で複数の環境を管理するにはどうすればよいですか？

---

### 第2章：AIファースト開発 (第2週)
<strong>所要時間</strong>: ワークショップを含めて4～5時間 | <strong>難易度</strong>: ⭐⭐

#### 学習目標
- Microsoft Foundry サービスを AZD ワークフローに統合する
- 一般提供 (GA) の `microsoft.foundry` バンドルを AZD 1.37.0 以降で使用して、ホステッドエージェントを開発する
- AI 搭載アプリケーションをデプロイして構成する
- RAG（ (検索拡張生成) ）の実装パターンを理解する
- AI モデルのデプロイとスケーリングを管理する

#### 習得すべき重要な概念
- Microsoft Foundry Models サービスの統合と API 管理
- AI Search の構成とベクトルインデックス作成
- モデルのデプロイ戦略とキャパシティプランニング
- AI アプリケーションの監視とパフォーマンス最適化
- ローカルの Agent Inspector とクラウドトレース、ソースコードのデプロイ、バージョン管理下の評価アセットの違い

#### 実践演習
1. <strong>パスワードレスチャット</strong>: 次の手順に従ってください： [ローカルチャット CLI](../../../examples/azure-openai-chat) 専用リソースをプロビジョニングし、合成応答と会話履歴を確認する
2. **オプションの RAG プロジェクト**: 次を確認してください： [Search + OpenAI のデプロイ計画](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) 生成したドキュメントをインデックス化する前に確認してください。バックエンドのイメージビルドだけでは、アプリケーション全体が動作するとは保証されません
3. <strong>モデルの構成</strong>: 用途の異なる複数の AI モデルをセットアップする
4. **AI の監視**: AI ワークロード向けに Application Insights を実装する
5. **GA のホステッドエージェント**: 次の手順に従ってください： [ホステッドエージェントのチュートリアル](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)。ローカルとクラウドの応答を比較し、評価結果を確認して、クリーンアップの所有者を確認してください

#### 理解度確認の質問
- AZD テンプレートで Microsoft Foundry Models サービスを構成するにはどうすればよいですか？
- RAG アーキテクチャの主要な構成要素は何ですか？
- AI モデルのキャパシティとスケーリングを管理するにはどうすればよいですか？
- AI アプリケーションでは、どの監視メトリックが重要ですか？
- どの拡張機能が含まれますか？ `microsoft.foundry`また、評価機能はなぜ別途インストールするのですか？
- ローカルエージェントのテストでも Azure のモデル料金が発生するのはなぜですか？
- 既存の Foundry プロジェクトを再利用すると、何が `azd down` 残りますか？
- ローカルのチャット CLI が動作しても、ホステッドエージェントや RAG アプリケーションがデプロイされたことにはならないのはなぜですか？

---

### 第3章：構成と認証 (第3週)
<strong>所要時間</strong>: 統合作業を含めて90～150分 | <strong>難易度</strong>: ⭐⭐

#### 学習目標
- 環境構成と管理の戦略を習得する
- 安全な認証パターンとマネージド ID を実装する
- 適切な命名規則でリソースを整理する
- 複数環境へのデプロイを構成する (開発、ステージング、本番)

#### 習得すべき重要な概念
- 環境階層と構成の優先順位
- マネージド ID とサービスプリンシパルによる認証
- シークレット管理のための Key Vault 統合
- 環境ごとのパラメーター管理

#### 実践演習
1. <strong>複数環境のセットアップ</strong>: 開発、ステージング、本番環境を構成する
2. <strong>セキュリティ構成</strong>: マネージド ID 認証を実装する
3. <strong>シークレット管理</strong>: 機密データ向けに Azure Key Vault を統合する
4. <strong>パラメーター管理</strong>: 環境ごとの構成を作成する

#### 理解度確認の質問
- AZD で異なる環境を構成するにはどうすればよいですか？
- サービスプリンシパルよりマネージド ID を使う利点は何ですか？
- アプリケーションのシークレットを安全に管理するにはどうすればよいですか？
- AZD の構成階層とは何ですか？

---

### 第4章：コードとしてのインフラストラクチャとデプロイ (第4～5週)
<strong>所要時間</strong>: 読了に2～3時間。デプロイ時間は別途見込んでください | <strong>難易度</strong>: ⭐⭐⭐

#### 学習目標
- Bicep インフラストラクチャテンプレートを作成し、カスタマイズする
- 高度なデプロイパターンとワークフローを実装する
- リソースのプロビジョニング戦略を理解する
- スケーラブルなマルチサービスアーキテクチャを設計する

- Azure Container Apps と AZD を使ってコンテナー化されたアプリケーションをデプロイする


#### 習得すべき重要な概念
- Bicep テンプレートの構造とベストプラクティス
- リソースの依存関係とデプロイ順序
- パラメーターファイルとテンプレートのモジュール化
- カスタムフックとデプロイの自動化
- コンテナーアプリのデプロイパターン (クイックスタート、本番環境、マイクロサービス)

#### 実践演習
1. <strong>カスタムテンプレートの作成</strong>: マルチサービスアプリケーションのテンプレートを構築する
2. **Bicep の習得**: モジュール化された再利用可能なインフラストラクチャコンポーネントを作成する
3. <strong>デプロイの自動化</strong>: デプロイ前/デプロイ後のフックを実装する
4. <strong>アーキテクチャ設計</strong>: 複雑なマイクロサービスアーキテクチャをデプロイする
5. <strong>コンテナーアプリのデプロイ</strong>: 次をデプロイする [シンプルな Flask API](../../../examples/container-app/simple-flask-api) と [マイクロサービスアーキテクチャ](../../../examples/container-app/microservices) のサンプルを AZD で使用する

#### 理解度確認の質問
- AZD 用のカスタム Bicep テンプレートを作成するにはどうすればよいですか？
- インフラストラクチャコードを整理するためのベストプラクティスは何ですか？
- テンプレート内のリソース依存関係をどのように処理しますか？
- ダウンタイムなしの更新を実現するデプロイパターンは何ですか？

---

### 第5章：マルチエージェント AI ソリューション (第6～7週)
<strong>所要時間</strong>: 2～3時間 | <strong>難易度</strong>: ⭐⭐⭐⭐

#### 学習目標
- マルチエージェント AI アーキテクチャを設計し、実装する
- エージェント間の連携と通信をオーケストレーションする
- 本番環境への移行前に必要となる実装および監視作業を特定する
- エージェントの専門化とワークフローパターンを理解する
- マルチエージェントソリューションの一部として、コンテナー化されたマイクロサービスを統合する

#### 習得すべき重要な概念
- マルチエージェントアーキテクチャのパターンと設計原則
- エージェントの通信プロトコルとデータフロー
- AI エージェントの負荷分散とスケーリング戦略
- マルチエージェントシステムの本番監視
- コンテナー化環境におけるサービス間通信

#### 実践演習
1. <strong>リテールアーキテクチャのレビュー</strong>: リテールのブループリントを分析し、デプロイ前に実装が必要なアプリケーションコンポーネントを特定する
2. <strong>エージェント設計</strong>: Customer エージェントと Inventory エージェントの動作を実装作業として仕様化する。リテールのコンテナーにはエージェントコードは含まれていません
3. <strong>アーキテクチャのスケーリング</strong>: 負荷分散とフェールオーバーのテストを作成し、テストが用意されていると思い込まない
4. <strong>本番監視</strong>: 監視とアラートの要件を定義する。Application Insights をプロビジョニングしても、アプリケーションが自動的に計測されるわけではありません
5. <strong>マイクロサービスの統合</strong>: 次の [マイクロサービスアーキテクチャ](../../../examples/container-app/microservices) の例を拡張して、エージェントベースのワークフローに対応させる
6. <strong>オプションのモデルスモークテスト</strong>: リテールの [合成推論チェッカー](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) は、別途承認されたプロビジョニングの後に確認してください。4つすべてのデプロイが必要です。また、モデル推論はエージェントのエンドツーエンドテストではありません

#### 理解度確認の質問
- 効果的なマルチエージェント通信パターンを設計するにはどうすればよいですか？
- AI エージェントのワークロードをスケーリングする際の重要な考慮事項は何ですか？
- マルチエージェント AI システムを監視し、デバッグするにはどうすればよいですか？
- AI エージェントの信頼性を確保する本番環境向けパターンは何ですか？

---

### 第6章：デプロイ前の検証と計画 (第8週)
<strong>所要時間</strong>: 読了に2～4時間。調整したラボの追加時間も見込んでください | <strong>難易度</strong>: ⭐⭐

#### 学習目標
- 包括的なキャパシティプランニングとリソース検証を実施する
- コスト効率に優れた Azure SKU を選択する
- 自動化された事前チェックと検証を実装する
- コスト最適化戦略を使ってデプロイを計画する

#### 習得すべき重要な概念
- Azure リソースのクォータと容量制限
- SKU の選択基準とコスト最適化
- 自動検証スクリプトとテスト
- デプロイ計画とリスク評価

#### 実践演習
1. <strong>キャパシティ分析</strong>: アプリケーションのリソース要件を分析する
2. **SKU の最適化**: 費用対効果の高いサービスレベルを比較して選択する
3. <strong>検証の自動化</strong>: デプロイ前チェックのスクリプトを実装する
4. <strong>コスト計画</strong>: デプロイのコスト見積もりと予算を作成する

#### 理解度確認の質問
- デプロイ前に Azure のキャパシティを検証するにはどうすればよいですか？
- SKU の選択に影響する要因は何ですか？
- デプロイ前の検証を自動化するにはどうすればよいですか？
- デプロイコストの最適化に役立つ戦略は何ですか？
- ARM の検証と利用可能なモデルクォータに問題がなくても、サービスによってプロビジョニングが拒否されることがあるのはなぜですか？
- Azure からキャパシティ不足ではなくアカウントレベルのプロビジョニング制限が報告された場合、どうすべきですか？

---

### 第7章：トラブルシューティングとデバッグ (第9週)
<strong>所要時間</strong>: 1～1.5時間 | <strong>難易度</strong>: ⭐⭐

#### 学習目標
- AZD デプロイの体系的なデバッグ手法を身につける
- よくあるデプロイと構成の問題を解決する
- AI 固有の問題とパフォーマンスの問題をデバッグする
- 問題を事前に検出するため、監視とアラートを実装する

#### 習得すべき重要な概念
- 診断手法とログ記録の戦略
- よくある失敗パターンとその解決策
- パフォーマンスの監視と最適化
- インシデント対応と復旧手順

#### 実践演習
1. <strong>診断スキル</strong>: 意図的に壊したデプロイで練習する
2. <strong>ログ分析</strong>: Azure Monitor と Application Insights を効果的に使用する
3. <strong>パフォーマンスチューニング</strong>: パフォーマンスの遅いアプリケーションを最適化する
4. <strong>復旧手順</strong>: バックアップとディザスターリカバリーを実装する
5. <strong>安全な障害処理</strong>: 機密性の高い診断情報を伏せてください。サービス側のプロビジョニング制限がある場合は、ID、リージョン、API を変更して回避しようとせず、作業を中止して Azure サポートに連絡してください

#### 理解度確認の質問
- AZD デプロイで最もよくある失敗は何ですか？
- 認証とアクセス許可の問題をデバッグするにはどうすればよいですか？
- 本番環境の問題を防ぐのに役立つ監視戦略は何ですか？
- Azure でアプリケーションのパフォーマンスを最適化するにはどうすればよいですか？

---

### 第8章：本番環境とエンタープライズ向けパターン (第10～11週)
<strong>所要時間</strong>: 2～3時間 | <strong>難易度</strong>: ⭐⭐⭐⭐

#### 学習目標
- エンタープライズグレードのデプロイ戦略を実装する
- セキュリティパターンとコンプライアンスフレームワークを設計する
- 監視、ガバナンス、コスト管理を確立する
- スケーラブルな CI/と AZD 統合を備えた CD パイプラインを作成する
- 本番環境のコンテナーアプリのデプロイにベストプラクティスを適用する (セキュリティ、監視、コスト、CI/と CD)

#### 習得すべき重要な概念
- エンタープライズのセキュリティとコンプライアンス要件
- ガバナンスフレームワークとポリシーの実装
- 高度な監視とコスト管理
- CI/と CD の統合および自動デプロイパイプライン
- コンテナー化ワークロード向けのブルーグリーンデプロイとカナリアデプロイの戦略

#### 実践演習
1. <strong>エンタープライズセキュリティ</strong>: 包括的なセキュリティパターンを実装する
2. <strong>ガバナンスフレームワーク</strong>: Azure Policy とリソース管理をセットアップする
3. <strong>高度な監視</strong>: ダッシュボードと自動アラートを作成する
4. **CI/と CD の統合**: 自動デプロイパイプラインを構築する
5. **本番環境向け Container Apps**: セキュリティ、監視、コスト最適化を適用する [マイクロサービス アーキテクチャ](../../../examples/container-app/microservices) の例

#### 評価問題
- AZD デプロイでエンタープライズ セキュリティをどのように実装しますか？
- コンプライアンスとコスト管理を確実にするガバナンス パターンは何ですか？
- 本番システム向けにスケーラブルな監視をどのように設計しますか？
- どのような CI/CD パターンが AZD ワークフローに最適ですか？

#### 学習目標
- Azure Developer CLI の基本と主要な概念を理解する
- 開発環境に azd を正常にインストールして構成する
- 既存のテンプレートを使って初回のデプロイを完了する
- azd プロジェクトの構造を把握し、主要なコンポーネントを理解する

#### 習得すべき主要概念
- テンプレート、環境、サービス
- azure.yaml の構成構造
- azd の基本コマンド (init、up、down、deploy)
- Infrastructure as Code の原則
- Azure の認証と認可

#### 演習

**演習 1.1：インストールとセットアップ**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**演習 1.2：初回デプロイ**
```text
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
```

**演習 1.3：プロジェクト構造の分析**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### 自己評価問題
1. azd アーキテクチャの主要な3つの概念は何ですか？
2. azure.yaml ファイルの目的は何ですか？
3. 環境は異なるデプロイ先の管理にどのように役立ちますか？
4. azd ではどのような認証方法を使用できますか？
5. 初めて実行すると、何が起こりますか `azd up` ？

---

## 進捗状況の追跡と評価の枠組み
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**演習 2.2：高度な構成**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**演習 2.3：セキュリティ構成**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### 自己評価問題
1. azd は環境変数の優先順位をどのように処理しますか？
2. デプロイ フックとは何ですか？また、どのような場合に使用すべきですか？
3. 環境ごとに異なる SKU をどのように構成しますか？
4. 認証方法の違いによるセキュリティ上の影響は何ですか？
5. シークレットや機密性の高い構成データをどのように管理しますか？

### モジュール 3：デプロイとプロビジョニング (第4週)

#### 学習目標
- デプロイ ワークフローとベスト プラクティスを習得する
- Bicep テンプレートによる Infrastructure as Code を理解する
- 複雑なマルチサービス アーキテクチャを実装する
- デプロイのパフォーマンスと信頼性を最適化する

#### 習得すべき主要概念
- Bicep テンプレートの構造とモジュール
- リソースの依存関係と順序
- デプロイ戦略 (ブルーグリーン、ローリング アップデート)
- マルチリージョン デプロイ
- データベースの移行とデータ管理

#### 演習

**演習 3.1：カスタム インフラストラクチャ**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**演習 3.2：マルチサービス アプリケーション**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**演習 3.3：データベース統合**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### 自己評価問題
1. ARM テンプレートより Bicep を使用する利点は何ですか？
2. azd デプロイでデータベースの移行をどのように処理しますか？
3. ダウンタイムなしのデプロイにはどのような戦略がありますか？
4. サービス間の依存関係をどのように管理しますか？
5. マルチリージョン デプロイで考慮すべきことは何ですか？

### モジュール 4：デプロイ前の検証 (第5週)

#### 学習目標
- 包括的なデプロイ前チェックを実装する
- キャパシティ プランニングとリソース検証を習得する
- SKU の選択とコスト最適化を理解する
- 自動検証パイプラインを構築する

#### 習得すべき主要概念
- Azure リソースのクォータと上限
- SKU の選択基準とコストへの影響
- 自動検証スクリプトとツール
- キャパシティ プランニングの方法論
- パフォーマンス テストと最適化

#### 演習

**演習 4.1：キャパシティ プランニング**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**演習 4.2：デプロイ前検証**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**演習 4.3：SKU の最適化**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### 自己評価問題
1. SKU の選択では、どのような要素を考慮すべきですか？
2. デプロイ前に Azure リソースの利用可能性をどのように検証しますか？
3. デプロイ前チェック システムの主要な構成要素は何ですか？
4. デプロイ コストをどのように見積もり、管理しますか？
5. キャパシティ プランニングにはどのような監視が不可欠ですか？

### モジュール 5：トラブルシューティングとデバッグ (第6週)

#### 学習目標
- 体系的なトラブルシューティング手法を習得する
- 複雑なデプロイの問題をデバッグする専門知識を身につける
- 包括的な監視とアラートを実装する
- インシデント対応と復旧の手順を構築する

#### 習得すべき主要概念
- よくあるデプロイ失敗のパターン
- ログ分析と相関付けの手法
- パフォーマンス監視と最適化
- セキュリティ インシデントの検出と対応
- 災害復旧と事業継続性

#### 演習

**演習 5.1：トラブルシューティングのシナリオ**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**演習 5.2：監視の実装**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**演習 5.3：インシデント対応**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### 自己評価問題
1. azd デプロイのトラブルシューティングにおける体系的なアプローチとは何ですか？
2. 複数のサービスやリソースにわたるログをどのように相関付けますか？
3. 問題の早期検出に最も重要な監視メトリックは何ですか？
4. 効果的な災害復旧手順をどのように実装しますか？
5. インシデント対応計画の主要な構成要素は何ですか？

### モジュール 6：応用トピックとベスト プラクティス (第7～8週)

#### 学習目標
- エンタープライズ グレードのデプロイ パターンを実装する
- CI/CD の統合と自動化を習得する
- カスタム テンプレートを開発し、コミュニティに貢献する
- 高度なセキュリティ要件とコンプライアンス要件を理解する

#### 習得すべき主要概念
- CI/CD パイプラインの統合パターン
- カスタム テンプレートの開発と配布
- エンタープライズ ガバナンスとコンプライアンス
- 高度なネットワークとセキュリティの構成
- パフォーマンス最適化とコスト管理

#### 演習

**演習 6.1：CI/CD の統合**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**演習 6.2：カスタム テンプレートの開発**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**演習 6.3：エンタープライズ環境への導入**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### 自己評価問題
1. 既存の CI/CD ワークフローに azd をどのように統合しますか？
2. カスタム テンプレートの開発で重要な考慮事項は何ですか？
3. azd デプロイでガバナンスとコンプライアンスをどのように実装しますか？
4. エンタープライズ規模のデプロイにおけるベスト プラクティスは何ですか？
5. azd コミュニティに効果的に貢献するにはどうすればよいですか？

## 実践プロジェクト

### プロジェクト 1：個人ポートフォリオ Web サイト
<strong>難易度</strong>: 初級  
<strong>期間</strong>: 1～2週間

以下を使用して、個人ポートフォリオ Web サイトを構築し、デプロイします。
- Azure Storage での静的 Web サイト ホスティング
- カスタム ドメインの構成
- グローバル パフォーマンス向け CDN の統合
- 自動デプロイ パイプライン

<strong>成果物</strong>:
- Azure にデプロイされた稼働中の Web サイト
- ポートフォリオのデプロイ用カスタム azd テンプレート
- デプロイ プロセスのドキュメント
- コスト分析と最適化の提案

### プロジェクト 2：タスク管理アプリケーション
<strong>難易度</strong>: 中級  
<strong>期間</strong>: 2～3週間

以下を備えたフルスタックのタスク管理アプリケーションを作成します。
- App Service にデプロイする React フロントエンド
- 認証機能付き Node.js API バックエンド
- 移行機能付き PostgreSQL データベース
- Application Insights による監視

<strong>成果物</strong>:
- ユーザー認証を備えた完全なアプリケーション
- データベース スキーマと移行スクリプト
- 監視ダッシュボードとアラート ルール
- 複数環境へのデプロイ構成

### プロジェクト 3：マイクロサービス型 EC プラットフォーム
<strong>難易度</strong>: 上級  
<strong>期間</strong>: 4～6週間

マイクロサービス ベースの EC プラットフォームを設計し、実装します。
- 複数の API サービス (カタログ、注文、決済、ユーザー)
- Service Bus とのメッセージ キュー統合
- パフォーマンス最適化のための Redis キャッシュ
- 包括的なログ記録と監視

<strong>参考例</strong>: 参照： [マイクロサービス アーキテクチャ](../../../examples/container-app/microservices) 2つのサービスを使った学習用サンプルとデプロイ ガイドです。キュー、永続化、認証、決済処理、本番環境向けの強化は、別途プロジェクトで取り組みます。

<strong>成果物</strong>:
- 完全なマイクロサービス アーキテクチャ
- サービス間通信のパターン
- パフォーマンス テストと最適化
- 本番環境に対応したセキュリティ実装

## 評価と認定

### 理解度チェック

各モジュールの終了後に、以下の評価を完了してください。

**モジュール 1 の評価**: 基本概念とインストール
- 主要概念に関する選択式問題
- 実践的なインストールと構成のタスク
- 簡単なデプロイ演習

**モジュール 2 の評価**: 構成と環境
- 環境管理のシナリオ
- 構成のトラブルシューティング演習
- セキュリティ構成の実装

**モジュール 3 の評価**: デプロイとプロビジョニング
- インフラストラクチャ設計の課題
- マルチサービス デプロイのシナリオ
- パフォーマンス最適化の演習

**モジュール 4 の評価**: デプロイ前の検証
- キャパシティ プランニングのケース スタディ
- コスト最適化のシナリオ
- 検証パイプラインの実装

**モジュール 5 の評価**: トラブルシューティングとデバッグ
- 問題診断の演習
- 監視の実装タスク
- インシデント対応のシミュレーション

**モジュール 6 の評価**: 応用トピック
- CI/CD パイプラインの設計
- カスタム テンプレートの開発
- エンタープライズ アーキテクチャのシナリオ

### 最終総合プロジェクト

すべての概念を習得したことを示す完全なソリューションを設計し、実装します。

<strong>要件</strong>:
- 多層アプリケーション アーキテクチャ
- 複数のデプロイ環境
- 包括的な監視とアラート
- セキュリティとコンプライアンスの実装
- コスト最適化とパフォーマンス調整
- 完全なドキュメントと運用手順書

<strong>評価基準</strong>:
- 技術的な実装の品質
- ドキュメントの完全性
- セキュリティとベスト プラクティスの遵守
- パフォーマンスとコストの最適化
- トラブルシューティングと監視の有効性

## 学習リソースと参考資料

### 公式ドキュメント
- [Azure Developer CLI のドキュメント](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Bicep のドキュメント](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)

### コミュニティ リソース
- [AZD テンプレート ギャラリー](https://azure.github.io/awesome-azd/)
- [Azure-Samples GitHub 組織](https://github.com/Azure-Samples)
- [Azure Developer CLI GitHub リポジトリ](https://github.com/Azure/azure-dev)

### 練習環境
- [Azure 無料アカウント](https://azure.microsoft.com/free/)
- [Azure DevOps 無料プラン](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### その他のツール
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Azure Tools Extension Pack](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## 学習スケジュールの推奨案

### フルタイム学習 (8週間)
- **第1～2週**: モジュール 1～2 (入門、構成)
- **第3～4週**: モジュール 3～4 (デプロイ、デプロイ前)
- **第5～6週**: モジュール 5～6 (トラブルシューティング、応用トピック)
- **第7～8週**: 実践プロジェクトと最終評価

### パートタイム学習 (16週間)
- **第1～4週**: モジュール 1 (入門)
- **第5～7週**: モジュール 2 (構成と環境)
- **第8～10週**: モジュール 3 (デプロイとプロビジョニング)
- **第11～12週**: モジュール 4 (デプロイ前の検証)
- **第13～14週**: モジュール 5 (トラブルシューティングとデバッグ)
- **第15～16週**: モジュール 6 (応用トピックと評価)

---

## 進捗状況の追跡と評価の枠組み

### 章の完了チェックリスト

測定可能な成果を確認しながら、各章の進捗を追跡します。

#### 📚 第1章：基礎とクイック スタート
- [ ] <strong>インストール完了</strong>: お使いのプラットフォームに AZD をインストールし、動作を確認した
- [ ] <strong>初回デプロイ</strong>: todo-nodejs-mongo テンプレートのデプロイに成功した
- [ ] <strong>環境のセットアップ</strong>: 最初の環境変数を構成した
- [ ] <strong>リソースの確認</strong>: Azure Portal でデプロイ済みリソースを確認した
- [ ] <strong>コマンドの習得</strong>: AZD の基本コマンドを使いこなせる

#### 🤖 第2章：AI ファーストの開発  
- [ ] **AI テンプレートのデプロイ**: azure-search-openai-demo のデプロイに成功した
- [ ] **RAG の実装**: ドキュメントのインデックス作成と取得を構成した
- [ ] <strong>モデルの構成</strong>: 用途の異なる複数の AI モデルをセットアップした
- [ ] **AI の監視**: AI ワークロード向けに Application Insights を実装した
- [ ] <strong>パフォーマンスの最適化</strong>: AI アプリケーションのパフォーマンスを調整した

#### ⚙️ 第3章：構成と認証
- [ ] <strong>複数環境のセットアップ</strong>: dev、staging、prod 環境を構成した
- [ ] <strong>セキュリティの実装</strong>: マネージド ID 認証をセットアップした
- [ ] <strong>シークレットの管理</strong>: 機密データ用に Azure Key Vault を統合した
- [ ] <strong>パラメーターの管理</strong>: 環境固有の構成を作成した
- [ ] <strong>認証の習得</strong>: セキュアなアクセス パターンを実装した

#### 🏗️ 第4章：Infrastructure as Code とデプロイ
- [ ] **カスタム テンプレートの作成**: マルチサービス アプリケーション テンプレートを構築した
- [ ] **Bicep の習得**: モジュール化された再利用可能なインフラストラクチャ コンポーネントを作成した
- [ ] <strong>デプロイの自動化</strong>: デプロイ前/デプロイ後のフックを実装した
- [ ] <strong>アーキテクチャの設計</strong>: 複雑なマイクロサービス アーキテクチャをデプロイした
- [ ] <strong>テンプレートの最適化</strong>: パフォーマンスとコストを考慮してテンプレートを最適化した

#### 🎯 第5章：マルチエージェント AI ソリューション
- [ ] <strong>小売アーキテクチャのレビュー</strong>: 不足しているアプリケーション コンポーネントを特定し、その実装と検証を計画した
- [ ] <strong>エージェントのカスタマイズ</strong>: Customer エージェントと Inventory エージェントの動作を変更した
- [ ] <strong>アーキテクチャのスケーリング</strong>: 負荷分散と自動スケーリングを実装した
- [ ] <strong>本番環境の監視</strong>: 包括的な監視とアラートをセットアップした
- [ ] <strong>パフォーマンスの調整</strong>: マルチエージェント システムのパフォーマンスを最適化した

#### 🔍 第6章：デプロイ前の検証と計画
- [ ] <strong>容量分析</strong>: アプリケーションのリソース要件を分析
- [ ] **SKU の最適化**: 費用対効果の高いサービス階層を選択
- [ ] <strong>検証の自動化</strong>: デプロイ前チェック用スクリプトを実装
- [ ] <strong>コスト計画</strong>: デプロイ費用の見積もりと予算を作成
- [ ] <strong>リスク評価</strong>: デプロイのリスクを特定して軽減

#### 🚨 第7章：トラブルシューティングとデバッグ
- [ ] <strong>診断スキル</strong>: 意図的に壊されたデプロイのデバッグに成功
- [ ] <strong>ログ分析</strong>: Azure Monitor と Application Insights を効果的に活用
- [ ] <strong>パフォーマンスの調整</strong>: パフォーマンスの低いアプリケーションを最適化
- [ ] <strong>復旧手順</strong>: バックアップとディザスター リカバリーを実装
- [ ] <strong>監視の設定</strong>: プロアクティブな監視とアラートを作成

#### 🏢 第8章：本番環境とエンタープライズのパターン
- [ ] **エンタープライズ セキュリティ**: 包括的なセキュリティ パターンを実装
- [ ] **ガバナンス フレームワーク**: Azure Policy とリソース管理を設定
- [ ] <strong>高度な監視</strong>: ダッシュボードと自動アラートを作成
- [ ] **CI/CD 統合**: 自動デプロイ パイプラインを構築
- [ ] <strong>コンプライアンスの実装</strong>: エンタープライズのコンプライアンス要件を満たす

### 学習のタイムラインとマイルストーン

#### 第1～2週：基礎の構築
- <strong>マイルストーン</strong>: AZD を使用して最初の AI アプリケーションをデプロイ
- <strong>検証</strong>: 公開 URL からアクセスできる稼働中のアプリケーション
- <strong>スキル</strong>: AZD の基本的なワークフローと AI サービスの統合

#### 第3～4週：構成の習得
- <strong>マイルストーン</strong>: セキュアな認証を使用した複数環境へのデプロイ
- <strong>検証</strong>: 同じアプリケーションを dev にデプロイ/ステージング/本番環境
- <strong>スキル</strong>: 環境管理とセキュリティの実装

#### 第5～6週：インフラストラクチャの専門知識
- <strong>マイルストーン</strong>: 複雑なマルチサービス アプリケーション用のカスタム テンプレート
- <strong>検証</strong>: 別のチームメンバーが再利用可能なテンプレートをデプロイ
- <strong>スキル</strong>: Bicep の習得とインフラストラクチャの自動化

#### 第7～8週：高度な AI の実装
- <strong>マイルストーン</strong>: 本番環境に対応したマルチエージェント AI ソリューション
- <strong>検証</strong>: 監視を備え、実環境の負荷を処理するシステム
- <strong>スキル</strong>: マルチエージェントのオーケストレーションとパフォーマンスの最適化

#### 第9～10週：本番環境への準備
- <strong>マイルストーン</strong>: 完全なコンプライアンスを備えたエンタープライズ品質のデプロイ
- <strong>検証</strong>: セキュリティ審査とコスト最適化監査に合格
- <strong>スキル</strong>: ガバナンス、監視、CI/CD 統合

### 評価と認定

#### 知識の検証方法
1. <strong>実践的なデプロイ</strong>: 各章に対応する稼働中のアプリケーション
2. <strong>コードレビュー</strong>: テンプレートと構成の品質評価
3. <strong>問題解決</strong>: トラブルシューティングのシナリオと解決策
4. <strong>ピアティーチング</strong>: 他の学習者に概念を説明
5. <strong>コミュニティへの貢献</strong>: テンプレートや改善点を共有

#### 専門能力開発の成果
- **ポートフォリオ プロジェクト**: 学習用のデプロイとアーキテクチャ演習。本番環境への対応には、別途実装とレビューが必要
- <strong>技術スキル</strong>: 業界標準の AZD および AI デプロイに関する専門知識
- <strong>問題解決能力</strong>: 自立したトラブルシューティングと最適化
- <strong>コミュニティでの評価</strong>: Azure 開発者コミュニティへの積極的な参加
- <strong>キャリアアップ</strong>: クラウドおよび AI 関連職に直接活用できるスキル

#### 成功指標
- <strong>デプロイ成功率</strong>: >デプロイ成功率 95%
- <strong>トラブルシューティング所要時間</strong>: <一般的な問題は30分で解決
- <strong>パフォーマンスの最適化</strong>: コストとパフォーマンスの改善を実証
- <strong>セキュリティレビュー</strong>: 組織の要件に照らして、管理策と残存するギャップを文書化してください。このコースを修了しても、コンプライアンスが認定されるわけではありません
- <strong>知識の共有</strong>: 他の開発者を指導する能力

### 継続的な学習とコミュニティへの参加

#### 最新情報の把握
- **Azure の更新情報**: Azure Developer CLI のリリースノートを確認
- **コミュニティ イベント**: Azure および AI 開発者向けイベントに参加
- <strong>ドキュメント</strong>: コミュニティのドキュメントやサンプルに貢献
- **フィードバック ループ**: コース内容と Azure サービスに関するフィードバックを提供

#### キャリア開発
- **プロフェッショナル ネットワーク**: Azure および AI の専門家とつながる
- <strong>講演の機会</strong>: カンファレンスやミートアップで学んだことを発表
- <strong>オープンソースへの貢献</strong>: AZD のテンプレートやツールに貢献
- <strong>メンタリング</strong>: 他の開発者の AZD 学習を支援

---

**章のナビゲーション:**
- **📚 コースのホーム**: [AZD For Beginners](../README.md)
- **📖 学習を開始**: [第1章：基礎とクイックスタート](../README.md#-chapter-1-foundation--quick-start)
- **🎯 進捗の追跡**: 全8章の包括的な学習システムで、学習の進捗を追跡
- **🤝 コミュニティ**: [Azure Discord](https://discord.gg/microsoft-azure) でサポートを受け、意見交換する

<strong>学習進捗の追跡</strong>: この体系的なガイドを活用し、測定可能な成果と専門能力開発のメリットを得ながら、段階的かつ実践的に学習して Azure Developer CLI を習得しましょう。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->