# A simple python calculator able to do basic arithmetic
# Created by: Daniel Madumere
import os

def get_number(prompt, op=0):
    while True:
        try:
            num = float(input(prompt))
            if op:
                if op == '/' and num == 0:
                    print("Cant Divide By Zero")
                    continue
            return num
        except ValueError:
            print("Please Enter A Valid Number 😠")


def get_operator():
    while True:
        operand = input("Please Choose An Operator(+, -, /, *,): ").strip()
        if operand == '' or operand == ' ':
            print("Please Choose An Operand!")
            continue
        if operand == '+' or operand == '-' or operand == '/' or operand == '*':
            return operand
        print("Please Enter A Valid Operand 😠!")

def calculate(n1, op, n2):
    if op == '+':
        total = n1 + n2
        return total
    elif op == '-':
        total = n1 - n2
        return total
    elif op == '*':
        total = n1 * n2
        return total
    else:
        total = n1 / n2
        return total
    

def clear_screen():
    if os.name == "nt":
        os.system("cls")
    os.system("clear")


def main():
    while True:
        clear_screen()
        print("---My Calculator---")
        num1 = get_number("Enter The First Number: ")
        operator = get_operator()
        num2 =  get_number("Enter The Second Number: ", operator)
        result = calculate(num1, operator, num2)
        print(f"Your Total is: {result:.2f}")
        end = input("Would You Like To Run Another Calculation(yes/no): ")
        if end.strip().lower() in ("yes", "y"):
            print()
            continue
        else:
            print("Thank You For Using My Calculator :)")
            break


if __name__ == "__main__":
    main()