from MarvellousTools import *;


CheckEven = lambda No:No%2==0

Addition=lambda A,B: A+B
Increment= lambda No: No+1

    
def main():
    Data=[1,2,3,4,5,6,7,8,9]
    print("Input Data:", Data)
    
    
    FData=list(FilterX(CheckEven,Data))
    print("Data after filter :",FData)#2,,4,6,8
    
    MData=list(MapX(Increment,FData))
    print("Data after filter :",MData)#3,5,7,9
    
    RData=ReduceX(Addition,MData);
    print("Data after reduce:", Rdata)# 24
    
    if __name__ =="__main__":
        main()