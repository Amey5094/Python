Odd = lambda No: (No % 2 == 1)


def main():
    Data = [1, 2, 3, 4, 5, 6]

    print("Input Data:", Data)

    Fdata = list(filter(Odd, Data))
    print("Odd numbers:", Fdata)


if __name__ == "__main__":
    main()
