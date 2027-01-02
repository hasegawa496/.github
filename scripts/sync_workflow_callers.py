#!/usr/bin/env -S uv run --no-project --script
"""templates/ を正本として、このリポジトリ自身で使うローカル参照版を生成する。

Reusable Workflow の参照だけは、外部参照ではなくローカル参照へ変換する。
"""

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "templates"
WORKFLOWS = Path(".github/workflows")
HEADER = "# GENERATED: scripts/sync_workflow_callers.py により生成\n"


def render(src):
    """テンプレートから、このリポジトリに置く内容を作る。"""
    content = re.sub(
        r"uses:[^\S\n]*hasegawa496/\.github/\.github/workflows/([^\s@]+)@\S+",
        r"uses: ./.github/workflows/\1",
        src.read_text(encoding="utf-8"),
    )
    if src.parent == TEMPLATES / WORKFLOWS and "GENERATED" not in content.partition("\n")[0]:
        content = HEADER + content
    return content


def has_ci_workflow():
    return any(
        re.search(r"^name:[^\S\n]*CI[^\S\n]*$", path.read_text(encoding="utf-8"), re.MULTILINE)
        for path in (ROOT / WORKFLOWS).glob("*.y*ml")
    )


def sync(write):
    """生成結果と食い違うファイルを返す。write が真なら書き込んで直す。"""
    # ci.yml は実検証を含みリポジトリ固有になるため（ADR 0003 決定7）、
    # 既に name: CI の workflow があれば上書きしない。このリポジトリ自身は
    # .github/workflows/ci.yml を手動管理しており、常に対象外になる。
    skip = TEMPLATES / WORKFLOWS / "ci.yml" if has_ci_workflow() else None
    changed = []
    for src in sorted(path for path in TEMPLATES.rglob("*") if path.is_file() and path != skip):
        dst = ROOT / src.relative_to(TEMPLATES)
        content = render(src)
        if dst.is_file() and dst.read_text(encoding="utf-8") == content:
            continue
        changed.append(dst.relative_to(ROOT).as_posix())
        if write:
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(content, encoding="utf-8", newline="\n")
    return changed


def main():
    parser = argparse.ArgumentParser(description="templates/ の配布対象を、このリポジトリ自身向けに同期する。")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true", help="食い違うファイルを書き直す")
    mode.add_argument("--check", action="store_true", help="食い違いがあれば失敗する")
    write = parser.parse_args().write
    changed = sync(write)
    for path in changed:
        print(f"{'更新' if write else '差分あり'}: {path}", file=sys.stdout if write else sys.stderr)
    if changed and not write:
        sys.exit(1)
    print("OK: 自己利用の設定は templates/ と一致している")


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):  # Windows の既定の cp932 で文字化けさせない
        stream.reconfigure(encoding="utf-8")
    main()
