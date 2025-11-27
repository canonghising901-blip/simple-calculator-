print("_________SIMPLE CALCULATOR__________")

while True:

    print("Choose the Operation : (1/2/3/4)" )
    print("1.ADDITION")
    print("2.SUBTRACTION")
    print("3.MULTIPLICATION")
    print("4.DIVISION")

    choice=int(input("ENTER YOUR CHOICE:"))
    
    num1=int(input("Enter first  number :"))
    num2=int(input("Enter second number :"))

    if choice==1:
        print(f"RESULT = {num1+num2}")

    elif choice==2:
        print(f"RESULT = {num1-num2}")

    elif choice==3:
        print(f"RESULT = {num1*num2}")

    elif choice==4:
        if num2==0:
            print("Can't be divided by zero!")
        else:
            print(f"RESULT = {num1/num2}")

    else:
        print("INVALID CHOICE,TRY AGAIN" )

    again=input("Do you to perform again?(y/n)")

    if again!="y":
        break