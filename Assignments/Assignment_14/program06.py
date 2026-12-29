Odd = lambda No: True if No % 2 == 0 else False


def main():
    value = int(input("Enter first number: "))
    result = Odd(value)
    print("Odd is:", result)


if __name__ == "__main__":
    main()
