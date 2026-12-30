def Addition(Elements):
    Sum = 0

    for no in Elements:
        Sum = Sum + no

    return Sum


def main():
    Size = int(input("Number of elements: "))
    Elements = []

    for i in range(Size):
        Elements.append(int(input("Enter element: ")))

    Result = Addition(Elements)
    print("Addition is:", Result)


if __name__ == "__main__":
    main()
