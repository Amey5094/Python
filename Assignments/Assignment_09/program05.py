def Cube():
    No1=int(input("Enter a number: "))
    if(No1%3==0 and No1%5==0):
        
        print(No1," is divisible by 3 and 5")
    else:
        print(No1," is not divisible by 3 and 5")

def main():
    Cube();


if __name__ =="__main__":
    main()