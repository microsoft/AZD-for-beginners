# 学習ガイド - 包括的な学習目標

<strong>学習パスのナビゲーション</strong>
- **📚 コースホーム**: [初心者向け AZD](../README.md)
- **📖 学習を始める**: [第1章: 基礎とクイックスタート](../README.md#-chapter-1-foundation--quick-start)
- **🎯 進捗状況の追跡**: [コースの修了](../README.md#-course-completion--certification)

## はじめに

この包括的な学習ガイドでは、Azure Developer CLI (azd) を習得するために役立つ、体系的な学習目標、重要な概念、実践演習、評価資料を提供します。このガイドを使って進捗状況を追跡し、すべての必須トピックを網羅したことを確認してください。

## 学習目標

この学習ガイドを完了すると、次のことができるようになります:
- Azure Developer CLI のすべての基礎および高度な概念を習得する
- Azure アプリケーションのデプロイと管理に関する実践的なスキルを身につける
- デプロイのトラブルシューティングと最適化に自信を持って取り組む
- 本番環境に対応したデプロイの実践方法とセキュリティ上の考慮事項を理解する

## 学習成果

この学習ガイドのすべてのセクションを完了すると、次のことができるようになります:
- azd を使ってアプリケーションの完全なアーキテクチャを設計、デプロイ、管理する
- 包括的な監視、セキュリティ、コスト最適化の戦略を実装する
- 複雑なデプロイの問題を独力でトラブルシューティングする
- カスタムテンプレートを作成し、azd コミュニティに貢献する

## 8章構成の学習構造

### 第1章: 基礎とクイックスタート (第1週)
<strong>所要時間</strong>: 30～45分 | <strong>難易度</strong>: ⭐

#### 学習目標
- Azure Developer CLI の中核となる概念と用語を理解する
- 開発プラットフォームに AZD を正常にインストールして構成する
- 既存のテンプレートを使って最初のアプリケーションをデプロイする
- AZD のコマンドライン インターフェイスを効率的に操作する

#### 習得すべき重要な概念
- AZD プロジェクトの構造とコンポーネント (azure.yaml、infra/、src/)
- テンプレートベースのデプロイ ワークフロー
- 環境構成の基礎
- リソース グループとサブスクリプションの管理

#### 実践演習
1. <strong>インストールの確認</strong>: AZD をインストールし、`azd version` で確認する
2. <strong>最初のデプロイ</strong>: todo-nodejs-mongo テンプレートを正常にデプロイする
3. <strong>環境のセットアップ</strong>: 最初の環境変数を構成する
4. <strong>リソースの確認</strong>: Azure Portal でデプロイ済みリソースを確認する

#### 評価問題
- AZD プロジェクトの中核となるコンポーネントは何ですか?
- テンプレートから新しいプロジェクトを初期化するにはどうすればよいですか?
- `azd up` と `azd deploy` の違いは何ですか?
- AZD で複数の環境を管理するにはどうすればよいですか?

---

### 第2章: AI ファーストの開発 (第2週)
<strong>所要時間</strong>: ワークショップを含めて4～5時間 | <strong>難易度</strong>: ⭐⭐

#### 学習目標
- Microsoft Foundry サービスを AZD ワークフローに統合する
- ホステッド エージェント開発で、GA の `microsoft.foundry` バンドルを AZD 1.37.0+ とともに使用する
- AI を活用したアプリケーションをデプロイして構成する
- RAG (検索拡張生成) の実装パターンを理解する
- AI モデルのデプロイとスケーリングを管理する

#### 習得すべき重要な概念
- Microsoft Foundry Models サービスの統合と API 管理
- AI Search の構成とベクトル インデックス作成
- モデルのデプロイ戦略とキャパシティ プランニング
- AI アプリケーションの監視とパフォーマンス最適化
- Local Agent Inspector とクラウド トレースの違い、ソース コードのデプロイ、バージョン管理における評価アセット

#### 実践演習
1. **AI チャットのデプロイ**: azure-search-openai-demo テンプレートをデプロイする
2. **RAG の実装**: ドキュメントのインデックス作成と取得を構成する
3. <strong>モデルの構成</strong>: 用途の異なる複数の AI モデルをセットアップする
4. **AI の監視**: AI ワークロードに Application Insights を実装する
5. **GA ホステッド エージェント**: [ホステッド エージェントのウォークスルー](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)に従い、ローカルとクラウドの応答を比較し、評価結果を確認して、クリーンアップの所有者を確認する

#### 評価問題
- AZD テンプレートで Microsoft Foundry Models サービスを構成するにはどうすればよいですか?
- RAG アーキテクチャの主要なコンポーネントは何ですか?
- AI モデルのキャパシティとスケーリングを管理するにはどうすればよいですか?
- AI アプリケーションにとって重要な監視メトリックは何ですか?
- `microsoft.foundry` に含まれる拡張機能はどれですか? 評価機能が別途インストールされるのはなぜですか?
- ローカル エージェントのテストでも Azure モデルの料金が発生するのはなぜですか?
- 既存の Foundry プロジェクトを再利用すると、`azd down` によって何が残されますか?

---

### 第3章: 構成と認証 (第3週)
<strong>所要時間</strong>: 45～60分 | <strong>難易度</strong>: ⭐⭐

#### 学習目標
- 環境の構成と管理戦略を習得する
- 安全な認証パターンとマネージド ID を実装する
- 適切な命名規則でリソースを整理する
- 複数環境へのデプロイ (dev、staging、prod) を構成する

#### 習得すべき重要な概念
- 環境の階層と構成の優先順位
- マネージド ID とサービス プリンシパル認証
- シークレット管理のための Key Vault 統合
- 環境固有のパラメーター管理

#### 実践演習
1. <strong>複数環境のセットアップ</strong>: dev、staging、prod 環境を構成する
2. <strong>セキュリティの構成</strong>: マネージド ID 認証を実装する
3. <strong>シークレット管理</strong>: 機密データのために Azure Key Vault を統合する
4. <strong>パラメーター管理</strong>: 環境固有の構成を作成する

#### 評価問題
- AZD で異なる環境を構成するにはどうすればよいですか?
- サービス プリンシパルよりもマネージド ID を使用する利点は何ですか?
- アプリケーションのシークレットを安全に管理するにはどうすればよいですか?
- AZD の構成階層とは何ですか?

---

### 第4章: Infrastructure as Code とデプロイ (第4～5週)
<strong>所要時間</strong>: 1～1.5時間 | <strong>難易度</strong>: ⭐⭐⭐

#### 学習目標
- Bicep インフラストラクチャ テンプレートを作成してカスタマイズする
- 高度なデプロイ パターンとワークフローを実装する
- リソースのプロビジョニング戦略を理解する
- スケーラブルなマルチサービス アーキテクチャを設計する

- Azure Container Apps と AZD を使ってコンテナー化されたアプリケーションをデプロイする


#### 習得すべき重要な概念
- Bicep テンプレートの構造とベスト プラクティス
- リソースの依存関係とデプロイ順序
- パラメーター ファイルとテンプレートのモジュール化
- カスタム フックとデプロイの自動化
- コンテナー アプリのデプロイ パターン (クイックスタート、本番環境、マイクロサービス)

#### 実践演習
1. **カスタム テンプレートの作成**: マルチサービス アプリケーション テンプレートを構築する
2. **Bicep の習得**: モジュール化された再利用可能なインフラストラクチャ コンポーネントを作成する
3. <strong>デプロイの自動化</strong>: デプロイ前後のフックを実装する
4. <strong>アーキテクチャの設計</strong>: 複雑なマイクロサービス アーキテクチャをデプロイする
5. **コンテナー アプリのデプロイ**: [Simple Flask API](../../../examples/container-app/simple-flask-api) と [Microservices Architecture](../../../examples/container-app/microservices) の例を AZD でデプロイする

#### 評価問題
- AZD 用のカスタム Bicep テンプレートを作成するにはどうすればよいですか?
- インフラストラクチャ コードを整理するためのベスト プラクティスは何ですか?
- テンプレート内のリソースの依存関係をどのように処理しますか?
- ダウンタイムなしの更新をサポートするデプロイ パターンは何ですか?

---

### 第5章: マルチエージェント AI ソリューション (第6～7週)
<strong>所要時間</strong>: 2～3時間 | <strong>難易度</strong>: ⭐⭐⭐⭐

#### 学習目標
- マルチエージェント AI アーキテクチャを設計して実装する
- エージェント間の連携と通信をオーケストレーションする
- 監視機能を備えた本番環境対応の AI ソリューションをデプロイする
- エージェントの専門化とワークフロー パターンを理解する
- マルチエージェント ソリューションの一部として、コンテナー化されたマイクロサービスを統合する

#### 習得すべき重要な概念
- マルチエージェント アーキテクチャのパターンと設計原則
- エージェントの通信プロトコルとデータ フロー
- AI エージェントの負荷分散とスケーリング戦略
- マルチエージェント システムの本番環境監視
- コンテナー化された環境でのサービス間通信

#### 実践演習
1. <strong>小売アーキテクチャのレビュー</strong>: 小売のブループリントを分析し、デプロイ前に実装が必要なアプリケーション コンポーネントを特定する
2. <strong>エージェントのカスタマイズ</strong>: Customer エージェントと Inventory エージェントの動作を変更する
3. <strong>アーキテクチャのスケーリング</strong>: 負荷分散と自動スケーリングを実装する
4. <strong>本番環境の監視</strong>: 包括的な監視とアラートをセットアップする
5. <strong>マイクロサービスの統合</strong>: [Microservices Architecture](../../../examples/container-app/microservices) の例を拡張して、エージェントベースのワークフローをサポートする

#### 評価問題
- 効果的なマルチエージェント通信パターンを設計するにはどうすればよいですか?
- AI エージェントのワークロードをスケーリングする際の重要な考慮事項は何ですか?
- マルチエージェント AI システムを監視してデバッグするにはどうすればよいですか?
- AI エージェントの信頼性を確保する本番環境のパターンは何ですか?

---

### 第6章: デプロイ前の検証と計画 (第8週)
<strong>所要時間</strong>: 1時間 | <strong>難易度</strong>: ⭐⭐

#### 学習目標
- 包括的なキャパシティ プランニングとリソース検証を実施する
- コスト効率に優れた最適な Azure SKU を選択する
- 自動化されたデプロイ前チェックと検証を実装する
- コスト最適化戦略を使ってデプロイを計画する

#### 習得すべき重要な概念
- Azure リソースのクォータとキャパシティの制限
- SKU 選択基準とコスト最適化
- 自動検証スクリプトとテスト
- デプロイ計画とリスク評価

#### 実践演習
1. <strong>キャパシティ分析</strong>: アプリケーションのリソース要件を分析する
2. **SKU の最適化**: コスト効率の高いサービス レベルを比較して選択する
3. <strong>検証の自動化</strong>: デプロイ前チェック スクリプトを実装する
4. <strong>コスト計画</strong>: デプロイのコスト見積もりと予算を作成する

#### 評価問題
- デプロイ前に Azure のキャパシティを検証するにはどうすればよいですか?
- SKU の選択に影響する要素は何ですか?
- デプロイ前の検証を自動化するにはどうすればよいですか?
- デプロイ コストの最適化に役立つ戦略は何ですか?

---

### 第7章: トラブルシューティングとデバッグ (第9週)
<strong>所要時間</strong>: 1～1.5時間 | <strong>難易度</strong>: ⭐⭐

#### 学習目標
- AZD デプロイに対する体系的なデバッグ手法を身につける
- よくあるデプロイと構成の問題を解決する
- AI 固有の問題とパフォーマンスの問題をデバッグする
- 問題を事前に検出するための監視とアラートを実装する

#### 習得すべき重要な概念
- 診断技法とログ記録戦略
- よくある障害パターンとその解決策
- パフォーマンスの監視と最適化
- インシデント対応と復旧手順

#### 実践演習
1. <strong>診断スキル</strong>: 意図的に問題を発生させたデプロイで練習する
2. <strong>ログ分析</strong>: Azure Monitor と Application Insights を効果的に使用する
3. <strong>パフォーマンスのチューニング</strong>: パフォーマンスの低いアプリケーションを最適化する
4. <strong>復旧手順</strong>: バックアップとディザスター リカバリーを実装する

#### 評価問題
- AZD のデプロイで最もよく発生する失敗は何ですか?
- 認証とアクセス許可の問題をデバッグするにはどうすればよいですか?
- 本番環境の問題を防ぐのに役立つ監視戦略は何ですか?
- Azure でアプリケーションのパフォーマンスを最適化するにはどうすればよいですか?

---

### 第8章: 本番環境とエンタープライズ パターン (第10～11週)
<strong>所要時間</strong>: 2～3時間 | <strong>難易度</strong>: ⭐⭐⭐⭐

#### 学習目標
- エンタープライズ グレードのデプロイ戦略を実装する
- セキュリティ パターンとコンプライアンス フレームワークを設計する
- 監視、ガバナンス、コスト管理を確立する
- AZD 統合を備えたスケーラブルな CI/CD パイプラインを作成する
- 本番環境のコンテナー アプリ デプロイに関するベスト プラクティス (セキュリティ、監視、コスト、CI/CD) を適用する

#### 習得すべき重要な概念
- エンタープライズ セキュリティとコンプライアンス要件
- ガバナンス フレームワークとポリシーの実装
- 高度な監視とコスト管理
- CI/CD 統合とデプロイ パイプラインの自動化
- コンテナー化されたワークロード向けのブルーグリーン デプロイとカナリア デプロイの戦略

#### 実践演習
1. **エンタープライズ セキュリティ**: 包括的なセキュリティ パターンを実装する
2. **ガバナンス フレームワーク**: Azure Policy とリソース管理をセットアップする
3. <strong>高度な監視</strong>: ダッシュボードと自動アラートを作成する
4. **CI/CD 統合**: デプロイ パイプラインを自動化する
5. **本番環境の Container Apps**: [Microservices Architecture](../../../examples/container-app/microservices) の例にセキュリティ、監視、コスト最適化を適用する

#### 評価問題
- AZD デプロイでエンタープライズ セキュリティを実装するにはどうすればよいですか?
- コンプライアンスとコスト管理を確実にするガバナンス パターンは何ですか?
- 本番システム向けのスケーラブルな監視を設計するにはどうすればよいですか?
- AZD ワークフローにはどの CI/CD パターンが最適ですか?

#### 学習目標
- Azure Developer CLI の基礎と中核となる概念を理解する
- 開発環境に azd を正常にインストールして構成する
- 既存のテンプレートを使って最初のデプロイを完了する
- azd プロジェクトの構造を確認し、主要なコンポーネントを理解する

#### 習得すべき重要な概念
- テンプレート、環境、サービス
- azure.yaml の構成構造
- azd の基本コマンド (init、up、down、deploy)
- Infrastructure as Code の原則
- Azure の認証と認可

#### 練習問題

**演習 1.1: インストールとセットアップ**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**演習 1.2: 最初のデプロイ**
```text
# Deploy a simple web application:
1. Initialize project in an empty directory: azd init --template todo-nodejs-mongo .
2. Review project structure and configuration files
3. Deploy to Azure: azd up
4. Test the deployed application
5. Clean up resources: azd down
```

**演習 1.3: プロジェクト構造の分析**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### 自己評価問題
1. azd アーキテクチャの3つの中核概念は何ですか?
2. azure.yaml ファイルの目的は何ですか?
3. 環境は異なるデプロイ先の管理にどのように役立ちますか?
4. azd で使用できる認証方法は何ですか?
5. 初めて `azd up` を実行すると、何が起こりますか?

---

## 進捗状況の追跡と評価フレームワーク
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**演習 2.2: 高度な構成**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**演習 2.3: セキュリティの構成**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### 自己評価問題
1. azd は環境変数の優先順位をどのように処理しますか?
2. デプロイ フックとは何ですか? どのような場合に使用すべきですか?
3. 環境ごとに異なる SKU を構成するにはどうすればよいですか?
4. 異なる認証方法にはどのようなセキュリティ上の影響がありますか?
5. シークレットと機密性の高い構成データをどのように管理しますか?

### モジュール 3: デプロイとプロビジョニング (第4週)

#### 学習目標
- デプロイ ワークフローとベスト プラクティスを習得する
- Bicep テンプレートを使った Infrastructure as Code を理解する
- 複雑なマルチサービス アーキテクチャを実装する
- デプロイのパフォーマンスと信頼性を最適化する

#### 習得すべき重要な概念
- Bicep テンプレートの構造とモジュール
- リソースの依存関係と順序
- デプロイ戦略 (ブルーグリーン、ローリング アップデート)
- マルチリージョン デプロイ
- データベースの移行とデータ管理

#### 練習問題

**演習 3.1: カスタム インフラストラクチャ**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**演習 3.2: マルチサービス アプリケーション**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**演習 3.3: データベース統合**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### 自己評価の質問
1. ARM テンプレートと比較して、Bicep を使用する利点は何ですか？
2. azd のデプロイでデータベースの移行をどのように処理しますか？
3. ダウンタイムなしのデプロイにはどのような戦略がありますか？
4. サービス間の依存関係をどのように管理しますか？
5. マルチリージョン デプロイではどのような点を考慮する必要がありますか？

### モジュール 4: デプロイ前の検証 (第 5 週)

#### 学習目標
- 包括的なデプロイ前チェックを実装する
- キャパシティ プランニングとリソース検証を習得する
- SKU の選択とコストの最適化を理解する
- 自動検証パイプラインを構築する

#### 習得すべき主要な概念
- Azure リソースのクォータと制限
- SKU の選択基準とコストへの影響
- 自動検証スクリプトとツール
- キャパシティ プランニングの方法論
- パフォーマンス テストと最適化

#### 実践演習

**演習 4.1: キャパシティ プランニング**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**演習 4.2: 事前検証**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**演習 4.3: SKU の最適化**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### 自己評価の質問
1. SKU の選択にはどのような要因が影響しますか？
2. デプロイ前に Azure リソースの利用可能性をどのように検証しますか？
3. 事前チェック システムの主要な構成要素は何ですか？
4. デプロイ コストをどのように見積もり、管理しますか？
5. キャパシティ プランニングにはどのような監視が不可欠ですか？

### モジュール 5: トラブルシューティングとデバッグ (第 6 週)

#### 学習目標
- 体系的なトラブルシューティング手法を習得する
- 複雑なデプロイの問題のデバッグに関する専門知識を身につける
- 包括的な監視とアラートを実装する
- インシデント対応と復旧の手順を構築する

#### 習得すべき主要な概念
- よくあるデプロイ失敗のパターン
- ログ分析と相関付けの手法
- パフォーマンス監視と最適化
- セキュリティ インシデントの検出と対応
- 災害復旧と事業継続

#### 実践演習

**演習 5.1: トラブルシューティングのシナリオ**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**演習 5.2: 監視の実装**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**演習 5.3: インシデント対応**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### 自己評価の質問
1. azd のデプロイをトラブルシューティングする体系的な方法は何ですか？
2. 複数のサービスやリソースにまたがるログをどのように相関付けますか？
3. 問題を早期に検出するうえで最も重要な監視メトリックは何ですか？
4. 効果的な災害復旧手順をどのように実装しますか？
5. インシデント対応計画の主要な構成要素は何ですか？

### モジュール 6: 高度なトピックとベスト プラクティス (第 7～8 週)

#### 学習目標
- エンタープライズ グレードのデプロイ パターンを実装する
- CI/CD 統合と自動化を習得する
- カスタム テンプレートを開発し、コミュニティに貢献する
- 高度なセキュリティ要件とコンプライアンス要件を理解する

#### 習得すべき主要な概念
- CI/CD パイプラインの統合パターン
- カスタム テンプレートの開発と配布
- エンタープライズ ガバナンスとコンプライアンス
- 高度なネットワークとセキュリティの構成
- パフォーマンスの最適化とコスト管理

#### 実践演習

**演習 6.1: CI/CD の統合**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**演習 6.2: カスタム テンプレートの開発**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**演習 6.3: エンタープライズ実装**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### 自己評価の質問
1. 既存の CI/CD ワークフローに azd をどのように統合しますか？
2. カスタム テンプレートの開発で重要な考慮事項は何ですか？
3. azd のデプロイにおいて、ガバナンスとコンプライアンスをどのように実装しますか？
4. エンタープライズ規模のデプロイにおけるベスト プラクティスは何ですか？
5. azd コミュニティに効果的に貢献するにはどうすればよいですか？

## 実践プロジェクト

### プロジェクト 1: 個人ポートフォリオ Web サイト
<strong>複雑さ</strong>: 初級  
<strong>期間</strong>: 1～2 週間

以下を使用して個人ポートフォリオ Web サイトを構築し、デプロイします。
- Azure Storage での静的 Web サイト ホスティング
- カスタム ドメインの構成
- グローバルなパフォーマンス向上のための CDN 統合
- 自動デプロイ パイプライン

<strong>成果物</strong>:
- Azure にデプロイされた稼働中の Web サイト
- ポートフォリオのデプロイ用カスタム azd テンプレート
- デプロイ プロセスのドキュメント
- コスト分析と最適化の推奨事項

### プロジェクト 2: タスク管理アプリケーション
<strong>複雑さ</strong>: 中級  
<strong>期間</strong>: 2～3 週間

以下を備えたフルスタックのタスク管理アプリケーションを作成します。
- App Service にデプロイされた React フロントエンド
- 認証機能を備えた Node.js API バックエンド
- 移行機能を備えた PostgreSQL データベース
- Application Insights による監視

<strong>成果物</strong>:
- ユーザー認証機能を備えた完全なアプリケーション
- データベース スキーマと移行スクリプト
- 監視ダッシュボードとアラート ルール
- 複数環境へのデプロイ構成

### プロジェクト 3: マイクロサービス E コマース プラットフォーム
<strong>複雑さ</strong>: 上級  
<strong>期間</strong>: 4～6 週間

マイクロサービス ベースの E コマース プラットフォームを設計して実装します。
- 複数の API サービス (カタログ、注文、決済、ユーザー)
- Service Bus とのメッセージ キュー統合
- パフォーマンス最適化のための Redis キャッシュ
- 包括的なログ記録と監視

<strong>参考例</strong>: 2 サービス構成の学習用サンプルとデプロイ ガイドについては、[マイクロサービス アーキテクチャ](../../../examples/container-app/microservices) を参照してください。キュー、永続化、認証、決済処理、本番環境向けの強化は、別個のプロジェクト作業です。

<strong>成果物</strong>:
- 完全なマイクロサービス アーキテクチャ
- サービス間通信のパターン
- パフォーマンス テストと最適化
- 本番環境に対応したセキュリティ実装

## 評価と認定

### 知識確認

各モジュールの終了後に、以下の評価を完了してください。

**モジュール 1 の評価**: 基本概念とインストール
- コア概念に関する多肢選択問題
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

**モジュール 6 の評価**: 高度なトピック
- CI/CD パイプラインの設計
- カスタム テンプレートの開発
- エンタープライズ アーキテクチャのシナリオ

### 最終総合プロジェクト

すべての概念を習得したことを示す、完全なソリューションを設計して実装します。

<strong>要件</strong>:
- 多層アプリケーション アーキテクチャ
- 複数のデプロイ環境
- 包括的な監視とアラート
- セキュリティとコンプライアンスの実装
- コスト最適化とパフォーマンス チューニング
- 完全なドキュメントと運用手順書

<strong>評価基準</strong>:
- 技術実装の品質
- ドキュメントの完全性
- セキュリティとベスト プラクティスの順守
- パフォーマンスとコストの最適化
- トラブルシューティングと監視の有効性

## 学習リソースと参考資料

### 公式ドキュメント
- [Azure Developer CLI のドキュメント](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Bicep のドキュメント](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure アーキテクチャ センター](https://learn.microsoft.com/en-us/azure/architecture/)

### コミュニティ リソース
- [AZD テンプレート ギャラリー](https://azure.github.io/awesome-azd/)
- [Azure-Samples GitHub 組織](https://github.com/Azure-Samples)
- [Azure Developer CLI GitHub リポジトリ](https://github.com/Azure/azure-dev)

### 実習環境
- [Azure 無料アカウント](https://azure.microsoft.com/free/)
- [Azure DevOps 無料プラン](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### その他のツール
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Azure Tools 拡張機能パック](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## 学習スケジュールの推奨

### フルタイム学習 (8 週間)
- **第 1～2 週**: モジュール 1～2 (入門、構成)
- **第 3～4 週**: モジュール 3～4 (デプロイ、デプロイ前)
- **第 5～6 週**: モジュール 5～6 (トラブルシューティング、高度なトピック)
- **第 7～8 週**: 実践プロジェクトと最終評価

### パートタイム学習 (16 週間)
- **第 1～4 週**: モジュール 1 (入門)
- **第 5～7 週**: モジュール 2 (構成と環境)
- **第 8～10 週**: モジュール 3 (デプロイとプロビジョニング)
- **第 11～12 週**: モジュール 4 (デプロイ前の検証)
- **第 13～14 週**: モジュール 5 (トラブルシューティングとデバッグ)
- **第 15～16 週**: モジュール 6 (高度なトピックと評価)

---

## 進捗状況の追跡と評価の枠組み

### 章の完了チェックリスト

測定可能な以下の成果を基準に、各章の学習進捗を記録します。

#### 📚 第 1 章: 基礎とクイック スタート
- [ ] <strong>インストール完了</strong>: プラットフォームに AZD をインストールし、動作を確認した
- [ ] <strong>初回デプロイ</strong>: todo-nodejs-mongo テンプレートのデプロイに成功した
- [ ] <strong>環境の設定</strong>: 最初の環境変数を構成した
- [ ] <strong>リソースの確認</strong>: Azure Portal でデプロイ済みリソースを確認した
- [ ] <strong>コマンドの習得</strong>: 基本的な AZD コマンドに慣れた

#### 🤖 第 2 章: AI ファースト開発  
- [ ] **AI テンプレートのデプロイ**: azure-search-openai-demo のデプロイに成功した
- [ ] **RAG の実装**: ドキュメントのインデックス作成と検索を構成した
- [ ] <strong>モデルの構成</strong>: 用途の異なる複数の AI モデルをセットアップした
- [ ] **AI の監視**: AI ワークロードに Application Insights を実装した
- [ ] <strong>パフォーマンスの最適化</strong>: AI アプリケーションのパフォーマンスを調整した

#### ⚙️ 第 3 章: 構成と認証
- [ ] <strong>複数環境の設定</strong>: 開発、ステージング、本番環境を構成した
- [ ] <strong>セキュリティの実装</strong>: マネージド ID 認証をセットアップした
- [ ] <strong>シークレットの管理</strong>: 機密データ用に Azure Key Vault を統合した
- [ ] <strong>パラメーターの管理</strong>: 環境固有の構成を作成した
- [ ] <strong>認証の習得</strong>: セキュアなアクセス パターンを実装した

#### 🏗️ 第 4 章: コードとしてのインフラストラクチャとデプロイ
- [ ] **カスタム テンプレートの作成**: マルチサービス アプリケーション テンプレートを構築した
- [ ] **Bicep の習得**: モジュール化された再利用可能なインフラストラクチャ コンポーネントを作成した
- [ ] <strong>デプロイの自動化</strong>: デプロイ前後のフックを実装した
- [ ] <strong>アーキテクチャの設計</strong>: 複雑なマイクロサービス アーキテクチャをデプロイした
- [ ] <strong>テンプレートの最適化</strong>: パフォーマンスとコストを考慮してテンプレートを最適化した

#### 🎯 第 5 章: マルチエージェント AI ソリューション
- [ ] <strong>小売アーキテクチャのレビュー</strong>: 不足しているアプリケーション コンポーネントを特定し、その実装と検証を計画した
- [ ] <strong>エージェントのカスタマイズ</strong>: Customer エージェントと Inventory エージェントの動作を変更した
- [ ] <strong>アーキテクチャのスケーリング</strong>: 負荷分散と自動スケーリングを実装した
- [ ] <strong>本番環境の監視</strong>: 包括的な監視とアラートをセットアップした
- [ ] <strong>パフォーマンスのチューニング</strong>: マルチエージェント システムのパフォーマンスを最適化した

#### 🔍 第 6 章: デプロイ前の検証と計画
- [ ] <strong>キャパシティ分析</strong>: アプリケーションのリソース要件を分析した
- [ ] **SKU の最適化**: コスト効率の高いサービス レベルを選択した
- [ ] <strong>検証の自動化</strong>: デプロイ前チェック スクリプトを実装した
- [ ] <strong>コスト計画</strong>: デプロイ コストの見積もりと予算を作成した
- [ ] <strong>リスク評価</strong>: デプロイのリスクを特定して軽減した

#### 🚨 第 7 章: トラブルシューティングとデバッグ
- [ ] <strong>診断スキル</strong>: 意図的に壊されたデプロイのデバッグに成功した
- [ ] <strong>ログ分析</strong>: Azure Monitor と Application Insights を効果的に使用した
- [ ] <strong>パフォーマンスのチューニング</strong>: パフォーマンスの遅いアプリケーションを最適化した
- [ ] <strong>復旧手順</strong>: バックアップと災害復旧を実装した
- [ ] <strong>監視の設定</strong>: プロアクティブな監視とアラートを作成した

#### 🏢 第 8 章: 本番環境とエンタープライズ パターン
- [ ] **エンタープライズ セキュリティ**: 包括的なセキュリティ パターンを実装した
- [ ] <strong>ガバナンスの枠組み</strong>: Azure Policy とリソース管理をセットアップした
- [ ] <strong>高度な監視</strong>: ダッシュボードと自動アラートを作成した
- [ ] **CI/CD の統合**: 自動デプロイ パイプラインを構築した
- [ ] <strong>コンプライアンスの実装</strong>: エンタープライズのコンプライアンス要件を満たした

### 学習スケジュールとマイルストーン

#### 第 1～2 週: 基礎の構築
- <strong>マイルストーン</strong>: AZD を使用して最初の AI アプリケーションをデプロイする
- <strong>検証</strong>: 公開 URL からアクセスできる稼働中のアプリケーション
- <strong>スキル</strong>: 基本的な AZD ワークフローと AI サービスの統合

#### 第 3～4 週: 構成の習得
- <strong>マイルストーン</strong>: セキュアな認証を使用した複数環境へのデプロイ
- <strong>検証</strong>: 同じアプリケーションを開発/ステージング/本番環境にデプロイする
- <strong>スキル</strong>: 環境管理とセキュリティの実装

#### 第 5～6 週: インフラストラクチャの専門知識
- <strong>マイルストーン</strong>: 複雑なマルチサービス アプリケーション用のカスタム テンプレート
- <strong>検証</strong>: 別のチーム メンバーが再利用可能なテンプレートをデプロイする
- <strong>スキル</strong>: Bicep の習得とインフラストラクチャの自動化

#### 第 7～8 週: 高度な AI の実装
- <strong>マイルストーン</strong>: 本番環境に対応したマルチエージェント AI ソリューション
- <strong>検証</strong>: 監視機能を備え、実環境の負荷を処理するシステム
- <strong>スキル</strong>: マルチエージェントのオーケストレーションとパフォーマンスの最適化

#### 第 9～10 週: 本番環境への準備
- <strong>マイルストーン</strong>: 完全なコンプライアンスを備えたエンタープライズ グレードのデプロイ
- <strong>検証</strong>: セキュリティ レビューとコスト最適化監査に合格する
- <strong>スキル</strong>: ガバナンス、監視、CI/CD の統合

### 評価と認定

#### 知識の検証方法
1. <strong>実践的なデプロイ</strong>: 各章の実用アプリケーション
2. <strong>コードレビュー</strong>: テンプレートと構成の品質評価
3. <strong>問題解決</strong>: トラブルシューティングのシナリオと解決策
4. <strong>ピアティーチング</strong>: 他の学習者に概念を説明する
5. <strong>コミュニティへの貢献</strong>: テンプレートや改善案を共有する

#### 専門能力開発の成果
- <strong>ポートフォリオプロジェクト</strong>: 学習用デプロイとアーキテクチャ演習。本番環境への対応には、別途実装とレビューが必要です
- <strong>技術スキル</strong>: 業界標準のAZDおよびAIデプロイの専門知識
- <strong>問題解決能力</strong>: 自主的なトラブルシューティングと最適化
- <strong>コミュニティでの評価</strong>: Azure開発者コミュニティへの積極的な参加
- <strong>キャリアアップ</strong>: クラウドおよびAI関連の職務に直接活かせるスキル

#### 成功指標
- <strong>デプロイ成功率</strong>: >95%のデプロイ成功率
- <strong>トラブルシューティング時間</strong>: 一般的な問題を<30分で解決
- <strong>パフォーマンス最適化</strong>: コストとパフォーマンスの明確な改善
- <strong>セキュリティレビュー</strong>: 組織の要件に照らして、管理策と残存するギャップを文書化します。このコースを修了しても、コンプライアンスが認定されるわけではありません
- <strong>知識の共有</strong>: 他の開発者を指導する能力

### 継続的な学習とコミュニティへの参加

#### 最新情報の把握
- **Azureの更新情報**: Azure Developer CLIのリリースノートを確認する
- <strong>コミュニティイベント</strong>: AzureやAIの開発者向けイベントに参加する
- <strong>ドキュメント</strong>: コミュニティのドキュメントやサンプルに貢献する
- <strong>フィードバックループ</strong>: コースの内容やAzureサービスに関するフィードバックを提供する

#### キャリア開発
- <strong>プロフェッショナルネットワーク</strong>: AzureやAIの専門家とつながる
- <strong>講演の機会</strong>: カンファレンスやミートアップで学んだことを発表する
- <strong>オープンソースへの貢献</strong>: AZDのテンプレートやツールに貢献する
- <strong>メンタリング</strong>: AZDの学習過程で他の開発者を導く

---

**章のナビゲーション:**
- **📚 コースのホーム**: [初心者向けAZD](../README.md)
- **📖 学習を始める**: [第1章: 基礎とクイックスタート](../README.md#-chapter-1-foundation--quick-start)
- **🎯 進捗状況の追跡**: 全8章の包括的な学習システムを通じた進捗状況を追跡する
- **🤝 コミュニティ**: サポートやディスカッションには[Azure Discord](https://discord.gg/microsoft-azure)をご利用ください

<strong>学習進捗の追跡</strong>: この体系的なガイドを活用し、測定可能な成果と専門能力開発のメリットにつながる段階的で実践的な学習を通じて、Azure Developer CLIを習得しましょう。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->