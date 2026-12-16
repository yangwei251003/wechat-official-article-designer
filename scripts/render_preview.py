from __future__ import annotations

import argparse
import html
from pathlib import Path

from common import SKILL_DIR, parse_fragment, read_text, write_text


def render_preview(fragment: str, *, title: str, style_summary: str) -> str:
    parsed = parse_fragment(fragment)
    risky = [
        src for src in parsed.images
        if not src.lower().startswith(("https://mmbiz.qpic.cn/", "https://mmbiz.qlogo.cn/"))
    ]
    count=len(parsed.images)
    if not count:
        warning="正文未检测到图片（0 张）。仅检查正文 img 标签。"
    else:
        warning=f"正文共 {count} 张图片，识别到微信 CDN 地址 {count-len(risky)} 张。"
        if risky:
            warning += f"需转存 {len(risky)} 张。"
        warning += "仅检查 img 地址，发布前仍需在微信预览核实。"
    shell = read_text(SKILL_DIR / "assets" / "preview-shell.html")
    return (
        shell.replace("{{TITLE}}", html.escape(title))
        .replace("{{STYLE_SUMMARY}}", html.escape(style_summary))
        .replace("{{ASSET_WARNING}}", html.escape(warning))
        .replace("{{ARTICLE_HTML}}", fragment)
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="把微信正文片段装入可切换视口和浅深色的本地预览壳")
    parser.add_argument("fragment", type=Path)
    parser.add_argument("--title", required=True)
    parser.add_argument("--style-summary", required=True)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    write_text(args.output, render_preview(read_text(args.fragment), title=args.title, style_summary=args.style_summary))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
