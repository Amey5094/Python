def Prime(No):
    if No <= 1:
        return False

    for i in range(2, No // 2 + 1):
        if No % i == 0:
            return False

    return True


def main():
    No = int(input("Enter number: "))

    if Prime(No):
        print("It is a prime number")
    else:
        print("It is not a prime number")


if __name__ == "__main__":
    main()
