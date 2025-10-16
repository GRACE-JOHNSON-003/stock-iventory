import requests

class InventoryEnv:
    def __init__(self):
        self.products = self.fetch_products()
        self.state = 0
        self.holding_cost = 1
        self.shortage_cost = 5
        self.order_cost = 2
        self.selling_price = 10

    def fetch_products(self):
        """Fetch product list from dummyjson API, with fallback if unavailable."""
        url = "https://dummyjson.com/products"
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                return response.json().get("products", [])
            else:
                return [{"id": 1, "title": "Default Product", "stock": 50}]
        except requests.exceptions.RequestException:
            # fallback if no internet connection
            return [{"id": 1, "title": "Default Product", "stock": 50}]

    def select_product(self, product_id):
        """Select product by ID and set its initial stock as environment state."""
        product = next((p for p in self.products if p["id"] == product_id), None)
        if product:
            self.state = max(0, product.get("stock", 0))
        return product or {"id": product_id, "title": "Unknown Product", "stock": 0}

    def step(self, action, demand):
        """Simulate one day of operation with given order quantity and demand."""
        order_qty = action
        starting_stock = self.state
        inventory_after_sales = starting_stock + order_qty - demand

        # Calculate metrics
        sales = min(starting_stock + order_qty, demand)
        revenue = sales * self.selling_price
        holding = max(inventory_after_sales, 0) * self.holding_cost
        shortage = max(0, demand - (starting_stock + order_qty)) * self.shortage_cost
        ordering = order_qty * self.order_cost

        reward = revenue - (holding + shortage + ordering)
        self.state = max(0, inventory_after_sales)

        return self.state, reward
