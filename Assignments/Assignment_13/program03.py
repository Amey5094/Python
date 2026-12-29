
def perfectNumber():
    num = int(input("Enter a number: "))
    divisors = []
    for i in range(1, num):
        if num % i == 0:
            divisors.append(i)
    if sum(divisors) == num:
        print(num, "is a perfect number.")
    else:
        print(num, "is not a perfect number.")


def main():
    perfectNumber()

if __name__ == "__main__":
    main()