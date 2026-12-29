Square = lambda No: No**2


def main():
    Data = [1, 2, 3, 4, 5, 6]

    print("Input Data:", Data)

    Mdata = list(map(Square, Data))
    print("Data after Map:", Mdata)


if __name__ == "__main__":
    main()
