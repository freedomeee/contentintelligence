"""Run Figma html-to-design capture against local pages via hash URL."""
import asyncio
import sys
from urllib.parse import quote

from playwright.async_api import async_playwright

CAPTURES = [
    (
        "02a8d679-f5c4-4604-a5b9-1b6277faf6e5",
        "http://127.0.0.1:8765/index.html",
    ),
    (
        "87d1a7c4-2e8c-4b5a-ae16-7de400fe2402",
        "http://127.0.0.1:8765/index.html?screen=loading",
    ),
    (
        "0a4abfe0-a828-41f2-a546-d36c3c97d77a",
        "http://127.0.0.1:8765/index.html?screen=results",
    ),
]


def capture_url(base: str, capture_id: str) -> str:
    endpoint = quote(
        f"https://mcp.figma.com/mcp/capture/{capture_id}/submit", safe=""
    )
    sep = "&" if "?" in base else "?"
    # hash must follow query string
    base_part, _, query = base.partition("?")
    if query:
        path = f"{base_part}?{query}"
    else:
        path = base
    return (
        f"{path}#figmacapture={capture_id}"
        f"&figmaendpoint={endpoint}&figmadelay=2500"
    )


async def capture_one(page, capture_id: str, base_url: str) -> None:
    url = capture_url(base_url, capture_id)
    print(f"Opening {url}")
    await page.goto(url, wait_until="domcontentloaded", timeout=30000)
    await page.wait_for_timeout(6000)


async def main() -> int:
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page(viewport={"width": 1280, "height": 900})
        for capture_id, base_url in CAPTURES:
            try:
                await capture_one(page, capture_id, base_url)
                print(f"  Submitted {capture_id}")
            except Exception as exc:
                print(f"  FAIL {capture_id}: {exc}", file=sys.stderr)
                await browser.close()
                return 1
        await browser.close()
    print("All captures submitted.")
    return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
