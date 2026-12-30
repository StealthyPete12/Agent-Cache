"""The six tools the shop assistant can use.

Every tool returns a plain dictionary with a "status" of "ok", "not_found" or
"rejected", so the result can be turned into text for Claude and logged.
Money is in cents.
"""

import re
from datetime import datetime, timezone

CURRENCY = "ZAR"


def _words(text):
    """Split text into lowercase words, ignoring punctuation."""
    return re.findall(r"[a-z0-9]+", text.lower())


# ---------- Lookups: the same for every customer ----------

def get_product(store, name):
    """Find every product whose name, brand or size contains all the words given."""
    wanted = _words(name)
    matches = []
    for sku, product in store.products.items():
        size = product["size"]
        # The size is included with and without its space, so "2kg" and "2 kg" both work.
        searchable = _words(f"{product['name']} {product['brand']} {size} {size.replace(' ', '')}")
        if wanted and all(word in searchable for word in wanted):
            matches.append({"sku": sku, **product})

    if not matches:
        return {"status": "not_found", "message": f"No product matches '{name}'."}
    return {"status": "ok", "products": matches}


def get_price(store, sku):
    """Return today's price for one product."""
    if sku not in store.prices:
        return {"status": "not_found", "message": f"No product has the SKU '{sku}'."}
    return {"status": "ok", "sku": sku, "price_cents": store.prices[sku], "currency": CURRENCY}


def get_stock(store, sku):
    """Return how many units of one product are available."""
    if sku not in store.stock:
        return {"status": "not_found", "message": f"No product has the SKU '{sku}'."}
    return {"status": "ok", "sku": sku, "units_available": store.stock[sku]}


def search_policy(store, query):
    """Return every policy that has a keyword appearing in the query."""
    text = " " + " ".join(_words(query)) + " "
    matches = []
    for policy_id, policy in store.policies.items():
        # The spaces stop "pay" from matching inside a longer word.
        if any(f" {keyword} " in text for keyword in policy["keywords"]):
            matches.append({"policy_id": policy_id, "title": policy["title"],
                            "version": policy["version"], "text": policy["text"]})

    if not matches:
        return {"status": "not_found", "message": f"No policy matches '{query}'."}
    return {"status": "ok", "policies": matches}


# ---------- Personal: belongs to one customer ----------
# customer_id must come from your program (who is logged in), never from Claude.

def get_order_status(store, customer_id, order_id):
    """Return one order, but only to the customer who placed it."""
    order = store.orders.get(order_id)
    # Same reply for "doesn't exist" and "isn't yours", so nobody can discover other people's orders.
    if order is None or order["customer_id"] != customer_id:
        return {"status": "not_found", "message": f"You have no order '{order_id}'."}

    items = [{**item, "name": store.products[item["sku"]]["name"]} for item in order["items"]]
    return {"status": "ok", "order_id": order_id, "order_status": order["status"],
            "placed_at": order["placed_at"], "items": items,
            "total_cents": sum(item["quantity"] * item["unit_price"] for item in items),
            "currency": CURRENCY}


# ---------- Action: changes the shop, so it must run every time ----------

def place_order(store, customer_id, sku, quantity):
    """Buy one product. Every check happens before anything is changed."""
    if customer_id not in store.customers:
        return {"status": "rejected", "message": "Unknown customer."}
    if sku not in store.products:
        return {"status": "rejected", "message": f"No product has the SKU '{sku}'."}
    if type(quantity) is not int or quantity < 1:
        return {"status": "rejected", "message": "Quantity must be a whole number of 1 or more."}

    # Read straight from the shop, never from a cache.
    available = store.stock[sku]
    unit_price = store.prices[sku]
    if quantity > available:
        return {"status": "rejected", "message": f"Only {available} available.", "units_available": available}

    last_number = max((int(order_id.split("-")[1]) for order_id in store.orders), default=5000)
    order_id = f"ORD-{last_number + 1}"
    store.stock[sku] -= quantity
    store.orders[order_id] = {
        "customer_id": customer_id,
        "status": "processing",
        "placed_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "items": [{"sku": sku, "quantity": quantity, "unit_price": unit_price}],
    }
    return {"status": "ok", "order_id": order_id, "sku": sku, "quantity": quantity,
            "unit_price_cents": unit_price, "total_cents": quantity * unit_price, "currency": CURRENCY}
