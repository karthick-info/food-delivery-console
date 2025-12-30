class MainMenuView:
    def display_options(self, options):
        print("\n--- Main Menu ---")
        for option in options:
            print(f"{option}: {options[option]}")

    def get_choice(self):
        try:
            return int(input("Please Enter Your Choice : "))
        except ValueError:
            return None

    def display_msg(self, msg):
        print(msg)
