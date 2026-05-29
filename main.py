#!/usr/bin/env python3
"""Content Intelligence CLI — 多平台内容生成代理。"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from content_intelligence.config import require_env
from content_intelligence.graph import run_content_intelligence
from content_intelligence.state import Platform

VALID_PLATFORMS: list[Platform] = [
    "Twitter",
    "Linkedin",
    "Instagram",
    "Blog",
    "Xiaohongshu",
    "Douyin",
    "Kuaishou",
    "WeChat",
]

SAMPLE_TEXT = """
LangGraph provides a comprehensive memory management system that supports both
short-term and long-term memory, enabling applications to retain and utilize
information across interactions effectively.

Short-term memory manages data within a single conversational thread using
thread-scoped checkpoints. Long-term memory retains information across sessions
via custom namespaces and JSON documents, enabling personalized experiences.
"""


def parse_platforms(value: str) -> list[Platform]:
    names = [p.strip() for p in value.split(",") if p.strip()]
    invalid = [p for p in names if p not in VALID_PLATFORMS]
    if invalid:
        raise argparse.ArgumentTypeError(
            f"无效平台: {invalid}。可选: {', '.join(VALID_PLATFORMS)}"
        )
    return names  # type: ignore[return-value]


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Content Intelligence：将文本转换为多平台优化内容"
    )
    parser.add_argument(
        "--text",
        "-t",
        help="输入原文（未指定时从 --file 或示例文本读取）",
    )
    parser.add_argument(
        "--file",
        "-f",
        type=Path,
        help="从文件读取输入文本",
    )
    parser.add_argument(
        "--platforms",
        "-p",
        type=parse_platforms,
        default=["Twitter", "Blog"],
        help=f"目标平台，逗号分隔。默认: Twitter,Blog。可选: {', '.join(VALID_PLATFORMS)}",
    )
    parser.add_argument(
        "--output",
        "-o",
        type=Path,
        help="将生成结果写入文件",
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="使用内置示例文本运行",
    )
    args = parser.parse_args()

    require_env("LLM_API_KEY")
    require_env("TAVILY_API_KEY")

    if args.file:
        text = args.file.read_text(encoding="utf-8")
    elif args.text:
        text = args.text
    elif args.demo:
        text = SAMPLE_TEXT.strip()
    else:
        parser.error("请提供 --text、--file 或 --demo")

    print(f"目标平台: {', '.join(args.platforms)}\n")
    platform_contents = run_content_intelligence(
        text=text, platforms=args.platforms
    )

    if args.output:
        parts = [
            f"## {name}\n\n{body}"
            for name, body in platform_contents.items()
        ]
        args.output.write_text("\n\n---\n\n".join(parts), encoding="utf-8")
        print(f"\n已保存到: {args.output}")
    else:
        print("\n========== 生成内容 ==========\n")
        for name, body in platform_contents.items():
            print(f"\n## {name}\n\n{body}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
