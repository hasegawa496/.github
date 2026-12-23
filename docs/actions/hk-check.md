# hk チェック

PR のマージコミットと第1親の差分を `hk check --check` で検査する。gitleaks はこの範囲のコミットを検査し、PR の途中で追加して削除した内容も対象にする。

呼び出し元は `pull_request` で起動し、`actions/checkout` でマージコミットと全履歴（`fetch-depth: 0`）を取得する。権限は `contents: read` で足りる。

`tools` は省略できる。既定値は repo-ops の `hk-tool-versions.json` と一致する `ツール名@バージョン` の一覧で、正本の版を上げるときは `action.yml` の既定値も更新する（[ADR 0004](../adr/0004-hk-check-default-tools.md)）。`tools` を渡した場合は渡した値を使う。mise のキャッシュは復元のみ利用し、保存は `pull_request` 以外のイベント（main の push 等）に限る。PR ごとにキャッシュが保存されて Actions キャッシュの容量を圧迫するのを避けるためである。標準の CI は `push: main` でも起動し、`warm-cache-only: true` で呼んでキャッシュだけを保存する。main で保存したキャッシュは PR から読み込める。

`warm-cache-only`（既定 `false`）が `true` のときは、ツールの準備だけ行い、検査を省く。

ツールの導入が失敗した場合は、`mise install --force` で最大2回まで再試行する（取得元やキャッシュの一時的な不整合への対策）。sha256 などの検証は省かない。
