

print(" Welcome to Quick Bite Fast Food ")


name = input("Enter your name: ")
print(f"\nHello {name}!  Welcome to Quick Bite!\n")


menu = {
    "1": {"item": "Burger", "price": 2},
    "2": {"item": "Pizza Slice", "price": 1.5},
    "3": {"item": "Hot Dog", "price": 1},
    "4": {"item": "Chicken Wrap", "price": 2.5},
    "5": {"item": "Fries", "price": 1},
    "6": {"item": "Soda", "price": 0.5},
    "7": {"item": "Ice Cream", "price": 1.2},
    "8": {"item": "Chicken & Chips", "price": 3}
}

cart = []
total = 0


print(" MENU")
for key, value in menu.items():
    print(f"{key}. {value['item']} - ${value['price']}")


while True:
    choice = input("\nEnter item number (or 'done'): ")

    if choice == "done":
        break

    if choice in menu:
        cart.append(menu[choice])
        total += menu[choice]["price"]
        print(f"Added {menu[choice]['item']} 🛒")
    else:
        print("Invalid choice!")


vat = total * 0.15
final_total = total + vat


print("\n PAYMENT OPTIONS:")
print("1. Cash")
print("2. Card")
print("3. EcoCash")

payment = input("Choose payment method: ")


customers = []
customers.append(name)


print("\n BILL SUMMARY")
print("Customer:", name)

print("\nItems Bought:")
for item in cart:
    print(f"- {item['item']} : ${item['price']}")

print(f"\nSubtotal: ${total}")
print(f"VAT (15%): ${vat}")
print(f"TOTAL BILL: ${final_total}")

print(f"\n Paid using: {payment}")


print("\n SUPPORT MESSAGE")
print("“Good food, good mood — we are always here for you!” ")


print(f"\n Thank you {name} for buying with us!  Come again soon!")