import os
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")

# DeepSeek-V3.2 via Volcengine Ark (OpenAI-compatible)
LLM_BASE_URL = os.getenv(
    "LLM_BASE_URL", "https://ark.cn-beijing.volces.com/api/v3"
)
LLM_MODEL = os.getenv("LLM_MODEL", "deepseek-v3-2-251201")
LLM_TEMPERATURE = float(os.getenv("LLM_TEMPERATURE", "0.6"))


def require_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(
            f"缺少环境变量 {name}。请复制 .env.example 为 .env 并填入 API 密钥。"
        )
    return value


def get_llm_client_kwargs() -> dict:
    return {
        "api_key": require_env("LLM_API_KEY"),
        "base_url": LLM_BASE_URL,
        "temperature": LLM_TEMPERATURE,
    }


DEFAULT_USER_DETAILS = {
    "user_name": "LangGraph Team",
    "business_name": "LangGraph",
    "industry": "AI Tools and Frameworks",
    "business_type": "Tech Startup",
    "target_audience": [
        "AI Developers",
        "Machine Learning Enthusiasts",
        "Enterprise AI Teams",
    ],
    "tone": "Professional",
    "objectives": ["Awareness", "Education"],
    "platforms": ["LinkedIn", "Twitter", "Medium"],
    "preferred_platforms": ["LinkedIn", "Twitter"],
    "platform_specific_details": {
        "twitter_handle": "@LangGraphAI",
        "linkedin_page": "linkedin.com/company/langgraph",
        "medium_page": "medium.com/langgraph",
    },
    "campaigns": [
        {
            "title": "Memory Management Module Launch",
            "date": "2024-05-20",
            "platform": "LinkedIn",
            "success_metric": "1000+ Shares",
        }
    ],
    "popular_hashtags": ["#LangGraph", "#MemoryManagement", "#AIFrameworks"],
    "themes": ["Memory Management", "AI Agent Development"],
    "short_length": 280,
    "long_length": 2000,
    "assets_link": "https://drive.google.com/drive/folders/langgraph-assets",
    "colors": ["#1E88E5", "#FFC107"],
    "brand_keywords": ["Innovative", "Efficient"],
    "restricted_keywords": ["Buggy", "Outdated"],
    "competitors": ["LangChain", "Pinecone"],
    "competitor_metrics": ["Content Shares", "Follower Growth"],
    "posting_schedule": ["Tuesday 10 AM", "Friday 3 PM"],
    "formats": ["Carousel", "Technical Blog"],
    "personal_preferences": "Use technical terms but keep explanations concise.",
}
