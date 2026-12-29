def sumDigits():
    iRet=0;
    No1=int(input("Enter a number: "))
    while(No1>0):
        digit=No1%10;
        iRet=iRet+digit;
        No1=No1//10;
    print("Sum of digits:", iRet)

def main():
    sumDigits();


if __name__ =="__main__":
    main()