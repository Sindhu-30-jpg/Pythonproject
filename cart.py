class Cart:
    def __init__(self, restaurant, customer):
        self.restaurant = restaurant
        self.customer = customer
        self.items = []

    def add_items(self, item_name, price):
        self.items.append({item_name: price})

    def calculate_total(self):
        return sum(price for item in self.items for price in item.values())

    def order_summary(self):
        print("\nYour Order:")
        for item in self.items:
            for name, price in item.items():
                print(f"{name} : ₹{price}")
        print(f"Total bill: ₹ {self.calculate_total()}")