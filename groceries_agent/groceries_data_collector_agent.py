from browser_use import Agent, Browser, ChatBrowserUse
from dotenv import load_dotenv
from datetime import datetime
import asyncio
import json
import os
import re

load_dotenv()

SHOPPING_LIST = [
    "Volle melk",
    "Rode uien 1kg",
    "Trostomaten 1kg",
    "Komkommer 3 stuks",
    "Bospeen 500 gms",
    "Radijs 250 gms",
    "Vastkokende aardappelen 1kg",
    "Yoghurt 1kg",
    "Knoflook",
    "Gember",
    "Blauwe bessen",
    "Bananen 1.5kg",
    "Aardbeien",
    "Avocado",
    "Courgette",
    "Mandarijnen",
    "Sjalotten 500 g",
    "Protein pudding chocoladesmaak",
    "Bloemkool Bio",
    "Broccoli",
    "Sperziebonen",
]

DUTCH_ONLINE_SHOPS = [
    {"name": "Albert Heijn", "url": "https://www.ah.nl"},
    {"name": "Jumbo", "url": "https://www.jumbo.com/"},
    # {"name": "Picnic", "url": "https://www.picnic.app/nl"},
    # {"name": "Aldi", "url": "https://www.aldi.nl"},
]

items_formatted = "\n".join(f"- {item}" for item in SHOPPING_LIST)
shops_formatted = "\n".join(
    f"- {shop['name']} ({shop['url']})" for shop in DUTCH_ONLINE_SHOPS
)


async def run_groceries_agent():
    llm = ChatBrowserUse()
    browser = Browser()

    agent = Agent(
        task=f"""
IMPORTANT: Your final answer MUST be a raw JSON object only. No text, no explanation, no markdown — just the JSON.

Visit these supermarkets and find prices for each item on the shopping list:

Shopping list:
{items_formatted}

Supermarkets:
{shops_formatted}

For each item at each supermarket:
1. Navigate to the website and search for the product.
2. Record the product name, price (numeric, no € symbol), unit, price per unit, availability, and any active offers.

Your final answer must be ONLY this JSON structure — nothing else before or after:

{{
  "stores": {{
    "Albert Heijn": {{
      "Halfvolle melk": {{
        "product_name": "...",
        "price": 0.00,
        "unit": "...",
        "price_per_unit": "...",
        "available": true,
        "offer": "..."
      }}
    }},
    "Jumbo": {{
      "Halfvolle melk": {{
        "product_name": "...",
        "price": 0.00,
        "unit": "...",
        "price_per_unit": "...",
        "available": true,
        "offer": "..."
      }}
    }}
  }},
  "best_value_store": "...",
  "total_per_store": {{"Albert Heijn": 0.00, "Jumbo": 0.00}},
  "notable_deals": [],
  "unavailable_items": []
}}

Rules:
- Output ONLY valid JSON. Do not write any sentences or summaries.
- Prices must be numbers (e.g. 1.29), never strings with € symbols.
- If a product is not found, set price to null and product_name to "Not found".
""",
        llm=llm,
        browser=browser,
    )

    history = await agent.run()
    return history


def parse_prices(raw: str) -> list[dict]:
    raw = raw.replace('\\"', '"')
    match = re.search(r"\{.*\}", raw, re.DOTALL)
    if not match:
        return []
    data = json.loads(match.group())
    stores = data.get("stores", {})

    products: dict[str, dict] = {}
    for store_name, items in stores.items():
        short = "AH" if "Albert Heijn" in store_name else store_name
        for product, details in items.items():
            if product not in products:
                products[product] = {"product": product}
            products[product][short] = details.get("price")

    return list(products.values())


if __name__ == "__main__":
    history = asyncio.run(run_groceries_agent())

    now = datetime.now()
    raw = history.final_result() or ""

    summary = parse_prices(raw)

    output = {
        "date": now.strftime("%Y-%m-%d"),
        "day": now.strftime("%A"),
        "prices": summary,
    }

    os.makedirs("groceries_agent/results", exist_ok=True)
    filename = f"groceries_agent/results/{now.strftime('%Y-%m-%d_%A')}.json"
    with open(filename, "w") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    print(f"Saved to {filename}")
    for row in summary:
        print(row)
