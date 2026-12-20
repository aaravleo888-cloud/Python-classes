print("===== PARKING TICKET MANAGER =====")
def calulate_change(paid, price):
    change = paid - price
    return change

ticket_price = 35
print(f"The ticket price is {ticket_price} Dollars")
print("Accepted bills (1, 5, 10, 20, 50, 100)")

total_inserted = 0
bills__inserted = 0

while True:
    bill = int(input("Insert a bill (1, 5, 10, 20, 50, 100)"))

    if bill != 1 and bill != 5 and bill != 10 and bill != 20 and bill != 50 and bill != 100:
        print("Invalid bill, Please try again")
        continue

    total_inserted += bill
    bills__inserted += 1
    print(f"Inserted {bill}. Total so far: {total_inserted}")

    if total_inserted >= ticket_price:
        print("Enough money inserted!")
        break

    change_due = calulate_change(total_inserted, ticket_price)

    print("Getting your ticket ready...")

    if change_due == 0:
        pass
    else:
        print(f"Here is your change: {change_due} Dollars")
        