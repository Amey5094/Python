def factorial():
    No1=int(input("Enter a number: "))
    total=1
    for i in range(1, No1 + 1):
        total = total * i
    print("Factorial of", No1, "is:", total)

def main():
    factorial();


if __name__ =="__main__":
    main()