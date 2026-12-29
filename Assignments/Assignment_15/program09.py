from functools import reduce

productNumber = lambda No1, No2: No1 * No2


def main():
    Data = [1, 2, 3, 4, 5]
    print("Data is", Data)

    RData = reduce(productNumber, Data)
    print("Product of all numbers is", RData)


if __name__ == "__main__":
    main()
