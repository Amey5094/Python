from functools import reduce


def FilterData(No):
    if No < 2:
        return False

    for i in range(2, No):
        if No % i == 0:
            return False

    return True


MapData = lambda No: No * 2

ReduceData = lambda No1, No2: No1 + No2


def main():
    inputList = list(map(int, input("Enter numbers separated by space: ").split()))
    print(inputList)
    FData = list(filter(FilterData, inputList))
    print(FData)
    MData = list(map(MapData, FData))
    print(MData)
    RData = reduce(ReduceData, MData, 0)
    print(RData)


if __name__ == "__main__":
    main()
