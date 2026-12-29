from functools import reduce

Maximum = lambda No1, No2: No1 if No1 > No2 else No2


def main():
    Data = [1, 2, 3, 4, 5, 6]

    print("Input Data:", Data)

    RData = reduce(Maximum, Data)
    print("Maximum of all numbers:", RData)


if __name__ == "__main__":
    main()
