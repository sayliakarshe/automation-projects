import json
import asyncio
import os
from pathlib import Path
from datetime import datetime

from browser_use import Agent, Browser, ChatBrowserUse
from dotenv import load_dotenv

load_dotenv()

RESULTS_DIR = Path(__file__).parent / "results"

AH_URL = "https://www.ah.nl"
AH_EMAIL = os.getenv("AH_EMAIL", "")
AH_PASSWORD = os.getenv("AH_PASSWORD", "")


def load_ah_items() -> list[dict]:
    files = sorted(RESULTS_DIR.glob("shopping_list_*.json"))
    if not files:
        raise FileNotFoundError(f"No shopping list files found in {RESULTS_DIR}")
    latest = files[-1]
    print(f"Reading AH items from: {latest.name}")
    with open(latest) as f:
        data = json.load(f)
    ah_items = data.get("AH", [])
    if not ah_items:
        raise ValueError("No AH items found in the shopping list.")
    return ah_items


def format_items(items: list[dict]) -> str:
    return "\n".join(f"- {item['product']} (€{item['price']})" for item in items)


async def run_ah_cart_agent():
    if not AH_EMAIL or not AH_PASSWORD:
        raise EnvironmentError(
            "AH_EMAIL and AH_PASSWORD must be set in the .env file."
        )

    ah_items = load_ah_items()
    items_formatted = format_items(ah_items)
    item_names = [item["product"] for item in ah_items]

    print(f"\nAdding {len(ah_items)} items to Albert Heijn cart:")
    print(items_formatted)
    print()

    llm = ChatBrowserUse()
    browser = Browser()

    task = f"""
⚠️ CRITICAL: You must ONLY add items to the cart. Do NOT click checkout, do NOT place an order, do NOT confirm any purchase. Stop after adding items to the cart.

You are a shopping assistant. Your job is to log into Albert Heijn and add a list of products to the cart.

Step 1 — Log in:
1. Go to {AH_URL}
2. Click the login/account button (usually top-right).
3. Enter email: {AH_EMAIL}
4. Enter password: {AH_PASSWORD}
5. Submit the login form and wait until you are logged in.

Step 2 — Add each product to cart:
For each product in the list below, do the following:
1. Use the search bar on {AH_URL} to search for the product by name.
2. Find the best matching product in the search results.
3. Click "In winkelwagen" (Add to cart) or the + button to add it.
4. Confirm it was added (cart count should increase).
5. Move on to the next product.

Products to add:
{items_formatted}

Rules:
- STOP after adding all items to cart. Never click "Bestellen", "Afrekenen", or any checkout/payment button.
- If a product is not found or out of stock, skip it and continue with the next.
- After all items are processed, report which items were added and which were skipped.
- Do not close the browser until all items have been processed.
"""

    agent = Agent(task=task, llm=llm, browser=browser)
    history = await agent.run()
    return history, item_names


if __name__ == "__main__":
    start = datetime.now()
    history, item_names = asyncio.run(run_ah_cart_agent())

    result = history.final_result() or "No result returned."
    print("\n--- Agent Result ---")
    print(result)
    elapsed = (datetime.now() - start).seconds
    print(f"\nDone in {elapsed}s")
