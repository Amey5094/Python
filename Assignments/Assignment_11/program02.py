def digits():
    iRet=0;
    No1=int(input("Enter a number: "))
    while(No1>0):
        No1=No1//10;
        iRet=iRet+1;
    print("Number of digits:", iRet)

def main():
    digits();


if __name__ =="__main__":
    main()