from functools import reduce


def FilterData(No):
    return No % 2 == 0


def MapData(No):
    return No**2


def ReduceData(No1, No2):
    return No1 + No2


def main():
    inputList = list(map(int, input("Enter numbers separated by space: ").split()))
    print(inputList)
    FData = list(filter(FilterData, inputList))
    print(FData)
    MData = list(map(MapData, FData))
    print(MData)
    RData = reduce(ReduceData, MData)
    print(RData)


if __name__ == "__main__":
    main()
