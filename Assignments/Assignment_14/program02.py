cube = lambda No: No ** 3

def main():
    value = int(input("Enter a number: "))
    result = cube(value)
    print("Cube is:", result)

if __name__ == "__main__":
    main()