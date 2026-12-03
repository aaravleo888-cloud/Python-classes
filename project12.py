print("===================")
print("Grocery biller ")
print("===================")
customer_served = 0
low_price = 0
middle_price = 0
high_price = 0
items_billed = 0
item_neededtobill = 0
customer_total = 0
billing = True
total_money = 0

while billing:
    name = input("Hi!, What is your name: ")
    items_billed = int(input(f"So {name}, how many items are you billing today: "))
    if items_billed <= 0:
        print("Invalid amount, please put the number of items you are billing")
        continue

    print(f"Billing items for {name}")
    customer_served = 0
    item_neededtobill = 1
    while item_neededtobill <= items_billed:
        item_name = input("What is the item's name: ")
        price = int(input("What is the price of the product: "))
        quantity = int(input("How much of this item do you want: "))

        if price <= 0 or quantity <= 0:
            print("Invalid price or quantity, please try again")
            continue

        item_total = price * quantity
        print(f"{item_name}: {quantity} X {price} = {item_total}")
        customer_total += item_total

        if price < 50:
            low_price += quantity
        elif price <= 100 and price > 50:
            middle_price += quantity
        else:
            high_price += quantity

        item_neededtobill += 1

    customer_served += 1
    total_money += customer_total

    print(f"Total billing for {name}: {customer_total}")

    again = input("Next customer (yes/no): ")

    if again != "yes":
        billing = False



