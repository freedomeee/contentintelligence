"""FastAPI server — serves the web UI and content generation API."""

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from .config import PROJECT_ROOT, require_env
from .graph import run_content_intelligence
from .state import Platform

STATIC_ROOT = PROJECT_ROOT
INDEX_HTML = STATIC_ROOT / "index.html"

FRONTEND_PLATFORM_MAP: dict[str, Platform] = {
    "xiaohongshu": "Xiaohongshu",
    "douyin": "Douyin",
    "kuaishou": "Kuaishou",
    "wechat": "WeChat",
}

BACKEND_TO_FRONTEND: dict[Platform, str] = {
    v: k for k, v in FRONTEND_PLATFORM_MAP.items()
}


class GenerateRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=20000)
    platforms: list[str] = Field(..., min_length=1)


class GenerateResponse(BaseModel):
    brief: str
    results: dict[str, str]


def create_app() -> FastAPI:
    app = FastAPI(title="Content Intelligence", version="1.0.0")

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/api/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.post("/api/generate", response_model=GenerateResponse)
    def generate(body: GenerateRequest) -> GenerateResponse:
        require_env("LLM_API_KEY")
        require_env("TAVILY_API_KEY")

        backend_platforms: list[Platform] = []
        for pid in body.platforms:
            key = pid.strip().lower()
            if key not in FRONTEND_PLATFORM_MAP:
                raise HTTPException(
                    status_code=400,
                    detail=f"Unknown platform: {pid}. "
                    f"Allowed: {', '.join(FRONTEND_PLATFORM_MAP)}",
                )
            backend_platforms.append(FRONTEND_PLATFORM_MAP[key])

        try:
            platform_contents = run_content_intelligence(
                text=body.text.strip(),
                platforms=backend_platforms,
            )
        except Exception as exc:
            raise HTTPException(status_code=500, detail=str(exc)) from exc

        results: dict[str, str] = {}
        for backend_name, content in platform_contents.items():
            frontend_id = BACKEND_TO_FRONTEND.get(backend_name)
            if frontend_id:
                results[frontend_id] = content

        if not results:
            raise HTTPException(
                status_code=500,
                detail="No content was generated for the selected platforms.",
            )

        return GenerateResponse(brief=body.text.strip(), results=results)

    @app.get("/")
    def index() -> FileResponse:
        if not INDEX_HTML.is_file():
            raise HTTPException(status_code=404, detail="index.html not found")
        return FileResponse(INDEX_HTML)

    return app


app = create_app()


def main() -> None:
    import uvicorn

    uvicorn.run(
        "content_intelligence.server:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )


if __name__ == "__main__":
    main()
