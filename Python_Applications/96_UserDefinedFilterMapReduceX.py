CheckEven = lambda No: No % 2 == 0
Addition = lambda A, B: A + B
Increment = lambda No: No + 1


def FilterX(Task, Elements):
    Result = []
    for no in Elements:
        Ret = Task(no)
        if Ret == True:
            Result.append(no)
    return Result


def MapX(Task, Elements):
    Result = []
    for no in Elements:
        Ret = Task(no)
        Result.append(Ret)
    return Result


# [3,5,7,9]
def ReduceX(Task, Elements):

    Ret = 0
    for no in Elements:
        Ret = Task(Ret, no)

    return Ret


def main():
    Data = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    print("Input Data:", Data)

    FData = list(FilterX(CheckEven, Data))
    print("Data after filter :", FData)  # 2,,4,6,8

    MData = list(MapX(Increment, FData))
    print("Data after filter :", MData)  # 3,5,7,9

    RData = ReduceX(Addition, MData)
    print("Data after reduce:", Rdata)  # 24

    if __name__ == "__main__":
        main()
