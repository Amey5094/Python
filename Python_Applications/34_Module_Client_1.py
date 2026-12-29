import Arithmatic;
    
def main():
    Value1=int(input("Enter first number:\n"));
    Value2=int(input("Enter second number:\n"));
    Ans=0;
    
    Ans=Arithmatic.Addition(Value1, Value2);
    print("Additon is :",Ans);
       
    Ans=Arithmatic.Substraction(Value1, Value2);
    print("Substraction is :",Ans);   
    
    Ans=Arithmatic.Multiplication(Value1, Value2);
    print("Multiplication is :",Ans);   
        
    Ans=Arithmatic.Division(Value1, Value2);
    print("Division is :",Ans);   

if __name__== "__main__":
    main();