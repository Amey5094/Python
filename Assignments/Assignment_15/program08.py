Divisible = lambda No: (No % 3 == 0) and (No % 5 == 0)


def main():
    Data = [11, 45, 23, 67, 15, 93, 16, 36, 36, 30, 20, 24]
    print("Data is", Data)
    FData = list(filter(Divisible, Data))
    print("Divisibel by 3 and 5 are", FData)


if __name__ == "__main__":
    main()
