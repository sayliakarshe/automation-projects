from browser_use import Agent, Browser, ChatBrowserUse
from dotenv import load_dotenv
from datetime import datetime
import asyncio
import json
import os
import re

load_dotenv()

STORES = [
    {"name": "Dirk", "url": "https://www.dirk.nl/aanbiedingen"},
    {"name": "Jumbo", "url": "https://www.jumbo.com/aanbiedingen"},
    {"name": "ALDI", "url": "https://www.aldi.nl/aanbiedingen.html"},
    {"name": "Albert Heijn", "url": "https://www.ah.nl/bonus"},
]

stores_formatted = "\n".join(f"- {s['name']}: {s['url']}" for s in STORES)


async def run_bonus_agent():
    llm = ChatBrowserUse()
    browser = Browser()

    agent = Agent(
        task=f"""
IMPORTANT: Your final answer MUST be a raw JSON array only. No text, no explanation, no markdown — just the JSON.

Visit each store's bonus/deals page below and collect all currently listed bonus products with their prices.

Stores:
{stores_formatted}

For each store:
1. Navigate to the URL.
2. Scroll through the page to load all visible bonus/deals products.
3. For each bonus product collect: product_name and product_price (numeric, no € symbol).

Your final answer must be ONLY this JSON structure — nothing else before or after:

[
  {{
    "store": "Dirk",
    "products": [
      {{"product_name": "...", "product_price": 0.00}},
      {{"product_name": "...", "product_price": 0.00}}
    ]
  }},
  {{
    "store": "Jumbo",
    "products": [
      {{"product_name": "...", "product_price": 0.00}}
    ]
  }},
  {{
    "store": "ALDI",
    "products": [
      {{"product_name": "...", "product_price": 0.00}}
    ]
  }},
  {{
    "store": "Albert Heijn",
    "products": [
      {{"product_name": "...", "product_price": 0.00}}
    ]
  }}
]

Rules:
- Output ONLY valid JSON. Do not write any sentences or summaries.
- product_price must be a number (e.g. 1.29), never a string with € symbols.
- If a price is shown as a range or "vanaf" price, use the lowest price.
- If a product has no clear price, set product_price to null.
- Collect as many bonus products as visible on the page (aim for at least 20 per store if available).
""",
        llm=llm,
        browser=browser,
    )

    history = await agent.run()
    return history


def parse_bonus_data(raw: str) -> list[dict]:
    raw = raw.replace('\\"', '"')
    match = re.search(r"\[.*\]", raw, re.DOTALL)
    if not match:
        return []
    return json.loads(match.group())


if __name__ == "__main__":
    history = asyncio.run(run_bonus_agent())

    now = datetime.now()
    raw = history.final_result() or ""

    bonus_data = parse_bonus_data(raw)

    output = {
        "date": now.strftime("%Y-%m-%d"),
        "day": now.strftime("%A"),
        "stores": bonus_data,
    }

    os.makedirs("groceries_agent/results", exist_ok=True)
    filename = f"groceries_agent/results/bonus_{now.strftime('%Y-%m-%d_%A')}.json"
    with open(filename, "w") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    print(f"Saved to {filename}\n")
    for store in bonus_data:
        print(f"{store['store']} — {len(store.get('products', []))} bonus products")
        for p in store.get("products", [])[:5]:
            price = f"€{p['product_price']}" if p.get("product_price") is not None else "n/a"
            print(f"  {p['product_name']}: {price}")
        print()
