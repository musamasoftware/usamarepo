#Finding if a number is positive or negative
num = int(input("Enter a number: "))

def posneg(n):
    if n>0:
        return "positive"
    elif n<0:
        return "negative"
    else:
        return "zero"
    
print (posneg(num))
    