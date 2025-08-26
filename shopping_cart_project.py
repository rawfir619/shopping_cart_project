# --- Product, Customer, CartItems, Cart classes ---


# Product class represents an item in the store
class Product:
    def __init__(self, name, price, stock):
        self.name = name  # Name of the product
        self.price = price  # Price of a single unit
        self.stock = stock  # Available stock

    def __str__(self):
        # String representation for printing
        return f"{self.name} - ${self.price} - {self.stock} in stock"


# Customer class represents a buyer
class Customer:
    def __init__(self, name):
        self.name = name  # Customer's name

    def __str__(self):
        # String representation for printing
        return self.name


# CartItems class represents a product in the cart with a quantity
class CartItems:
    def __init__(self, product, quantity):
        self.product = product  # Product object
        self.quantity = quantity  # Number of units added to cart

    def get_total_price(self):
        # Calculate total price for this cart item
        return self.product.price * self.quantity


# Cart class manages all items a customer adds
class Cart:
    def __init__(self, customer):
        self.customer = customer  # Customer object
        self.cart = []  # List to store CartItems objects

    def add_to_cart(self, product, quantity):
        # Add a product to the cart
        self.cart.append(CartItems(product, quantity))

    def calculate_total(self):
        # Calculate total price of all items in the cart
        total_price = 0
        for item in self.cart:
            total_price += item.get_total_price()
        return total_price

    def display_cart(self):
        # Display all items in the cart along with total
        print(f"Shopping Cart of {self.customer}")
        for item in self.cart:
            print(f"{item.product.name} x {item.quantity} = ${item.get_total_price()}")
        print(f"Total: ${self.calculate_total()}")


# --- Importing ABC just before Payment classes ---
from abc import ABC, abstractmethod


# --- Payment classes ---


# Abstract class for Payment
class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        # Abstract method that must be implemented by subclasses
        pass


# CreditCard payment implementation
class CreditCard(Payment):
    def pay(self, amount):
        # Payment logic for credit card
        print(f"Paid ${amount} using credit card")


# PayPal payment implementation
class PayPalCard(Payment):
    def pay(self, amount):
        # Payment logic for PayPal
        print(f"Paid ${amount} using PayPal")


# --- Example usage ---

# Create products
laptop = Product("Laptop", 10000, 10)
phone = Product("iPhone", 20000, 20)

# Input customer name and create Customer object
customer_name = input(f"🛒 Please enter customer name: ")
customer1 = Customer(customer_name)

# Create Cart for this customer
cart1 = Cart(customer1)

# Add items to cart
cart1.add_to_cart(laptop, 1)  # 1 Laptop
cart1.add_to_cart(phone, 2)  # 2 iPhones

# Display cart contents and total
cart1.display_cart()

# Minimal checkout integration
payment_choice = input("Choose payment method: 1) Credit Card 2) PayPal: ")
if payment_choice == "1":
    payment = CreditCard()
else:
    payment = PayPalCard()

# Pay the total amount
payment.pay(cart1.calculate_total())
