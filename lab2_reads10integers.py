numbers = []

for i in range(10):
    num = int(input("Enter a number: "))
    numbers.append(num)

positive_numbers = []

for n in numbers:
    if n > 0:
        positive_numbers.append(n)

print("Positive numbers are:")
for p in positive_numbers:
    print(p)

print("Sum of all positive numbers is:", sum(positive_numbers))