#!/usr/bin/env python3
"""Create a Python article-reproduction project skeleton."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


def slugify(value: str) -> str:
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-") or "article-reproduction"


def write(path: Path, content: str) -> None:
    if path.exists():
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("project_dir", help="Directory to create or update")
    parser.add_argument("--title", default="Article Reproduction")
    parser.add_argument("--package", default=None, help="Python package name")
    args = parser.parse_args()

    root = Path(args.project_dir).resolve()
    package = args.package or slugify(args.title).replace("-", "_")
    package = re.sub(r"[^a-zA-Z0-9_]", "_", package)
    if not package or package[0].isdigit():
        package = f"repro_{package}"

    dirs = [
        root / "data" / "raw",
        root / "data" / "processed",
        root / "notebooks",
        root / "notes",
        root / "outputs" / "figures",
        root / "outputs" / "tables",
        root / "src" / package,
    ]
    for directory in dirs:
        directory.mkdir(parents=True, exist_ok=True)

    write(
        root / "README.md",
        f"""# {args.title}

Python reproduction project for the article.

## Quick Start

```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
python -m src.{package}.reproduce
```

Outputs are written to `outputs/figures`, `outputs/tables`, and `outputs/reproduction_report.md`.
""",
    )
    write(
        root / "requirements.txt",
        "pandas\nnumpy\nmatplotlib\nseaborn\nscipy\nstatsmodels\njupyter\n",
    )
    write(root / "src" / package / "__init__.py", "")
    write(
        root / "src" / package / "reproduce.py",
        f'''"""Run the article reproduction pipeline."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUTPUTS = ROOT / "outputs"


def main() -> None:
    (OUTPUTS / "figures").mkdir(parents=True, exist_ok=True)
    (OUTPUTS / "tables").mkdir(parents=True, exist_ok=True)
    report = OUTPUTS / "reproduction_report.md"
    if not report.exists():
        report.write_text(
            "# Reproduction Report\\n\\n"
            "## Summary\\n\\nTBD.\\n\\n"
            "## Figure Results\\n\\nTBD.\\n\\n"
            "## Table Results\\n\\nTBD.\\n\\n"
            "## Deviations and Assumptions\\n\\nTBD.\\n",
            encoding="utf-8",
        )
    print(f"Wrote {{report}}")


if __name__ == "__main__":
    main()
''',
    )
    write(
        root / "outputs" / "wechat_article.md",
        f"""# {args.title}：复现解读

## 开头

待根据原文核心问题和复现结果补充。

## 原文做了什么

待补充。

## 我们如何复现

待补充。

## 主要结果

待补充图表路径与解释。

## 局限与启发

待补充。
""",
    )
    print(f"Created reproduction project at {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
