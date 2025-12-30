from Controllers.FoodManager import FoodManager
from Views.RestaurantView import RestaurantView
from Views.CartView import CartView
from Views.MainMenuView import MainMenuView

class MainMenu: 
    __Options = {1: "Show Restaurants", 2: "Show FoodItems", 3: "Search Restaurant", 4: "Search FoodItem", 5: "My Cart", 6: "Logout"}
    
    def __init__(self):
        self.FoodManager = FoodManager()
        self.ResView = RestaurantView()
        self.CartView = CartView()
        self.MainView = MainMenuView()

    def ShowRestaurants(self, user):
        self.ResView.display_restaurants(self.FoodManager.Restaurants)
        
        choice = self.ResView.get_restaurant_selection(len(self.FoodManager.Restaurants))
        if choice is not None and choice > 0:
            selected_res = self.FoodManager.Restaurants[choice-1]
            self.ShowRestaurantMenu(selected_res, user)

    def ShowRestaurantMenu(self, restaurant, user):
        while True:
            all_items = self.ResView.display_menu(restaurant)
            
            choice = self.ResView.get_item_selection(len(all_items))
            if choice is None: # Invalid input loop handled in view? No, view just returns None or valid. 
                # Wait, view 'get_item_selection' handles input. If 0 break.
                # If None, it already printed invalid.
                continue
            
            if choice == 0:
                break

            # Valid choice
            selected_item = all_items[choice-1]
            qty = self.ResView.get_quantity(selected_item.Name)
            if qty > 0:
                success, msg = user.Cart.add_item(selected_item, qty)
                self.CartView.display_msg(msg)

    def ShowFoodItems(self, user):
        all_items_map = {}
        idx = 1
        # Prepare data for view
        view_data = {} # {idx: (item, res_name)}
        item_lookup = {}
        
        for res in self.FoodManager.Restaurants:
            for menu in res.FoodMenus:
                for item in menu.FoodItems:
                    view_data[idx] = (item, res.Name)
                    item_lookup[idx] = item
                    idx += 1
        
        self.ResView.display_food_items(view_data)
        
        choice = self.ResView.get_item_selection(len(item_lookup))
        if choice and choice > 0:
            selected_item = item_lookup[choice]
            qty = self.ResView.get_quantity(selected_item.Name)
            if qty > 0:
                success, msg = user.Cart.add_item(selected_item, qty)
                self.CartView.display_msg(msg)

    def SearchRestaurant(self, user):
        query = self.ResView.get_search_query("restaurant")
        found = [r for r in self.FoodManager.Restaurants if query in r.Name.lower()]
        self.ResView.display_search_results(found, "restaurant")

    def SearchFoodItem(self, user):
        query = self.ResView.get_search_query("food")
        found = []
        for res in self.FoodManager.Restaurants:
             for menu in res.FoodMenus:
                for item in menu.FoodItems:
                    if query in item.Name.lower():
                        found.append((item, res))
        
        self.ResView.display_search_results(found, "food")

    def MyCart(self, user):
        self.CartView.display_cart(user.Cart.items)
        if user.Cart.items:
             act = self.CartView.get_checkout_confirmation()
             if act.lower() == 'yes' or act.lower() == 'y':
                 user.Cart.clear()
                 self.CartView.display_msg("Order placed successfully! Thank you for ordering.")
             else:
                 self.CartView.display_msg("Checkout cancelled.")

    def Start(self, user):
        self.MainView.display_msg(f"\nWelcome {user.Name}!")
        while True:
            self.MainView.display_options(MainMenu.__Options)
            
            choice = self.MainView.get_choice()
            
            if choice == 6: # Logout
                self.MainView.display_msg("Logged out.")
                break
            
            if choice in MainMenu.__Options:
                method_name = MainMenu.__Options[choice].replace(" ", "")
                method = getattr(self, method_name)
                method(user)
            else:
                self.MainView.display_msg("Invalid Choice.. Please Retry")