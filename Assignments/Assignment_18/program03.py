def Minimum(Elements):
    Min = Elements[0]

    for no in Elements:
        if no < Min:
            Min = no

    return Min


def main():
    Size = int(input("Number of elements: "))
    Elements = []

    for i in range(Size):
        Elements.append(int(input("Enter element: ")))

    Result = Minimum(Elements)
    print("Minimum is:", Result)


if __name__ == "__main__":
    main()
