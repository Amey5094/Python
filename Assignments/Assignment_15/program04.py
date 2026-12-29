from functools import reduce

Addition = lambda No1, No2: No1 + No2


def main():
    Data = [1, 2, 3, 4, 5, 6]

    print("Input Data:", Data)

    RData = reduce(Addition, Data)
    print("Addition of all numbers:", RData)


if __name__ == "__main__":
    main()
