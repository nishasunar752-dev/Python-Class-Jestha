 
print("-------SI Unit Converter-----------")

while True:
    print("Choose a Category")
    print("1. Length")
    print("2. Mass")
    print("3. Time")
    print("4. Exit")

    choice= int(input("Enter your choice"))
    
    if choice ==1:
        print("Length Conversion")
        print("1. Meter to kilometer")
        print("2. Kilometer to meter")
        print("3. Meter to centimeter")

        ch=int(input("Enter your choice for length conversion"))

        value=float(input("Enter the value "))

        if ch==1:
            print(f"Result {value} m is {value/1000} km")
        elif ch==2:
            print(f"Result {value} is {value*1000}")
            
        elif ch==3:
            print(f"Result {value} is {value*100}")
            
        else:
            print("Invalid Choice")

    elif choice ==2:
        print("Mass Conversion")
        print("1. Gram to kilogram")
        print("2. Kilogram to Gram")
        print("3. kilogram to pound")

        ch=int(input("Enter your choice"))

        value=float(input("Enter the value"))

        if ch == 1:
            print(f"Result of {value} g, is {value/1000} kg")

        elif ch==2:
            print(f"Result of {value} g, is {value*1000} kg")
            
        elif ch==3:
            print(f"Result {value} kg , is {value*2.20462} lbs")

        else:
            print("Invalid choice")


    elif choice ==3:
        print("Time Conversion")
        print("1. Second to Minute")
        print("2. Minute to Second")
        print("3. hour to second")

        ch=int(input("Enter your choice"))

        value=float(input("Enter the value"))

        if ch == 1:
            print(f"Result of {value} sec, is {value/60} min")

        elif ch==2:
            print(f"Result of {value} min, is {value*60} sec")
            
        elif ch==3:
            print(f"Result {value} hr , is {value*60*60} sec")

        else:
            print("Invalid choice")


    elif choice==4:
        print("Thank you for using si Converter")
        break

    else:
        print("Choose valid choice, 1 to 4")