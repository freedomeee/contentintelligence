from langgraph.graph import END, START, StateGraph

from .nodes import (
    blog_node,
    combining_content,
    douyin_node,
    instagram_node,
    intent_matching,
    kuaishou_node,
    linkedin_node,
    research_node,
    summary_text,
    twitter_node,
    wechat_node,
    xiaohongshu_node,
)
from .state import AgentState, Platform


def build_graph():
    builder = StateGraph(AgentState)

    builder.add_node("summary_node", summary_text)
    builder.add_node("research_node", research_node)
    builder.add_node("intent_matching_node", intent_matching)
    builder.add_node("instagram", instagram_node)
    builder.add_node("twitter", twitter_node)
    builder.add_node("linkedin", linkedin_node)
    builder.add_node("blog", blog_node)
    builder.add_node("xiaohongshu", xiaohongshu_node)
    builder.add_node("douyin", douyin_node)
    builder.add_node("kuaishou", kuaishou_node)
    builder.add_node("wechat", wechat_node)
    builder.add_node("combine_content", combining_content)

    builder.add_edge(START, "summary_node")
    builder.add_edge("summary_node", "research_node")
    builder.add_edge("research_node", "intent_matching_node")
    for platform_node in (
        "instagram",
        "twitter",
        "linkedin",
        "blog",
        "xiaohongshu",
        "douyin",
        "kuaishou",
        "wechat",
    ):
        builder.add_edge("intent_matching_node", platform_node)
        builder.add_edge(platform_node, "combine_content")
    builder.add_edge("combine_content", END)

    return builder.compile()


def run_content_intelligence(
    text: str,
    platforms: list[Platform],
) -> dict[str, str]:
    graph = build_graph()
    result = graph.invoke(
        {
            "text": text,
            "platforms": platforms,
            "text_summary": "",
            "research": "",
            "contents": [],
            "platform_contents": {},
            "generated_content": "",
        }
    )
    return result.get("platform_contents") or {}
