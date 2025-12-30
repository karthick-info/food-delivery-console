
from Models.Fooditems import FoodItem
from Models.FoodMenu import FoodMenu
from Models.Restaurant import Restaurant

class FoodManager:
    def __init__(self):
        self.Restaurants = self.__PrepareRestaurants()

    def __PrepareFoodItems(self):
        item1 = FoodItem(name="VegBiriyani", rating=4, price=150, description="...")
        item2 = FoodItem(name="ChickenBiriyani", rating=4.5, price=200, description="...")
        item3 = FoodItem(name="Dosa", rating=4.1, price=50, description="...")
        item4 = FoodItem(name="Idli", rating=4.2, price=60, description="...")
        item5 = FoodItem(name="Noodles", rating=3.8, price=100, description="...")
        return [item1, item2, item3, item4, item5]

    def __PrepareFoodMenus(self):
        FoodItems = self.__PrepareFoodItems()

        menu1 = FoodMenu("Veg")
        menu1.FoodItems = [FoodItems[0], FoodItems[3]]

        menu2 = FoodMenu("Non-Veg")
        menu2.FoodItems = [FoodItems[1], FoodItems[2]]

        menu3 = FoodMenu("Chinese")
        menu3.FoodItems = [FoodItems[4]]

        return [menu1, menu2, menu3]

    def __PrepareRestaurants(self):
        FoodMenus = self.__PrepareFoodMenus()

        res1 = Restaurant("A2b", 5, "Chennai", 10)
        res1.FoodMenus = [FoodMenus[0]]

        res2 = Restaurant("MuniyandiVilas", 4.8, "Bangalore", 8)
        res2.FoodMenus = [FoodMenus[0], FoodMenus[1]]

        res3 = Restaurant("KFC", 4.4, "Coimbatore", 15)
        res3.FoodMenus = [FoodMenus[2]]

        return [res1, res2, res3]