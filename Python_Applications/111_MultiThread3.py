#Parallel  Processing

import threading

def Add(A,B):    
    Ans=A+B
    print("Addition is:",Ans)       
    
def Sub(A,B):
    Ans=A-B
    print("Substraction is:",Ans)

def main():
    
    print("Main thred started")
    
    t1= threading.Thread(target= Add,args=(11,10,))
    t2= threading.Thread(threading= Sub,args=(11,10,))    
    t1.start()
    t2.start()
    
    print("Main thred terminated")

if __name__ =="__main__":
    main()