"""Starting data for the pretend shop. All customers are invented.

Money is stored in cents (R89.99 is 8999), so there are no rounding errors.
Times are in UTC.
"""

class Store:
    def __init__(self):
        self.products = {
            "LAU-001": {"name": "Washing Powder", "brand": "BrightWash", "size": "2 kg", "category": "Laundry",
                        "description": "Auto washing powder for whites and colours."},
            "LAU-002": {"name": "Washing Powder", "brand": "BrightWash", "size": "5 kg", "category": "Laundry",
                        "description": "Auto washing powder for whites and colours, family size."},
            "LAU-003": {"name": "Fabric Softener", "brand": "SoftFold", "size": "1 L", "category": "Laundry",
                        "description": "Lavender fabric softener for hand and machine washing."},
            "CLN-001": {"name": "Dish Soap", "brand": "ClearPlate", "size": "750 ml", "category": "Cleaning",
                        "description": "Lemon dishwashing liquid that cuts through grease."},
            "CLN-002": {"name": "Dishwasher Tablets", "brand": "ClearPlate", "size": "30 pack", "category": "Cleaning",
                        "description": "All-in-one tablets for dishwashing machines."},
            "CLN-003": {"name": "Multi-Surface Cleaner", "brand": "HomeFresh", "size": "500 ml", "category": "Cleaning",
                        "description": "Spray cleaner for kitchen and bathroom surfaces."},
            "ORL-001": {"name": "Toothpaste", "brand": "MintGuard", "size": "100 ml", "category": "Oral Care",
                        "description": "Fluoride toothpaste for daily cavity protection."},
            "ORL-002": {"name": "Toothpaste for Kids", "brand": "MintGuard", "size": "50 ml", "category": "Oral Care",
                        "description": "Strawberry toothpaste for children aged 3 to 6."},
            "ORL-003": {"name": "Toothbrush", "brand": "MintGuard", "size": "2 pack", "category": "Oral Care",
                        "description": "Medium-bristle toothbrushes."},
            "HAI-001": {"name": "Shampoo", "brand": "SilkRoot", "size": "400 ml", "category": "Hair Care",
                        "description": "Daily shampoo for normal hair."},
            "HAI-002": {"name": "Anti-Dandruff Shampoo", "brand": "SilkRoot", "size": "400 ml", "category": "Hair Care",
                        "description": "Shampoo for dry, flaky scalps."},
            "HAI-003": {"name": "Conditioner", "brand": "SilkRoot", "size": "400 ml", "category": "Hair Care",
                        "description": "Moisturising conditioner for normal to dry hair."},
        }

        # Today's selling price in cents, by SKU.
        self.prices = {
            "LAU-001": 8999,
            "LAU-002": 19999,
            "LAU-003": 4499,
            "CLN-001": 3999,
            "CLN-002": 17999,
            "CLN-003": 3499,
            "ORL-001": 2499,
            "ORL-002": 2999,
            "ORL-003": 3999,
            "HAI-001": 6999,
            "HAI-002": 8499,
            "HAI-003": 7499,
        }

        # Units available to sell, by SKU.
        self.stock = {
            "LAU-001": 150,
            "LAU-002": 35,
            "LAU-003": 90,
            "CLN-001": 100,
            "CLN-002": 4,    # nearly sold out
            "CLN-003": 65,
            "ORL-001": 200,
            "ORL-002": 0,    # sold out
            "ORL-003": 120,
            "HAI-001": 80,
            "HAI-002": 45,
            "HAI-003": 60,
        }

        self.customers = {
            "CUST-1001": {"name": "Lerato Mokoena", "email": "lerato.mokoena@example.com",
                          "address": {"street": "14 Sample Street", "city": "Johannesburg", "postal_code": "2001"},
                          "joined_at": "2025-03-12T08:15:00Z"},
            "CUST-1002": {"name": "Daniel Jacobs", "email": "daniel.jacobs@example.com",
                          "address": {"street": "8 Example Road", "city": "Cape Town", "postal_code": "8001"},
                          "joined_at": "2025-07-29T14:40:00Z"},
            "CUST-1003": {"name": "Priya Naidoo", "email": "priya.naidoo@example.com",
                          "address": {"street": "27 Placeholder Avenue", "city": "Durban", "postal_code": "4001"},
                          "joined_at": "2026-01-18T10:05:00Z"},
            "CUST-1004": {"name": "Sipho Dlamini", "email": "sipho.dlamini@example.com",
                          "address": {"street": "3 Test Lane", "city": "Durban", "postal_code": "4001"},
                          "joined_at": "2026-05-06T17:22:00Z"},
            "CUST-1005": {"name": "Emma Botha", "email": "emma.botha@example.com",
                          "address": {"street": "51 Demo Crescent", "city": "Pretoria", "postal_code": "0002"},
                          "joined_at": "2026-12-20T09:30:00Z"},    # no orders yet
        }

        # unit_price is what the customer paid at the time, not today's price.
        self.orders = {
            "ORD-5001": {"customer_id": "CUST-1001", "status": "delivered", "placed_at": "2026-11-03T09:12:00Z",
                         "items": [{"sku": "LAU-001", "quantity": 2, "unit_price": 8499},
                                   {"sku": "LAU-003", "quantity": 1, "unit_price": 4499}]},
            "ORD-5002": {"customer_id": "CUST-1002", "status": "delivered", "placed_at": "2026-11-19T16:45:00Z",
                         "items": [{"sku": "HAI-001", "quantity": 1, "unit_price": 6999},
                                   {"sku": "HAI-003", "quantity": 1, "unit_price": 7499}]},
            "ORD-5003": {"customer_id": "CUST-1003", "status": "cancelled", "placed_at": "2026-12-02T11:30:00Z",
                         "items": [{"sku": "CLN-002", "quantity": 1, "unit_price": 17999}]},
            "ORD-5004": {"customer_id": "CUST-1001", "status": "shipped", "placed_at": "2026-12-27T13:05:00Z",
                         "items": [{"sku": "ORL-001", "quantity": 3, "unit_price": 2499},
                                   {"sku": "ORL-003", "quantity": 1, "unit_price": 3999}]},
            "ORD-5005": {"customer_id": "CUST-1004", "status": "shipped", "placed_at": "2026-12-28T07:50:00Z",
                         "items": [{"sku": "LAU-002", "quantity": 1, "unit_price": 19999}]},
            "ORD-5006": {"customer_id": "CUST-1003", "status": "processing", "placed_at": "2026-12-30T06:20:00Z",
                         "items": [{"sku": "CLN-001", "quantity": 2, "unit_price": 3999},
                                   {"sku": "CLN-003", "quantity": 1, "unit_price": 3499}]},
        }