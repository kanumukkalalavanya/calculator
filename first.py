num1 = float(input("Enter the 1st num:"))
num2 = float(input("Enter the 2nd num:"))
operation = input("enter the operation:")

if operation == "+":
    print(num1+num2)
elif operation == "-":
    print(num1-num2)
elif operation == "*":
    print(num1*num2)
elif operation == "/":
    print(num1/num2)

else:
    print("code ended!!!")