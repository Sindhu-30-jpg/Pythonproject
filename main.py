from payment import GooglePay, PhonePay
from customer import Customer
from restaurant import Restaurant
from cart import Cart

print("Welcome to ZingZing Mall")

name = input("Enter your name: ")
mobile = input("Enter your mobile number: ")

customer = Customer(name, mobile)

restaurants = {
    "1": Restaurant("Creamstone", {
        "1": ("Sithaphal Ice Cream", 399),
        "2": ("Chocolate", 160),
        "3": ("Sapota", 199),
        "4": ("Mango", 180)
    }),
    "2": Restaurant("KFC", {
        "1": ("Chicken Popcorn", 349),
        "2": ("Pepsi", 70),
        "3": ("Wings", 199),
        "4": ("Nuggets", 180)
    }),
    "3": Restaurant("McDonalds", {
        "1": ("Chicken Lollipop", 399),
        "2": ("Hotdog", 160),
        "3": ("French Fries", 199),
        "4": ("Chicken Burger", 180)
    }),
    "4": Restaurant("Dominos", {
        "1": ("Large Pizza", 399),
        "2": ("Medium Pizza", 160),
        "3": ("Burger", 199),
        "4": ("Soft Drinks", 180)
    }),
    "5": Restaurant("Starbucks", {
        "1": ("Black Coffee", 399),
        "2": ("Hot Chocolate", 160),
        "3": ("Espresso", 199),
        "4": ("Cold Coffee", 180)
    })
}

print("\nSelect Restaurant:")
print("1. Creamstone 2. KFC 3. McDonalds 4. Dominos 5. Starbucks")

choice = input("Enter choice: ")

if choice not in restaurants:
    print("Invalid choice!")
    exit()

restaurant = restaurants[choice]
restaurant.show_menu()

cart = Cart(restaurant, customer)

while True:
    item = input("Enter item number (or 'done'): ")
    if item == "done":
        break
    if item in restaurant.menu:
        name, price = restaurant.menu[item]
        cart.add_items(name, price)
        print(f"{name} added")
    else:
        print("Invalid item")

cart.order_summary()

amount = cart.calculate_total()

print("\nPayment Method: 1.GooglePay 2.PhonePay")
pay_choice = input("Enter choice: ")

if pay_choice == "1":
    payment = GooglePay()
elif pay_choice == "2":
    payment = PhonePay()
else:
    print("Invalid payment option")
    exit()

payment.pay(amount)