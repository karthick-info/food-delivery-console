class AuthView:
    def get_login_input(self):
        print("\n--- Login ---")
        mailid = input("Email Id : ")
        password = input("Password : ")
        return mailid, password

    def get_register_input(self):
        print("\n--- Register ---")
        name = input("Name : ")
        try:
            mobile = int(input("Mobile No : "))
        except ValueError:
            print("Invalid Mobile Number")
            return None
        mailid = input("Email Id : ")
        password = input("Password : ")
        return name, mobile, mailid, password

    def display_message(self, message):
        print(message)

    def display_welcome(self):
        print("<< Welcome to Online Food Ordering System >>")

    def display_auth_menu(self, options):
        print("\n--- Login Menu ---")
        for key in sorted(options.keys()):
            print(f"{key}. {options[key]}")

    def get_choice(self):
        try:
            return int(input("Please Enter Your Choice : "))
        except ValueError:
            return None
