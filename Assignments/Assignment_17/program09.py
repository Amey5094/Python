def Nodigits(No):

    if No == 0:
        return 1

    iCount = 0
    while No > 0:
        iCount = iCount + 1
        No = No // 10

    return iCount


def main():
    No = int(input("Enter number: "))
    Result = Nodigits(No)
    print("Number of digits:", Result)


if __name__ == "__main__":
    main()
