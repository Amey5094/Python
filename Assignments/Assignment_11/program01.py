def primeNumber():
    No1=int(input("Enter a number: "))
    if No1 > 1:
        for i in range(2, int(No1/2)+1):
            if (No1 % i) == 0:
                print(No1, "is not a prime number")
                break
        else:
            print(No1, "is a prime number")
    
    

def main():
    primeNumber();


if __name__ =="__main__":
    main()