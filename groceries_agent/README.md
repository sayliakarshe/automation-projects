# Groceries Agent

Compares grocery prices across Dutch supermarkets and adds the cheapest items to an Albert Heijn cart.

## Setup

Make sure the root `.env` file contains:

```plaintext
BROWSER_USE_API_KEY=your-key
AH_EMAIL=your-ah-email
AH_PASSWORD=your-ah-password
```

---

## Run commands

### 1. Collect prices

Visits Albert Heijn, Jumbo, Aldi, Lidl, and Dirk and collects prices for the shopping list. Saves results to `results/<date>_<day>.json`.

```bash
uv run groceries_agent/groceries_data_collector_agent.py
```

### 2. Compare prices

Reads the latest results file and generates a per-store shopping list with the cheapest options. Saves output to `results/shopping_list_<date>.json`.

```bash
uv run groceries_agent/groceries_data_comparing_agent.py
```

### 3. Add to Albert Heijn cart

Logs into Albert Heijn and adds AH items from the latest shopping list to the cart. Run steps 1 and 2 first.

```bash
uv run groceries_agent/ah_cart_agent.py
```
