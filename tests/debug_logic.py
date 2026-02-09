import httpx
from bs4 import BeautifulSoup
import asyncio

URL = "https://tfc-taiwan.org.tw/fact-check-reports-all/"

async def main():
    headers = {"User-Agent": "Mozilla/5.0"}
    async with httpx.AsyncClient(headers=headers, follow_redirects=True) as client:
        resp = await client.get(URL)
        html = resp.text

    soup = BeautifulSoup(html, "html.parser")
    articles = soup.find_all("article")
    print(f"Found {len(articles)} articles.")
    for i, art in enumerate(articles):
        print(f"Article {i}: classes={art.get('class')}")
        # Print first few chars of text
        print(f"  Text: {art.get_text(strip=True)[:50]}...")

    # Check for grid items
    grid_items = soup.select(".kt-blocks-post-grid-item, .kadence-post-image, .entry-content div[class*='post']")
    print(f"Found {len(grid_items)} grid items.")
    for i, p in enumerate(grid_items[:5]):
        print(f"Grid Item {i}: classes={p.get('class')}")
        print(f"  Text: {p.get_text(strip=True)[:50]}...")


if __name__ == "__main__":
    asyncio.run(main())
