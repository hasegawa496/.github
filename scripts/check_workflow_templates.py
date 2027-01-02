#!/usr/bin/env -S uv run --no-project --script
"""Reusable Workflow と templates/ の対応、自己利用の生成結果を検証する。"""

import re
import sys

from sync_workflow_callers import ROOT, TEMPLATES, WORKFLOWS, sync

SHARED = r"uses:[^\S\n]*hasegawa496/\.github/\.github/workflows/"
TEMPLATE_RULES = (
    (r"uses:[^\S\n]*\./\.github/workflows/", "配布テンプレートにローカル参照がある"),
    (SHARED + r"[^\s@]+\.yml(\s|$)", "Reusable Workflow の ref が無い"),
    (SHARED + r"[^\s@]+\.yml@(?!main(\s|$))", "Reusable Workflow の参照は @main にする"),
)


def find_errors():
    errors = []
    for path in sorted(TEMPLATES.rglob("*.yml")):
        content = path.read_text(encoding="utf-8")
        for pattern, message in TEMPLATE_RULES:
            if re.search(pattern, content):
                errors.append(f"{path.relative_to(ROOT).as_posix()}: {message}")

    reusables = sorted((ROOT / WORKFLOWS).glob("*-reusable.yml"))
    if not reusables:
        errors.append(f"{WORKFLOWS.as_posix()}/*-reusable.yml が見つからない")
    for reusable in reusables:
        name = reusable.name.removesuffix("-reusable.yml")
        template = TEMPLATES / WORKFLOWS / f"{name}.yml"
        for required in (
            template,
            ROOT / WORKFLOWS / f"{name}.yml",
            ROOT / "docs/reusable-workflows" / f"{name}.md",
        ):
            if not required.is_file():
                errors.append(f"{reusable.name}: 対応するファイルが無い: {required.relative_to(ROOT).as_posix()}")
        if template.is_file() and not re.search(
            SHARED + re.escape(reusable.name) + "@main", template.read_text(encoding="utf-8")
        ):
            errors.append(f"{template.relative_to(ROOT).as_posix()}: {reusable.name} を @main で参照する")

    for action in sorted(ROOT.glob("actions/*/action.yml")):
        documentation = f"docs/actions/{action.parent.name}.md"
        if not (ROOT / documentation).is_file():
            errors.append(f"{action.relative_to(ROOT).as_posix()}: 対応するファイルが無い: {documentation}")

    errors += [
        f"{path}: templates/ とずれている。scripts/sync_workflow_callers.py --write を実行する"
        for path in sync(write=False)
    ]
    return errors


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):  # Windows の既定の cp932 で文字化けさせない
        stream.reconfigure(encoding="utf-8")
    errors = find_errors()
    for error in errors:
        print(f"NG: {error}", file=sys.stderr)
    if errors:
        sys.exit(1)
    print("OK: templates/ と Reusable Workflow の検証に合格した")
