import numpy as np 
def main():
    print(find())
def find():
    d=np.array([2,5,3,7,98,56,34,12])
    n=len(d)
    t=int(input("no.: "))
    low=0
    high=n-1
    while(low<=high):
        mid=(low+high)//2
        if d[mid]==t:
            return mid
        elif d[mid]>t:
            high=mid-1
        else:
            low=mid+1
    return -1
main()