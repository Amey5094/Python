square = lambda No: No ** 2

def main():
    value = int(input("Enter a number: "))
    result = square(value)
    print("Square is:", result)

if __name__ == "__main__":
    main()