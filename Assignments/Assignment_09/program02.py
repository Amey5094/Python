def ChkGreater():
    No1=int(input("Enter first number : "))
    No2=int(input("Enter second number : "))
    if(No1>No2):
        print(No1," is greater than ",No2)
        return No1
    else:
        print(No2," is greater than ",No1)
        return No2

def main():
    ChkGreater()

if __name__ =="__main__":
    main()