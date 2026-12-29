evenNumbers = lambda No: (No % 2 == 0)


def main():

    Text = input("Enter numbers: ")

    MData = list(map(int, Text))

    FData = list(filter(evenNumbers, MData))

    # Step 5: count them
    Count = len(FData)

    print("Even numbers are:", FData)
    print("Count of even numbers:", Count)


if __name__ == "__main__":
    main()
