def sum():
    No1=int(input("Enter a number: "))
    total=0
    for i in range(1, No1 + 1):
        total += i
    print("Sum of numbers of", No1, "is:", total)

def main():
    sum();


if __name__ =="__main__":
    main()