Divisible = lambda No: True if No % 5 == 0 else False


def main():
    value = int(input("Enter first number: "))
    result = Divisible(value)
    print("Divisible by 5 is:", result)


if __name__ == "__main__":
    main()
