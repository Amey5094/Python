def Addition(No1, No2):
    Ans=0    
    Ans = No1 + No2
    print("Addition is : ", Ans)

def Subtraction(No1, No2):
    Ans=0
    Ans = No1 - No2
    print("Subtraction is : ", Ans)

def Multiplication(No1, No2):
    Ans=0               
    Ans = No1 * No2
    print("Multiplication is : ", Ans)

def Division(No1, No2):
    Ans=0
    if(No1==0 or No2==0):
        print("Division by zero is not allowed")
        return
    Ans = No1 / No2
    print("Division is : ", Ans)

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))
    Addition(No1, No2)
    Subtraction(No1, No2)
    Multiplication(No1, No2)
    Division(No1, No2)


if __name__ == "__main__":
    main()