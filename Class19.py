import math
def multiply(x, y):
        result = x * y
        return result
        exit()

def add(x, y):
        result = x + y
        return result


def subtract(x, y):
        result = x - y
        return result

def divide(x,y):
    try:
        result = x/y
        return result
    except ZeroDivisionError:
        exit()

def square_root(x):
    result = math.sqrt(x)
    return result

try:
    num1 = float(input("Enter a number: "))
    num2 = float(input("Enter another number: "))
except ValueError:
     exit()
operation = input("Do you want to add, subtract, multiply divide, or find the square root of a number. Type square for finding square root : ").lower().strip()
if operation == "add":
    answer = add(num1, num2)
    print(answer)
elif operation == "multiply":
    answer2 = multiply(num1, num2)
    print(answer2)
elif operation == "divide":
    answer3 = divide(num1, num2)
    print(answer3)
elif operation == "subtract":
    answer4 = subtract(num1, num2)
    print(answer4)
elif operation == "square":
    answer5 = square_root(num1)
    print(answer5)
elif operation != "add" or operation != "subtract" or operation != "multiply" or operation != "divide":
    print("Not a valid choice")
    exit()
