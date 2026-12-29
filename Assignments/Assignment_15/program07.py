StringLen = lambda char: len(char) >= 5


def main():
    Data = [
        "One",
        "Two",
        "Three",
        "Four",
        "Five",
        "Six",
        "Seven",
        "Eight",
        "Nine",
        "Ten",
        "Eleven",
        "Twelve",
    ]
    print("Input Data:", Data)

    Fdata = list(filter(StringLen, Data))
    print("Strings with length more than 5:", Fdata)


if __name__ == "__main__":
    main()
