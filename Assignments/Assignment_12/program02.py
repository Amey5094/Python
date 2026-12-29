def factorsNums():
    No1=int(input("Enter a number: "))
    print("Factors of", No1, "are:")
    for i in range(1, No1 + 1):
        if No1 % i == 0:
            print(i)

def main():
    factorsNums()

if __name__ == "__main__":
    main()