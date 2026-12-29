def palindromeNumber():
    iRet=0;
    No1=int(input("Enter a number: "))
    temp=No1;
    while(No1>0):
        digit=No1%10;
        iRet=iRet*10+digit;
        No1=No1//10;
    if(temp==iRet):
        print("The number is a palindrome")
    else:
        print("The number is not a palindrome")

def main():
    palindromeNumber();


if __name__ =="__main__":
    main()