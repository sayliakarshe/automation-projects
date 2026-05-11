import json
from pathlib import Path

RESULTS_DIR = Path(__file__).parent / "results"


def load_latest() -> dict:
    files = sorted(RESULTS_DIR.glob("[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]_*.json"))
    if not files:
        raise FileNotFoundError(f"No result files found in {RESULTS_DIR}")
    with open(files[-1]) as f:
        return json.load(f)


def build_store_lists(prices: list[dict]) -> dict[str, list[dict]]:
    stores: dict[str, list[dict]] = {}

    for item in prices:
        product = item["product"]
        store_prices = {
            k: v["price"]
            for k, v in item.items()
            if k != "product" and isinstance(v, dict) and v.get("price") is not None
        }
        if not store_prices:
            continue

        min_price = min(store_prices.values())
        cheapest_stores = [s for s, p in store_prices.items() if p == min_price]

        # Assign to cheapest store; if tied assign to first alphabetically
        assigned_store = sorted(cheapest_stores)[0]

        if assigned_store not in stores:
            stores[assigned_store] = []
        stores[assigned_store].append({"product": product, "price": min_price})

    # Sort each store list cheapest first
    for store in stores:
        stores[store].sort(key=lambda x: x["price"])

    return stores


if __name__ == "__main__":
    data = load_latest()
    print(f"Comparing prices from: {data['date']} ({data['day']})\n")

    store_lists = build_store_lists(data["prices"])

    output_path = RESULTS_DIR / f"shopping_list_{data['date']}.json"
    with open(output_path, "w") as f:
        json.dump(store_lists, f, indent=2, ensure_ascii=False)

    print(f"Saved to {output_path}\n")
    for store, items in store_lists.items():
        print(f"{store}:")
        for item in items:
            print(f"  {item['product']}: €{item['price']}")
        print()
