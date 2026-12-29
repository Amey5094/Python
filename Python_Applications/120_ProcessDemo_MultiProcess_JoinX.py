import os
import multiprocessing

def SumEven():
    print("Sum even process stared with PID:", os.getpid())
    print("PID of parents of SumEven is:", os.getppid())

def SumOdd():
    print("Sum odd process stared with PID:",os.getpid())
    print("PID of parents of SumOdd is:", os.getppid())
    
    
def main():
    print("Main process stared with PID:",os.getpid())
    print("PID of parent process of Main process is:",os.getppid())
    
    
    t1=multiprocessing.Process(target=SumEven)
    t2=multiprocessing.Process(target=SumOdd)
    
    t1.start()
    t2.start()
    
    t1.join()
    t2.join()  
    
    
    print("Main process terminated")
if __name__=="__main__":
    main()