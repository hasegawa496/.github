# hk チェック

PR のマージコミットと第1親の差分から検査の範囲を決め、`hk check --check` で検査する。gitleaks は PR のコミットを検査し、PR の途中で追加して削除した内容も対象にする。

`*.md` だけの変更なら差分を検査する。それ以外の変更（削除と改名を含む）があれば `hk check --all` で全件を検査する。
共通設定（`hk/Shared-v4.pkl`）の `check` は `mise run test` を含むため、固有のツールと依存を準備するステップは、この action より前に置く。

呼び出し元は `pull_request` で起動し、`actions/checkout` でマージコミットと全履歴（`fetch-depth: 0`）を取得する。権限は `contents: read` で足りる。

`tools` は省略できる。既定値は repo-ops の `hk-tool-versions.json` と一致する `ツール名@バージョン` の一覧で、正本の版を上げるときは `action.yml` の既定値も更新する（[ADR 0004](../adr/0004-hk-check-default-tools.md)）。`tools` を渡した場合は渡した値を使う。mise のキャッシュは復元・保存とも無効にしている（`cache: false`）。`main` で保存する経路がなく、別の PR に効かないためである（`repo-ops` の ADR-013・ADR-014）。

ツールの導入が失敗した場合は、`mise install --force` で最大2回まで再試行する（取得元の一時的な不整合への対策）。sha256 などの検証は省かない。
