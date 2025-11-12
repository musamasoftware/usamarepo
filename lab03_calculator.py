num1=int(input("Enter a number: "))
num2=int(input("Enter second number: "))

operation=str (input("Select operation + - * /"))

def calc(n1,n2,op):
    if op=="+":
        return n1+n2

    elif op=="-":
        return n1-n2

    elif op=="/":
        return n1/n2

    else:
        return n1*n2

print(calc(num1,num2,operation))