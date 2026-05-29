from functools import lru_cache

from langchain_community.tools import TavilySearchResults
from langchain_openai import ChatOpenAI

from .config import DEFAULT_USER_DETAILS, LLM_MODEL, get_llm_client_kwargs
from .prompts import (
    BLOG_PROMPT,
    DOUYIN_PROMPT,
    INSTAGRAM_PROMPT,
    KUAISHOU_PROMPT,
    LINKEDIN_PROMPT,
    RESEARCH_AGENT_PROMPT,
    SUMMARY_PROMPT,
    TWITTER_PROMPT,
    WECHAT_PROMPT,
    XIAOHONGSHU_PROMPT,
)
from .state import AgentState, Platform, ResearchQuestions

user_details = DEFAULT_USER_DETAILS


@lru_cache(maxsize=1)
def _summ_model() -> ChatOpenAI:
    return ChatOpenAI(model=LLM_MODEL, **get_llm_client_kwargs())


@lru_cache(maxsize=1)
def _model() -> ChatOpenAI:
    return ChatOpenAI(model=LLM_MODEL, **get_llm_client_kwargs())


@lru_cache(maxsize=1)
def _research_tool() -> TavilySearchResults:
    return TavilySearchResults(
        max_results=2,
        search_depth="advanced",
        include_answer=True,
        include_raw_content=True,
        include_images=True,
    )


def summary_text(state: AgentState) -> dict:
    print("******* 正在生成文本摘要 *************")
    summary = _summ_model().invoke(SUMMARY_PROMPT.invoke({"text": state["text"]})).content
    return {
        "text_summary": summary,
    }


def research_node(state: AgentState) -> dict:
    print("******* 正在调研以增强内容 *************")
    input_ = {
        "user_details": user_details,
        "text_summary": state["text_summary"],
        "platforms": state["platforms"],
    }
    res = _model().with_structured_output(ResearchQuestions, strict=True).invoke(
        RESEARCH_AGENT_PROMPT.invoke(input_)
    )
    responses = _research_tool().batch(res["questions"])
    research_parts: list[str] = []
    for i, question in enumerate(res["questions"]):
        research_parts.append(f"question: {question}\n")
        chunks = []
        for item in responses[i]:
            if isinstance(item, dict) and item.get("content"):
                chunks.append(str(item["content"]))
            elif isinstance(item, str):
                chunks.append(item)
        research_parts.append("Answers:\n" + "\n\n".join(chunks) + "\n\n")
    return {"research": "".join(research_parts)}


def intent_matching(state: AgentState) -> dict:
    print("******* 正在分发到各平台节点 *************")
    return {}


def _platform_content(
    state: AgentState, platform: Platform, prompt_template
) -> dict:
    if platform not in state["platforms"]:
        return {}
    res = _model().invoke(
        prompt_template.invoke({"text": state["text"], "research": state["research"]})
    )
    content = res.content if isinstance(res.content, str) else str(res.content)
    return {
        "contents": [content],
        "platform_contents": {platform: content},
    }


def instagram_node(state: AgentState) -> dict:
    return _platform_content(state, "Instagram", INSTAGRAM_PROMPT)


def twitter_node(state: AgentState) -> dict:
    return _platform_content(state, "Twitter", TWITTER_PROMPT)


def linkedin_node(state: AgentState) -> dict:
    return _platform_content(state, "Linkedin", LINKEDIN_PROMPT)


def blog_node(state: AgentState) -> dict:
    return _platform_content(state, "Blog", BLOG_PROMPT)


def xiaohongshu_node(state: AgentState) -> dict:
    return _platform_content(state, "Xiaohongshu", XIAOHONGSHU_PROMPT)


def douyin_node(state: AgentState) -> dict:
    return _platform_content(state, "Douyin", DOUYIN_PROMPT)


def kuaishou_node(state: AgentState) -> dict:
    return _platform_content(state, "Kuaishou", KUAISHOU_PROMPT)


def wechat_node(state: AgentState) -> dict:
    return _platform_content(state, "WeChat", WECHAT_PROMPT)


def combining_content(state: AgentState) -> dict:
    platform_contents = state.get("platform_contents") or {}
    if platform_contents:
        parts = [
            f"## {name}\n\n{body}"
            for name, body in platform_contents.items()
            if body and body.strip()
        ]
    else:
        parts = [c for c in state.get("contents", []) if c and c.strip()]
    return {"generated_content": "\n\n---\n\n".join(parts)}
