# 第7章：トラブルシューティングとデバッグ

**📚 コース**: [初心者向けAZD](../../README.md) | **⏱所要時間**: 1～1.5時間 | **⭐ 難易度**: 中級

---

## 概要

この章では、Azure Developer CLI の使用時によく発生する問題の診断と解決方法を説明します。デプロイの失敗からAI固有の問題まで取り上げます。

> **レビュー範囲:** 章のコマンドに関するガイダンスは、 `azd 1.37.2`
> 11月に確認しました。別途実施した [12月のサンプル検証](../../examples/VALIDATION.md)
> では `azd 1.40.2` を使用し、実際のサービス障害と制約を記録しています。
> サンプルのリソース名とIDは置き換えてください。未加工の非公開診断情報は決して公開しないでください。

## 学習目標

この章を終えると、次のことができるようになります。
- AZDの一般的なデプロイ失敗を診断する
- 認証とアクセス許可の問題をデバッグする
- AIサービスの接続問題を解決する
- Azure PortalとCLIを使ってトラブルシューティングする

---

## 📚 レッスン

| # | レッスン | 説明 | 時間 |
|---|--------|-------------|------|
| 1 | [よくある問題](common-issues.md) | 頻繁に発生する問題 | 30分 |
| 2 | [デバッグガイド](debugging.md) | 段階的なデバッグ手法 | 45分 |
| 3 | [AIのトラブルシューティング](ai-troubleshooting.md) | AI固有の問題 | 30分 |

---

## 🚨 クイック修正

### 認証の問題
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### プロビジョニングの失敗
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### リソースの競合
まず既存のリソースとデプロイエラーを確認してください。名前の競合を解決するために、共有環境や本番環境を削除しないでください。 <strong>新しい使い捨て環境</strong>, の場合は、一意の名前を使用してください。

```bash
azd env new different-name
azd up
```

### クォータ超過
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

変更しても `AZURE_LOCATION` 既存のリソースは移動せず、再デプロイ時に場所の競合が発生する可能性があります。

---

## 📋 エラーコード一覧

| エラー | 原因 | 解決策 |
|-------|-------|----------|
| `AuthenticationError` | 未ログイン | `azd auth login` |
| `ResourceNotFound` | リソースが見つからない | リソース名を確認 |
| `QuotaExceeded` | サブスクリプションの上限 | クォータの引き上げを申請 |
| `InvalidTemplate` | Bicepの構文エラー | `az bicep build` |
| `Conflict` | リソースが存在する | 新しい名前を使うか削除する |
| `Forbidden` | アクセス許可が不足している | RBACロールを確認 |

---

## 🔄 リセットと復旧

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

ハードリセットを行うとデータが削除され、エンドポイントが変わる場合があります。事前にバックアップを取り、対話型の削除プロンプトを確認してください。 `--force --purge` は、取り消し不可能な削除を行う場合に限り、使い捨て環境でのみ適切です。

---

## 🔗 ナビゲーション

| 方向 | 章 |
|-----------|---------|
| <strong>前へ</strong> | [第6章：デプロイ前の準備](../chapter-06-pre-deployment/README.md) |
| <strong>次へ</strong> | [第8章：本番環境](../chapter-08-production/README.md) |

---

## 📖 関連リソース

- [デプロイ前の確認](../chapter-06-pre-deployment/preflight-checks.md)
- [構成ガイド](../chapter-03-configuration/configuration.md)
- [AZD GitHubのIssue](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->