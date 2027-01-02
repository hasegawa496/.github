# pr-title-check

PR タイトルが Conventional Commits 形式（`feat:` / `fix:` など）かを検査する composite action。Squash マージの件名がコミット履歴と Release Please の入力になるため、マージ前に確認する。

## 使い方

CI のジョブに次のステップを追加する。タイトルの編集でも再検査されるように、`pull_request` の `types` に `edited` を含める。

```yaml
on:
  pull_request:
    types: [opened, edited, synchronize, reopened]

# ジョブのステップ
- uses: hasegawa496/.github/actions/pr-title-check@main
```

`pull_request` 以外のイベントでは何もしない。
