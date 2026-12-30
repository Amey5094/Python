def ChkNumber():
    No = int(input("Enter Number\n"))
    if No > 0:
        print("This is Positive Number")
    elif No < 0:
        print("This is Negative Number")
    else:
        print("Zero")


def main():
    ChkNumber()


if __name__ == "__main__":
    main()
