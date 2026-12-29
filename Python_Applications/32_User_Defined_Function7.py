def Addition(No1,No2):
    Result=0;
    Result=No1+No2;
    return Result;

def Substraction(No1,No2):
    Result=0;
    Result=No1-No2;
    return Result;
    
def main():
    Value1=int(input("Enter first number:\n"));
    Value2=int(input("Enter second number:\n"));
    Ans=0;
    
    Ans=Addition(Value1, Value2);
    print("Additon is :",Ans);
       
    Ans=Substraction(Value1, Value2);
    print("Substraction is :",Ans);   

if __name__== "__main__":
    main();