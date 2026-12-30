def SumFactors(No):
    Sum = 0

    for i in range(1, No // 2 + 1):
        if No % i == 0:
            Sum = Sum + i

    return Sum


def main():
    No = int(input("Enter number: "))
    Result = SumFactors(No)
    print("Addition of factors is:", Result)


if __name__ == "__main__":
    main()
