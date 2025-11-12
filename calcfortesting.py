num1=int(input("Enter a number: "))
num2=int(input("Enter second number: "))

operation=input("Select operation + - * /")

# calcfortesting.py
def calc(n1, n2, op):
    
    if not isinstance(n1, (int, float)) or not isinstance(n2, (int, float)):
        raise TypeError("Inputs must be numeric")

    if not isinstance(op, str):
        raise ValueError("Operation must be a string")

    if op == "+":
        return n1 + n2
    elif op == "-":
        return n1 - n2
    elif op == "/":
        if n2 == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return n1 / n2
    elif op == "*":
        return n1 * n2
    else:
        raise ValueError("Unsupported operation")

print(calc(num1,num2,operation))