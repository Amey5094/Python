def Cube():
    No1=int(input("Enter a number: "))
    Ans=No1**3
    return Ans

def main():
    Result = Cube()
    print("Cube of the number is:", Result)

if __name__ =="__main__":
    main()