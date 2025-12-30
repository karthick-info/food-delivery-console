# Online Food Ordering System (Console Based)

A robust, console-based food ordering application built with Python. This project demonstrates a clean **MVC (Model-View-Controller)** architecture, separating data logic, user interface, and control flow.

## 🚀 Features

- **User Authentication**:
  - Secure Login and Registration system.
  - **Guest Actions**: Quick access for guest users.
  - User session management.
- **Restaurant & Menu Browsing**:
  - View a list of available restaurants with ratings and locations.
  - Browse detailed menus for each restaurant (Veg, Non-Veg, Chinese, etc.).
  - Search functionality for **Restaurants** and **Food Items**.
- **Shopping Cart**:
  - Add items to your personal cart with adjustable quantities.
  - View cart summary with total cost calculation.
  - Checkout system to place orders.
- **MVC Architecture**:
  - **Models**: Handles data (User, Restaurant, Cart, etc.).
  - **Views**: Handles all console input/output (AuthView, RestaurantView, etc.).
  - **Controllers**: Manages logic and communication between Models and Views.

## 📂 Project Structure

```
food ordering/
├── Controllers/        # Business Logic
│   ├── FoodManager.py  # A dummy database manager for Restaurants/Menus
│   └── MainMenu.py     # Main application controller
├── Models/             # Data Entities
│   ├── User.py
│   ├── Restaurant.py
│   ├── FoodItem.py
│   ├── Cart.py
│   ├── UserManager.py
│   └── ...
├── Views/              # User Interface (Console I/O)
│   ├── AuthView.py
│   ├── RestaurantView.py
│   ├── CartView.py
│   └── MainMenuView.py
├── FoodApp.py          # Application Core & Auth Controller
└── main.py             # Entry Point
```

## 🛠️ Prerequisites

- Python 3.x installed on your system.

## 🏃‍♂️ How to Run

1.  Open your terminal or command prompt.
2.  Navigate to the project directory:
    ```bash
    cd "path/to/food ordering"
    ```
3.  Run the application:
    ```bash
    python main.py
    ```

## 📖 Usage Guide

1.  **Start**: Run the app. You will see the Welcome screen.
2.  **Register/Login**: 
    - Choose `2` to register if you are a new user.
    - Choose `1` to login with your email and password.
    - Choose `3` for Guest Login to explore quickly.
3.  **Main Menu**:
    - **Show Restaurants**: Lists all places. Select one to see its menu.
    - **Search**: Find specific food (e.g., "Biriyani") or restaurants.
    - **Add to Cart**: When viewing items, enter the item number and quantity.
4.  **Checkout**: 
    - Select **My Cart** from the main menu.
    - Review your items and total bill.
    - Confirm checkout to place the order.

## 📝 Learning Concepts

This project is an excellent example of:
- **Object-Oriented Programming (OOP)**: Inheritance, Polymorphism, Encapsulation.
- **Design Patterns**: MVC Pattern, Singleton (simulated in Managers), Factory methodology.
- **Python Basics**: File I/O structure, Exception handling, Input validation.

---
*Created by [Your Name/ID]*
