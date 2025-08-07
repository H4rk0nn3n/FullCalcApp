def calculate(number1, number2, op_selected): # Defining the function that will calculate the result
    if op_selected == "+": # If statements to check the operation selected
        return number1 + number2
    elif op_selected == "-":
        return number1 - number2
    elif op_selected == "*":
        return number1 * number2
    elif op_selected == "/":
        return number1 / number2
    elif op_selected == "**":
        return number1 ** number2
    else:
        raise ValueError("Please enter a valid operation") #In case the operation is not valid , raise an error


def main(): # Main function to run the program
    number1 = int(input("Please enter the first number: "))
    number2 = int(input("Please enter the second number: "))
    op_selected = input("Please enter the operation: + , - , * , / , **: ")
    try:
        result = calculate(number1, number2, op_selected)
        print(f"The result is {result}")
    except Exception as e:
        print(e)

if __name__ == "__main__":
    main()