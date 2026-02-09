import asyncio
import sys
import os

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), "../src"))

from logic import search_factcheck, get_latest_factchecks

async def main():
    print("Testing get_latest_factchecks...")
    latest = await get_latest_factchecks()
    print(f"Found {len(latest)} reports.")
    for item in latest[:3]:
        print(f"- {item['title']} ({item['url']})")

    print("\nTesting search_factcheck('地震')...")
    search = await search_factcheck("地震")
    print(f"Found {len(search)} results.")
    for item in search[:3]:
        print(f"- {item['title']} ({item['url']})")

if __name__ == "__main__":
    asyncio.run(main())
