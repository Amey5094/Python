def reverseDigits():
    iRet=0;
    No1=int(input("Enter a number: "))
    while(No1>0):
        digit=No1%10;
        iRet=iRet*10+digit;
        No1=No1//10;
    print("Reversed number:", iRet)

def main():
    reverseDigits();


if __name__ =="__main__":
    main()