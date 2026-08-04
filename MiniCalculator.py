print("--------mini calculator--------")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("press 1 for addition")
print("press 2 for subtraction")
print("press 3 for multiplication")
print("press 4 for division")

choice = (input("Enter choice(1/2/3/4): "))

if choice == '1':
    print(num1+num2)
elif choice == '2':
    print(num1-num2)
elif choice == '3':
    print(num1*num2)
elif choice == '4':
    print(num1/num2)
else:
    print("Invalid input")

