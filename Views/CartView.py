class CartView:
    def display_cart(self, items):
        if not items:
            print("Cart is empty.")
            return

        print("\n--- Your Cart ---")
        total = 0
        for item, qty in items.items():
            cost = item.Price * qty
            print(f"{item.Name} x {qty} : {cost}")
            total += cost
        print(f"Total Amount: {total}")
        print("-----------------")

    def get_checkout_confirmation(self):
        return input("Do you want to place the order? (yes/no): ")

    def display_msg(self, msg):
        print(msg)
