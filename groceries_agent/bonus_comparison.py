import json
import os
import sys
from datetime import datetime

STOPWORDS = {
    "ah", "alle", "jumbo", "1", "de", "beste", "nederlandse", "hollandse",
    "biologisch", "biologische", "bio+", "stuks", "of", "en", "op", "met",
    "kleine", "grote", "verse", "vers", "verpakt", "voordeel", "actie",
    "los", "grams", "gram", "st", "of", "uit", "het", "een", "voor",
    "fijnproevers", "scharrel", "ongeschilde", "geschilde", "geschild",
    "ongeschild", "eetrijp", "gekruide",
}

BRAND_PREFIXES = [
    "1 de Beste ",
    "AH Biologisch ",
    "AH Verse ",
    "AH ",
    "Jumbo fijnproevers ",
    "Jumbo ",
    "Alle Jumbo ",
    "Alle De ",
    "Alle ",
    "Bio+ Biologische ",
    "Bio+ ",
    "ALDI ",
]


def strip_brand(name: str) -> str:
    for prefix in BRAND_PREFIXES:
        if name.startswith(prefix):
            name = name[len(prefix):]
    # Capitalize first letter
    return name[0].upper() + name[1:] if name else name


def normalize_keywords(name: str) -> set[str]:
    name = name.lower()
    for prefix in ["ah ", "1 de beste ", "jumbo ", "alle ", "bio+ ", "aldi "]:
        name = name.replace(prefix, "")
    words = {w.strip(".,()") for w in name.split()} - STOPWORDS
    return {w for w in words if len(w) > 2}


def keyword_overlap(kw_a: set, kw_b: set) -> float:
    if not kw_a or not kw_b:
        return 0.0
    return len(kw_a & kw_b) / len(kw_a | kw_b)


def find_common_products(stores: list[dict]):
    store_products = {}
    for store_data in stores:
        store = store_data["store"]
        store_products[store] = [
            {
                "product_name": p["product_name"],
                "product_price": p["product_price"],
                "keywords": normalize_keywords(p["product_name"]),
            }
            for p in store_data.get("products", [])
        ]

    store_names = list(store_products.keys())
    matched = {store: set() for store in store_names}
    common_groups = []

    for store_a in store_names:
        for idx_a, prod_a in enumerate(store_products[store_a]):
            if idx_a in matched[store_a]:
                continue

            group = {store_a: (idx_a, prod_a)}

            for store_b in store_names:
                if store_b == store_a:
                    continue

                best_score, best_idx = 0.0, None
                for idx_b, prod_b in enumerate(store_products[store_b]):
                    if idx_b in matched[store_b]:
                        continue
                    score = keyword_overlap(prod_a["keywords"], prod_b["keywords"])
                    if score >= 0.4 and score > best_score:
                        best_score, best_idx = score, idx_b

                if best_idx is not None:
                    group[store_b] = (best_idx, store_products[store_b][best_idx])

            if len(group) >= 2:
                for store, (idx, _) in group.items():
                    matched[store].add(idx)
                common_groups.append(group)

    return common_groups, matched, store_products


def build_output(data: dict) -> dict:
    stores = data.get("stores", [])
    date = data.get("date", datetime.now().strftime("%Y-%m-%d"))

    common_groups, matched, store_products = find_common_products(stores)

    common_products = []
    for group in common_groups:
        prices = {
            store: {
                "product_name": prod["product_name"],
                "price": prod["product_price"],
            }
            for store, (_, prod) in group.items()
        }

        valid_prices = {s: p["price"] for s, p in prices.items() if p["price"] is not None}
        best_store = min(valid_prices, key=valid_prices.get) if valid_prices else None

        # Use shortest cleaned name as the display label
        label_store = min(prices, key=lambda s: len(strip_brand(prices[s]["product_name"])))
        display_name = strip_brand(prices[label_store]["product_name"])

        common_products.append({
            "product": display_name,
            "prices": prices,
            "best_deal": {
                "store": best_store,
                "price": valid_prices[best_store],
            } if best_store else None,
        })

    unique_products = [
        {
            "store": store,
            "product_name": prod["product_name"],
            "product_price": prod["product_price"],
        }
        for store, products in store_products.items()
        for idx, prod in enumerate(products)
        if idx not in matched[store]
    ]

    return {
        "date": date,
        "common_products": common_products,
        "unique_products": unique_products,
    }


def print_report(output: dict):
    common = output["common_products"]
    unique = output["unique_products"]

    print(f"\n{'='*60}")
    print(f"  BONUS COMPARISON  —  {output['date']}")
    print(f"{'='*60}")

    print(f"\n--- {len(common)} COMMON PRODUCTS (across multiple stores) ---\n")
    for cp in common:
        best = cp["best_deal"]
        print(f"  {cp['product']}")
        for store, info in cp["prices"].items():
            price_str = f"€{info['price']:.2f}" if info["price"] is not None else "n/a"
            marker = "  ← BEST DEAL" if best and store == best["store"] else ""
            print(f"    {store:<15} {info['product_name']:<45} {price_str}{marker}")
        print()

    print(f"--- {len(unique)} UNIQUE PRODUCTS (store-specific) ---\n")
    current_store = None
    for up in sorted(unique, key=lambda x: x["store"]):
        if up["store"] != current_store:
            current_store = up["store"]
            print(f"  [{current_store}]")
        price_str = f"€{up['product_price']:.2f}" if up["product_price"] is not None else "n/a"
        print(f"    {up['product_name']:<50} {price_str}")
    print()


def main():
    results_dir = "groceries_agent/results"

    if len(sys.argv) > 1:
        filepath = sys.argv[1]
    else:
        bonus_files = sorted(
            f for f in os.listdir(results_dir)
            if f.startswith("bonus_") and "comparison" not in f
        )
        if not bonus_files:
            print("No bonus files found in groceries_agent/results/")
            sys.exit(1)
        filepath = os.path.join(results_dir, bonus_files[-1])

    print(f"Loading: {filepath}")

    with open(filepath, encoding="utf-8") as f:
        data = json.load(f)

    output = build_output(data)

    date = output["date"]
    out_file = os.path.join(results_dir, f"bonus_comparison_{date}.json")
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)
    print(f"Saved JSON to: {out_file}")

    print_report(output)


if __name__ == "__main__":
    main()
