print("Welcome to my calculator")

print("1. Addition")
print("2. Substraction")
print("3. Multiplication")
print("4. Division")
print("5. Reminder")
print("6. power")
print("7. Square")
print("8. Exit")


while True:
    print("Please Enter any number from 1 to 5")


    choice = input("Enter your choice")
    
    if choice<"1" or choice>"8":
        print("Invalid choice, please choose a number form 1 to 8")
        continue
print("Hello")


    if choice == "1":
        num1= float(input("Enter the first number"))
        num2= float(input("Enter the second number"))
        result=num1+num2
        print(f"The sum of {num1} and {num2} is {result} ")

    elif choice == "2":
        num1= float(input("Enter the first number"))
        num2= float(input("Enter the second number"))
        result=num1-num2
        print(f"The substraction of {num1} and {num2} is {result} ")

    elif choice == "3":
        num1= float(input("Enter the first number"))
        num2= float(input("enter the second number"))
        result=num1*num2
        print(f"The multiplication of {num1} and {num2} is {result} ")

    elif choice == "4":
        num1= float(input("Enter the first number"))
        num2= float(input("enter the second number"))
        result=num1/num2
        print(f"The division of {num1} and {num2} is {result} ")

    elif choice =="5":
        num1= float(input("Enter the first number"))
        num2= float(input("enter the second number"))
        result=num1%num2
        print(f"The reminder of {num1} and {num2} is {result} ")

    elif choice =="6":
        num1= float(input("Enter the first number"))
        num2= float(input("enter the second number"))
        result=num1**num2
        print(f"The power of {num1} and {num2} is {result} ")

    elif choice =="7":
        num1= float(input("Enter the first number"))
        result=num1**2
        print(f"The square of {num1} is {result} ")

    elif choice == "8":
        print("Thank you for using calculator")
        break

    # else:
    #     print("Invalid choice, please choose a number form 1 to 4")