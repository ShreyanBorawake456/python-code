num  = int(input("enter your number"))

for i in range(num+1):
    if i*i == num:
        print("the square root of", num, "is", i)
        break
else:
    print("the square root of", num, "is not an integer")