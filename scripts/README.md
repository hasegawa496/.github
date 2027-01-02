# scripts/

このリポジトリ自身のテンプレート同期と検証、マージ後の最新化を置く。

- `sync_workflow_callers.py`: `templates/` から自己利用用のローカル参照版を生成する。
- `check_workflow_templates.py`: Reusable Workflow、テンプレート、個別仕様、生成結果の対応を検証する。
- `post-merge`: `hk/Shared-v*.pkl` が変わったら、配信内容の一致を待って hk のキャッシュを2か所とも消す。共通フックが `main` の pull 後に裏で実行する。ログは `journalctl --user -t post-merge-.github` で見る。

他リポジトリへの配布、GitHub 設定、Label Sync の起動は `hasegawa496/repo-ops` の `repos apply` が担当する。
