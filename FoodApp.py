from Models.User import User
from Models.UserManager import UserManager
from Controllers.MainMenu import MainMenu
from Views.AuthView import AuthView

class LoginSystem:
    def __init__(self):
        self.view = AuthView()

    def Login(self):
        # self.view.display_message("\n--- Login ---") # Handled in view
        mailid, password = self.view.get_login_input()
        user = UserManager.FindUser(mailid, password)
        if user:
            self.view.display_message("Login Successful...!")
            menu = MainMenu()
            menu.Start(user)
        else:
            self.view.display_message("Invalid mailid or password..... please retry")

    def Register(self):
        result = self.view.get_register_input()
        if result is None:
            return
        
        name, mobile, mailid, password = result
        user = User(name, mobile, mailid, password)
        success, msg = UserManager.adduser(user)
        self.view.display_message(msg)

    def GuestLogin(self):
        self.view.display_message("Logging in as Guest...")
        user = User("Guest", 0, "guest", "guest")
        menu = MainMenu()
        menu.Start(user)

    def Exit(self):
        self.view.display_message("Thank you for using our Food App... 👋")
        exit()

    def ValidateOption(self, option):
        if hasattr(self, option):
            getattr(self, option)()
        else:
            self.view.display_message("Invalid Option Method")

class FoodApp:
    loginoptions = {1: "Login", 2: "Register", 3: "GuestLogin", 4: "Exit"}

    @staticmethod
    def init():
        view = AuthView()
        view.display_welcome()
        loginsystem = LoginSystem()
        
        while True:
            view.display_auth_menu(FoodApp.loginoptions)
            
            choice = view.get_choice()
            if choice is not None:
                if choice in FoodApp.loginoptions:
                    option_name = FoodApp.loginoptions[choice]
                    loginsystem.ValidateOption(option_name)
                else:
                    view.display_message("Invalid input.. Please Enter the Valid Choice")
            else:
                view.display_message("Invalid input.. Please Enter a Number")