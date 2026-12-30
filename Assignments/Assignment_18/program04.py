def Search(Elements, Find):
    iCount = 0

    for no in Elements:
        if no == Find:
            iCount = iCount + 1

    return iCount


def main():
    Size = int(input("Number of elements: "))
    Elements = []

    for i in range(Size):
        Elements.append(int(input("Enter element: ")))

    Find = int(input("Element to search: "))

    Result = Search(Elements, Find)
    print("Frequency is:", Result)


if __name__ == "__main__":
    main()
