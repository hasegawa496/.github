# ADR 0005: Triage は担当者の有無で起動を絞らない

## ステータス

採用（2026-12-23）。

## 背景

Actions の消費を減らすため、担当者が設定済みの Issue で Triage のジョブをスキップする案を検討した。出典は `hasegawa496/repo-ops#463`。

## 決定

`github.event.issue.assignee == null` などの条件は追加しない。呼び出し側のトリガーは `issues: [opened]` のままとする。

## 理由

- Issue Forms から起票した Issue は、`assignees:` により起票時点で担当者が付いている。スキップすると、本文の優先度・Size・リスクと Status の初期値が Project に入らない。Issue Forms の `projects:` が行うのは Project への追加だけである。
- `gh issue create --assignee` などで担当者を付けて起票した Issue は、Project への追加も行われない。
- 担当者の有無は、Triage の処理が済んでいるかどうかを表さない。

## 検討した代替案

- **Issue Forms の `assignees:` を削除して条件を追加する。** スキップできるのは担当者を明示した CLI 起票だけになり、その Issue は Project に追加されない。採用しない。
- **Triage を廃止し、ローカルの定期実行で補完する。** 起票直後に Project の初期値が入らなくなり、定期実行の実装も要る。今回は扱わない。
