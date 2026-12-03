"""def total_calc(bill_amount, tip_perc):
    # Define the function to calculate the bill
    total = bill_amount*(1 + 0.01 * tip_perc)
    total = round(total, 2)
    print(f"Please pay ${total}")

    # specify only bill amount
    # default value of tip percentage is used

total_calc(225, 25)"""

# define function to calculate cube
"""def cube(number):
    return number*number*number

# Define a function which will execute cube function if the user entered number is divisible by 3
def by_three(number):
    if number % 3 == 0:
        return cube(number)
    else:
        return False

# Display result

print(by_three(15))
print(by_three(17))"""

def factorial(x):
    '''this is a recursive function to find the factorial of an integer'''

    if x == 0 or x == 1:
        return 1
    else:
        # Calling function inside a function
        return x * factorial(x - 1)

# Display result
print(factorial.__doc__)
print("The factorial of 0: ", factorial(0))
print("The factorial of 1: ", factorial(1))
print("The factorial of 2: ", factorial(2))
print("The factorial of 5: ", factorial(5))
print("The factorial of 10: ", factorial(10))