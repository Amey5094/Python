def Arithmatic():
    No1=int(input("Enter first number: "))
    No2=int(input("Enter second number: "))
    print("Addition of", No1, "and", No2, "is:", No1 + No2)
    print("Subtraction of", No1, "and", No2, "is:", No1 - No2)
    print("Multiplication of", No1, "and", No2, "is:", No1 * No2)
    if No2 != 0 and No1 != 0:
        print("Division of", No1, "and", No2, "is:", No1 / No2)
    else:
        print("Division of", No1, "and", No2, "is: Undefined")


def main():
    Arithmatic()

if __name__ == "__main__":
    main()