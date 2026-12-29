#Serial  Processing

def Add(A,B):    
    Ans=A+B
    print("Addition is:",Ans)       
    
def Sub(A,B):
    Ans=A-B
    print("Substraction is:",Ans)

def main():
    
    print("Main thred started")
    
    Add(11,10)
    Sub(11,10)
    
    print("Main thred terminated")

if __name__ =="__main__":
    main()