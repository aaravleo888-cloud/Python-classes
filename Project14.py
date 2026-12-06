print("===== ART STORE BILLING =====")
def greeting_message():
    print("Welcome to the art store, paint tools new for you\n")

greeting_message()
name = input("What is your name: ")
amount_paint = int(input(f"Ok {name}, how much paint bottles would you like: "))
money_paint = int(input("How much is each bottle of paint: "))
def total_pay(price, bottles):
    total = price * bottles
    return total

total_amount = total_pay(amount_paint, money_paint)
rounded_total = round(total_amount, 2)
print(f"Total cost: {rounded_total}$")
customer_paid = float(input(f"Please pay {rounded_total}$: "))
def total_change(paid, total):
    change = paid - total
    return change

change_left = total_change(customer_paid, rounded_total)
rounded_change = round(change_left, 2)

def thanks_message(bottle_sold):
    if bottle_sold > 5:
        return "Thanks soo much for the support"
    else:
        return "Thanks for coming"

closing_message = thanks_message(amount_paint)

print("===== RECEIPT =====")
print("Price per bottle", money_paint)
print("Total cost", rounded_total)
print("Amount paid", customer_paid)
print("Change paid", rounded_change)
print(closing_message)
print("====================")