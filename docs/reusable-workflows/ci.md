# CI

## 目的

標準 CI としてShellCheck と hk を実行する。マージ可否の gate ではなく、Dependabot Auto-merge の `workflow_run`（監視対象 `CI`）を必ず発火させるトリガー保証を兼ねる。マージ可否は [Dependabot Auto-merge](dependabot-automerge.md) 側の全チェック確認が判定する。

## 実行条件

`pull_request` で検証を実行する。`push: main` でも起動するが、hk のツールを準備して mise のキャッシュを保存するだけで、検証は行わない（[ADR 0003](../adr/0003-consolidate-verification-into-single-job.md) 決定5の例外）。PR はこのキャッシュを読み込み、ツールの取得を省く。release-please 系の workflow は main への push を起点に動く。

## 入力と権限

- 入力: なし。
- 権限: `contents: read`。

## 挙動

`pull_request` では、checkout の後、[ShellCheck composite action](../actions/shellcheck.md) と [hk チェック](../actions/hk-check.md) を呼ぶ。`.sh` ファイルがない場合は成功として終了する。`push` では hk チェックを `warm-cache-only: true` で呼ぶ。

## 位置づけ

- Reusable Workflow ではなく、配布テンプレート `templates/.github/workflows/ci.yml` のみを持つ命名規約の例外である（経緯は [ADR 0002](../adr/0002-template-distribution-and-ci-name.md)）。
- `repo-ops` の `apply` は、`name: CI` を持つ workflow が存在しないリポジトリにだけ配布する。hk のステップとツールの版は既存 CI にも反映する。既存の `CI` は実検証を含みリポジトリ固有になるため上書きしない（[ADR 0003](../adr/0003-consolidate-verification-into-single-job.md) 決定7）。
