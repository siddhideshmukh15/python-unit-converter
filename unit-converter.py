while True:
    print("1. Meter to kilometers")
    print("2. kilometers to Meter")
    print("3. Grams to kilograms")
    print("4. kilograms to Grams")
    print("5. celcius to Farhrenheit")
    print("6. Farhenheit to Celcius ")
    print("7. Exit")
    
    choice=input("Enter your choice:")
    
    if choice =="1":
        meters = float(input("Enter meters:"))
        print("Kilometers:", meters/1000)
        
    elif choice =="2":
        km= float(input("Enter kilometers:"))
        print("Meters:",km*1000)
        
    elif choice =="3":
        grams = float(input("Enter grams:"))
        print("kilograms:",grams/1000)
        
    elif choice =="4":
        kg= float(input("Enter kilograms:"))
        print("Grams:",kg*1000)
        
    elif choice =="5":
        c=float(input("Enter celcius:"))
        print("Fahrenheit:",(c* 9/5)+32)
        
    elif choice =="6":
        f = float(input("Enter Farhenheit:"))
        print("Celcius:",(f-32)*5/9)
        
    elif choice =="7":
        print("Thank you! visit again!")
        break
        
    else:
        print("Invalid choice!")
        
