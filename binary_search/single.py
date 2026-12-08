import numpy as np 
def main():
    print(find())
def find():
    d=np.array([2,2,3,3,5,5,7,30,30])
    n=len(d)
    if d[0]!=d[1]:
        return d[0]
    if d[n-1]!=d[n-2]:
        return d[n-1]
    low=1
    high=n-2
    while(low<=high):
        mid=(low+high)//2
        if d[mid]!=d[mid-1] and d[mid]!=d[mid+1]:
            return d[mid]
        if mid%2==1 and d[mid-1]==d[mid] or mid%2==0 and d[mid+1]==d[mid]:
            low=mid+1
        else:
            high=mid-1
        
main()
            


        