# hasegawa496/.github – Agent guide

このリポジトリは `hasegawa496` 配下向けの共通資産を管理します。

## 技術スタック

- GitHub Actions Workflow: YAML
- 導入・同期・検証: Bash、GitHub CLI
- 共有 Workflow の利用側: `templates/.github/` から配布する YAML

## 構成

- `.github/workflows/*-reusable.yml`: 他リポジトリから呼び出す Reusable Workflow
- `templates/.github/**`: 配布先へコピーする設定の正本
- `.github/workflows/<用途名>.yml`: このリポジトリ自身の生成済み呼び出し側
- `docs/reusable-workflows.md`: Reusable Workflow の横断設計正本
- `docs/reusable-workflows/*.md`: 各 Reusable Workflow の個別仕様

## 管理対象

- `.github/ISSUE_TEMPLATE/*.yml`
- `.github/PULL_REQUEST_TEMPLATE.md`
- `.github/labels.yml`
- `.github/type-labels.txt`
- `.github/workflows/*-reusable.yml`（Reusable Workflow）
- `actions/*/action.yml`（composite action）
- `templates/.github/**`（配布テンプレ）
- `hk/Shared-v3.pkl`・`hk/Shared-v4.pkl`（hk 共通フック設定。配布専用のベースモジュールで、各管理対象リポジトリの `hk.pkl` から `amends` でリモート参照される。v4 への移行の仕様は `hasegawa496/repo-ops` の `docs/design/unified-checks.md` にある）
- `scripts/sync-workflow-callers.sh` と `scripts/check-workflow-templates.sh`
- `scripts/post-merge`（`hk/Shared-v*.pkl` の変更後の hk キャッシュ消去。新しい共通設定はこの名前の形にすると対象になる）
- `docs/github-workflow-operations.md`
- `docs/reusable-workflows.md`
- `docs/reusable-workflows/*.md`
- `docs/actions/*.md`

## 作業ルール

- 変更は互換性を壊さない最小差分で行う。
- 回答・コメント・ログは日本語を基本とする。
- Reusable Workflow、配布テンプレート、関連文書を変更・追加・レビューするときは `reusable-workflow-maintenance` Skill を適用する。
- `templates/` を正本として変更し、自己利用の設定は `scripts/sync-workflow-callers.sh --write` で同期する。
- 新しいスクリプトは Python で書き、`uv run` で実行する。既存の bash は凍結しており、共通フックが追加と変更を止める。直す必要が出たら Python に移す。
- ファイル・ディレクトリの移動・リネームには `git mv` を使う。
- `main` へ直接コミット・push せず、変更はブランチと PR でマージする。

## Review guidelines

- レビューコメントは日本語で記載する。
- 指摘は P0 または P1 相当の重大な問題に限定する。
- 該当する P0/P1 の指摘は件数を理由に省略せず、見つかったものはすべて報告する。
- セキュリティ、データ破壊、認証・認可の欠落、既存機能を壊す挙動変更を優先する。
- テスト・ドキュメント不足は、P0 または P1 に該当する場合だけ指摘する。
- typo や書式だけの指摘は原則として行わない。
- P0/P1 の判定では、被害の大きさに加えて発生経路の実在性も判断材料にする。外部からの入力・攻撃者が制御しうる入力は、仕様上妥当な書式を広く想定して指摘してよい。一方、そのリポジトリ自身が生成・管理し外部入力を受けない設定ファイル等（実際の運用履歴を通じて一貫した書式のみが使われているもの）については、対象リポジトリで実際に発生しうる具体的な経路を示せない理論上の書式差異までは指摘しない。
- 同一関数・同一箇所に起因する、原因が共通する複数の指摘（同種の書式バリエーション漏れ等）は、見つかった時点でまとめて1回で報告する。後続レビューで1件ずつ段階的に追加指摘しない。
