# ADR 0004: hk-check にツール版の既定値を内蔵する

## ステータス

採用（2026-12-23）。

## 決定

`actions/hk-check` の `tools` を省略可能にし、repo-ops の `hk-tool-versions.json` と同じ一覧を既定値に持つ。版の正本は `hk-tool-versions.json` のまま変えない。

## 理由

各リポジトリの `ci.yml` に版を書くと、版を上げるたびに管理対象リポジトリへの配布 PR が必要になる。呼び出し側は `@main` を参照するため、既定値を使えば `action.yml` の更新だけで反映できる。出典は `hasegawa496/repo-ops#463`。

## 影響と却下した案

- 既定値の更新は全利用リポジトリの CI にすぐ反映される。
- 既存の `tools:` 指定は後方互換のため残せる。指定がある間は、そのリポジトリには既定値が効かない。
- 実行時に `hk-tool-versions.json` を取得する案は、private の repo-ops を読む認証が必要になるため採らない。
