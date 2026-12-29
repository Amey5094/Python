def grade(No):
    if(No>=75 and No<=100):
        print("Distinction")
    elif(No>=60 and No<=74):
        print("First Class")
    elif(No>=50 and No<=59):
        print("Second Class")
    else:
        print("Fail")

def main():
    No=int(input("Enter your percentage.."))
    
    grade(No)

if __name__ == "__main__":
    main()