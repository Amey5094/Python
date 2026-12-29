Even = lambda No: True if No %2==0 else False

def main():
    value = int(input("Enter first number: "))
    result = Even(value)
    print("Even is:", result)

if __name__ == "__main__":
    main()