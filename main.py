def checkifsame(number1,number2):
    if((number1 ^ number2 )!= 0):
        print("numbers are not equal")
    else:
        print("both numbers are equal")
        number1 = int(input("enter thr first number to escape"))
        number2 = int(input("enter the second number to comapre"))
        checkifsame(number1,number2)