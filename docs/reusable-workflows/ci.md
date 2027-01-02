# CI

## 目的

標準 CI として、共通フックの `check` を hk で実行する。マージ可否の gate ではなく、Dependabot Auto-merge の `workflow_run`（監視対象 `CI`）を必ず発火させるトリガー保証を兼ねる。マージ可否は [Dependabot Auto-merge](dependabot-automerge.md) 側の全チェック確認が判定する。

## 実行条件

`pull_request` だけで検証を実行する。`push: main` では起動しない（[ADR 0003](../adr/0003-consolidate-verification-into-single-job.md) 決定5）。release-please 系の workflow は main への push を起点に動く。

## 入力と権限

- 入力: なし。
- 権限: `contents: read`。

## 挙動

`pull_request` では、checkout の後、[PR タイトル検査](../actions/pr-title-check.md)と [hk チェック](../actions/hk-check.md) を呼ぶ。リポジトリ固有の道具や依存の準備は、hk チェックの前に足す。タイトルの編集でも検査するため、`types` に `edited` を含める。hk チェックの `tools` は指定せず、action の既定値を使う。

## 位置づけ

- Reusable Workflow ではなく、配布テンプレート `templates/.github/workflows/ci.yml` のみを持つ命名規約の例外である（経緯は [ADR 0002](../adr/0002-template-distribution-and-ci-name.md)）。
- `repo-ops` の `apply` は、`name: CI` を持つ workflow が存在しないリポジトリにだけ配布する。hk と PR タイトル検査のステップは既存 CI にも反映し、旧標準の `tools:`・`warm-cache-only`・`push: main` は取り除く。既存の `CI` は実検証を含みリポジトリ固有になるため上書きしない（[ADR 0003](../adr/0003-consolidate-verification-into-single-job.md) 決定7）。
