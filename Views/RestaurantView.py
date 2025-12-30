class RestaurantView:
    def display_restaurants(self, restaurants):
        print("\n--- Restaurants ---")
        for i, res in enumerate(restaurants, 1):
            print(f"{i}. {res.Name} (Rating: {res.Rating}, Location: {res.Location})")

    def get_restaurant_selection(self, max_choice):
        try:
            choice = int(input("\nSelect a restaurant to view menu (0 to go back): "))
            if 0 <= choice <= max_choice:
                return choice
            print("Invalid choice.")
            return None
        except ValueError:
            print("Invalid input.")
            return None

    def display_menu(self, restaurant):
        print(f"\n--- Menu for {restaurant.Name} ---")
        all_items = []
        idx = 1
        for menu in restaurant.FoodMenus:
            print(f"\n{menu.Name}:")
            for item in menu.FoodItems:
                print(f"  {idx}. {item.Name} - {item.Price} (Rating: {item.Rating})")
                all_items.append(item)
                idx += 1
        return all_items

    def get_item_selection(self, max_choice):
        print("\nSelect an item number to add to cart (0 to go back): ")
        try:
            choice = int(input())
            if 0 <= choice <= max_choice:
                return choice
            print("Invalid item number.")
            return None
        except ValueError:
            print("Invalid input.")
            return None

    def get_quantity(self, item_name):
        try:
            return int(input(f"Enter quantity for {item_name}: "))
        except ValueError:
            print("Invalid quantity.")
            return 0

    def display_food_items(self, items_with_res):
        print("\n--- All Food Items ---")
        for idx, (item, res_name) in items_with_res.items():
            print(f"{idx}. {item.Name} - {item.Price} (at {res_name})")

    def display_search_results(self, results, type_="restaurant"):
        if not results:
            print(f"No {type_} found.")
            return
        
        print(f"\nFound {type_.capitalize()}s:")
        if type_ == "restaurant":
            for i, res in enumerate(results, 1):
                print(f"{i}. {res.Name}")
        else:
             for i, (item, res) in enumerate(results, 1):
                print(f"{i}. {item.Name} at {res.Name} - {item.Price}")

    def get_search_query(self, entity):
        return input(f"Enter {entity} name to search: ").lower()
