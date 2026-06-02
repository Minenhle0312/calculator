num1 = float(input("Input first number"))
operator = input("Select operator")
num2 = float(input("Input second number"))

def addition(num1, num2):
   answer = num1 + num2
   return answer

def subtraction(num1, num2):
    answer = num1 - num2
    return answer

def multiplication(num1, num2):
    answer = num1 * num2
    return answer

def division(num1, num2):
    if num2 == 0:
        print("Number cannot be 0")
        return None
    answer = num1 / num2
    return answer

if operator == "+":
    result = addition(num1, num2)

elif operator == "-":
    result = subtraction(num1, num2)

elif operator == "*":
    result = multiplication(num1, num2)

elif operator == "/":
    result = division(num1, num2)

else:
    print("invalid operator")
    65

print(result)

while True:
    terminate = input("Input exit letter: ")

    if terminate == "q":
        break

    print("To exit input q")