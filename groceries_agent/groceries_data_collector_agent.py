from browser_use import Agent, Browser, ChatBrowserUse
from dotenv import load_dotenv
from datetime import datetime
import asyncio
import json
import os
import re

load_dotenv()

SHOPPING_LIST = [
  "Leffe Blond abdijbier 6-pack",
  "Pur Natur Bio yoghurt",
  "Sourcy Vitaminwater mango guave",
  "Valle del sole Rode kidney bonen",
  "Valle del sole Zwarte oogbonen",
  "Zonnatura Amandeldrink ongezoet",
  "Klapkrat",
  "Plastic tasje(s)",
  "Bezorgkosten",
  "Petfles klein 0.15",
  "Glazen flesje 0.10",
  "Petfles 0.25",
  "Alsjeblieft, gratis bezorging!",
  "Avocado",
  "Bananen tros",
  "Biologisch Bladspinazie deelblokjes",
  "Biologisch Buffelmozzarella 52+",
  "Biologisch Gember",
  "Biologisch Grasboter makkelijk smeerbaar ongezouten",
  "Biologisch Slamelange rucola veldsla",
  "Biologisch Tuinerwten",
  "Biologisch Zonnebloemolie",
  "Blauwe bessen",
  "Bospeen",
  "Finest Red Nederlandse trostomaten",
  "Frambozen",
  "Graffiti aubergine",
  "Granaatappel",
  "Hollands groentenpannetje",
  "Ijsbergsla",
  "Komkommer",
  "Liefde & Passie Petit volkoren gesneden",
  "Mandarijnen",
  "Nederlandse aardbeien",
  "Protein pudding chocoladesmaak",
  "Rode uien",
  "Roerbakgroente Mexicaans",
  "Scharrel kipdijfilet",
  "Terra Biologisch falafel tomaat basilicum",
  "Terra Ongebrande walnoten",
  "Vastkokende aardappelen",
  "Veldsla",
  "Verse scharreleieren M",
  "Wereldse hapjes karaage kip",
  "Dr. Oetker Big Americans pizza cheese onion",
  "Iliada Kalamata extra vierge olijfolie",
  "John West Tonijnstukken in water"
]


DUTCH_ONLINE_SHOPS = [
    {"name": "Albert Heijn", "url": "https://www.ah.nl"},
    {"name": "Jumbo", "url": "https://www.jumbo.com/"},
    # {"name": "Picnic", "url": "https://www.picnic.app/nl"},
    {"name": "Aldi", "url": "https://www.aldi.nl"},
    {"name": "Lidl", "url": "https://www.lidl.nl"},
     {"name": "Dirk", "url": "https://www.dirk.nl/"}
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
            products[product][short] = {
                "product_name": details.get("product_name"),
                "price": details.get("price"),
                "unit": details.get("unit"),
                "price_per_unit": details.get("price_per_unit"),
                "available": details.get("available"),
                "offer": details.get("offer"),
            }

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
