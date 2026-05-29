import operator
from typing import Annotated, Literal

from typing_extensions import TypedDict

Platform = Literal[
    "Twitter",
    "Linkedin",
    "Instagram",
    "Blog",
    "Xiaohongshu",
    "Douyin",
    "Kuaishou",
    "WeChat",
]


def _merge_platform_contents(
    left: dict[str, str], right: dict[str, str]
) -> dict[str, str]:
    merged = dict(left or {})
    merged.update(right or {})
    return merged


class AgentState(TypedDict):
    text: str
    platforms: list[Platform]
    text_summary: str
    research: str
    contents: Annotated[list[str], operator.add]
    platform_contents: Annotated[dict[str, str], _merge_platform_contents]
    generated_content: str


class ResearchQuestions(TypedDict):
    questions: list[str]
