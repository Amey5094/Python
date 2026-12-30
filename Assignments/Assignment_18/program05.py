import MarvellousNum


def ListPrime(Elements):
    Sum = 0

    for no in Elements:
        if MarvellousNum.ChkPrime(no):
            Sum = Sum + no

    return Sum


def main():
    Size = int(input("Number of elements: "))
    Elements = []

    for i in range(Size):
        Elements.append(int(input("Enter element: ")))

    Result = ListPrime(Elements)
    print("Addition of prime numbers is:", Result)


if __name__ == "__main__":
    main()
