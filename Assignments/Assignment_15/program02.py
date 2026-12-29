Even = lambda No: (No % 2 == 0)


def main():
    Data = [1, 2, 3, 4, 5, 6]

    print("Input Data:", Data)

    Fdata = list(filter(Even, Data))
    print("Even numbers:", Fdata)


if __name__ == "__main__":
    main()
