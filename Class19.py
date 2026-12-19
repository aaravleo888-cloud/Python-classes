def multiply(x, y):
    try:
        result = x * y
        return result
    except ValueError:
        exit()

def add(x, y):
    try:
        result = x + y
        return result
    except ValueError:
        exit()

def subtract(x, y):
    try:
        result = x - y
        return result
    except ValueError:
        exit()

def divide(x,y):
    try:
        result = x/y
        return result
    except ValueError:
        exit()
    except ZeroDivisionError:
        exit()

num1 = float(input("Enter a number: "))
num2 = float(input("Enter another number: "))
operation = input("Do you want to add, subtract, multiply or divide: ")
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
elif operation != "add" or operation != "subtract" or operation != "multiply" or operation != "divide":
    print("Not a valid choice")
    exit()
