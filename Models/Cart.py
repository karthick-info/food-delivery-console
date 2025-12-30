from Models.Fooditems import FoodItem

class Cart:
    def __init__(self):
        self.items = {} # dictionary of FoodItem -> quantity

    def add_item(self, food_item, quantity=1):
        if not isinstance(food_item, FoodItem):
            return False, "Invalid Food Item"
        
        if food_item in self.items:
            self.items[food_item] += quantity
        else:
            self.items[food_item] = quantity
        return True, f"{quantity} {food_item.Name} added to cart."

    def remove_item(self, food_item):
        if food_item in self.items:
            del self.items[food_item]
            return True, f"{food_item.Name} removed from cart."
        else:
            return False, "Item not in cart."

    def clear(self):
        self.items.clear()
