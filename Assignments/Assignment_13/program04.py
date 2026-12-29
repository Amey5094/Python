def binary():
    No = int(input("Enter a number: "))

    binary = ""
    temp = No

    while temp > 0:
        remainder = temp % 2
        binary = str(remainder) + binary  
        temp = temp // 2                 

    if No == 0:
        binary = "0"

    print("Binary equivalent:", binary)



def main():
    binary()



if __name__ =="__main__":
    main()
