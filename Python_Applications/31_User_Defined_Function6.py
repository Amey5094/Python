def Addition(No1,No2):
    Result=0;
    Result=No1+No2;
    return Result;
    
def main():
    Value1=int(input("Enter first number:\n"));
    Value2=int(input("Enter second number:\n"));
    Sum=0;
    Sum=Addition(Value1, Value2);

    print("Additon is :",Sum);   

if __name__== "__main__":
    main();