def evenNumber():
    No1=int(input("Enter a number: "))
    for i in range(2, No1+1,2):        
        print(i)

def main():
    evenNumber();


if __name__ =="__main__":
    main()