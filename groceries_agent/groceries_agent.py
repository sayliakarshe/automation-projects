from browser_use import Agent, Browser, ChatBrowserUse
from dotenv import load_dotenv
from datetime import datetime
import asyncio
import json
import os

load_dotenv()

SHOPPING_LIST = [
    "Volle melk Bio",
    "Brown bread with seeds",
    "Eggs 10-12 pack",
    "Tomatoes 500g",
    "Onions 1kg",
    "Cucumbers 3 pieces",
]

DUTCH_ONLINE_SHOPS = [
    {"name": "Albert Heijn", "url": "https://www.ah.nl"},
    {"name": "Jumbo", "url": "https://www.jumbo.com/"},
    # {"name": "Picnic", "url": "https://www.picnic.app/nl"},
    {"name": "Aldi", "url": "https://www.aldi.nl"},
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
## AI Agent Task: Dutch Grocery Price & Availability Comparison

### Objective:
Find the best prices and current offers for a grocery shopping list across multiple Dutch online supermarkets.

---

### Shopping List:
{items_formatted}

---

### Online Supermarkets to Check:
{shops_formatted}

---

### Step 1: Search Each Supermarket

For each supermarket listed above:
1. Navigate to the supermarket's website.
2. Use the search function to look up each item on the shopping list.
3. If a search bar is available, search for each product by name.

---

### Step 2: Collect Price Information

For each item at each supermarket, record:
- **Product name** (as shown on the website)
- **Price in euros (€)**
- **Unit or quantity** (e.g., per liter, per 6 eggs, per 800g loaf)
- **Price per unit** if shown

---

### Step 3: Check Availability & Current Offers

For each item at each supermarket, also check:
- **In stock / available for delivery?** (Yes / No / Limited)
- **Any active promotions or discounts** (e.g., "2 for €3", "20% off", "Bonus card price")
- **Loyalty/bonus card prices** if different from regular price

---

### Step 4: Return Structured JSON

Your final result MUST be a valid JSON object — no extra text before or after it. Use this exact structure:

{{
  "stores": {{
    "Albert Heijn": {{
      "Volle melk Bio": {{
        "product_name": "...",
        "price": 0.00,
        "unit": "...",
        "price_per_unit": "...",
        "available": true,
        "offer": "..."
      }},
      "Brown bread with seeds": {{ ... }},
      ...
    }},
    "Jumbo": {{ ... }},
    "Aldi": {{ ... }}
  }},
  "best_value_store": "...",
  "total_per_store": {{
    "Albert Heijn": 0.00,
    "Jumbo": 0.00,
    "Aldi": 0.00
  }},
  "notable_deals": ["..."],
  "unavailable_items": ["..."]
}}

---

### Key Requirements:
- All prices must be numeric (no € symbol in price fields).
- If an item cannot be found at a supermarket, set product_name to "Not found" and price to null.
- If a website is unavailable, omit its key from stores and add a note in notable_deals.
- Focus on standard/regular variants of each product.
- Return ONLY the JSON object as your final result.
""",
        llm=llm,
        browser=browser,
    )

    history = await agent.run()
    return history


if __name__ == "__main__":
    history = asyncio.run(run_groceries_agent())

    now = datetime.now()
    raw = history.final_result() or ""

    # Strip markdown code fences if present
    raw = raw.strip()
    if raw.startswith("```"):
        raw = raw.split("\n", 1)[-1]
        raw = raw.rsplit("```", 1)[0].strip()

    try:
        findings = json.loads(raw)
    except json.JSONDecodeError:
        findings = {"raw_result": raw}

    output = {
        "date": now.strftime("%Y-%m-%d"),
        "day": now.strftime("%A"),
        "findings": findings,
    }

    os.makedirs("groceries_agent/results", exist_ok=True)
    filename = f"groceries_agent/results/{now.strftime('%Y-%m-%d_%A')}.json"
    with open(filename, "w") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    print(f"Saved to {filename}")
