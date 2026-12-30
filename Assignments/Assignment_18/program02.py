def Maximum(Elements):
    Max = Elements[0]

    for no in Elements:
        if no > Max:
            Max = no

    return Max


def main():
    Size = int(input("Number of elements: "))
    Elements = []

    for i in range(Size):
        Elements.append(int(input("Enter element: ")))

    Result = Maximum(Elements)
    print("Maximum is:", Result)


if __name__ == "__main__":
    main()
