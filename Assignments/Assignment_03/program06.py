import sys

name="Hello World"
age=20
flag=True
temp=30.25
arr=[10,20,30,40,50]
brr=(10,20,30,40,50)
crr={10,20,30,40,50}
drr={"Name":"John","Age":20,"City":"New York"}



def main():
    print(type(name))
    print(type(age))
    print(type(flag))
    print(type(temp))
    print(type(arr))
    print(type(brr))
    print(type(crr))
    print(type(drr))

    print(id(name))
    print(id(age))
    print(id(flag))
    print(id(temp))
    print(id(arr))
    print(id(brr))
    print(id(crr))
    print(id(drr))

inputByUser=input("Enter your name : ")
byteSize=sys.getsizeof(inputByUser)
print("Size of input in bytes : ",byteSize)
    

if __name__ == "__main__":
    main()