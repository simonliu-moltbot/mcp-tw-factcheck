import httpx
from bs4 import BeautifulSoup
from config import BASE_URL
import asyncio

API_URL = f"{BASE_URL}/wp-json/wp/v2/posts"

async def fetch_api(params: dict) -> list[dict]:
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    async with httpx.AsyncClient(headers=headers, follow_redirects=True, timeout=15.0) as client:
        resp = await client.get(API_URL, params=params)
        resp.raise_for_status()
        return resp.json()

def clean_html(html_text: str) -> str:
    if not html_text:
        return ""
    soup = BeautifulSoup(html_text, "html.parser")
    return soup.get_text(strip=True)

def process_posts(posts: list[dict]) -> list[dict]:
    results = []
    for post in posts:
        try:
            title = clean_html(post.get("title", {}).get("rendered", ""))
            excerpt = clean_html(post.get("excerpt", {}).get("rendered", ""))
            if not excerpt:
                # Try content if excerpt is empty, but truncate
                content = clean_html(post.get("content", {}).get("rendered", ""))
                excerpt = content[:200] + "..." if content else ""
            
            results.append({
                "title": title,
                "url": post.get("link", ""),
                "date": post.get("date", ""),
                "summary": excerpt
            })
        except Exception:
            continue
    return results

async def search_factcheck(query: str) -> list[dict]:
    try:
        # Search API
        params = {
            "search": query,
            "per_page": 10
        }
        posts = await fetch_api(params)
        return process_posts(posts)
    except Exception as e:
        return [{"title": f"Error: {e}", "url": "", "summary": ""}]

async def get_latest_factchecks() -> list[dict]:
    try:
        params = {
            "per_page": 10
        }
        posts = await fetch_api(params)
        return process_posts(posts)
    except Exception as e:
        return [{"title": f"Error: {e}", "url": "", "summary": ""}]
