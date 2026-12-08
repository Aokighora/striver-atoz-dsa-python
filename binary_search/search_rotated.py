import numpy as np 
def main():
    print(f())
def f():
    d=np.array([4, 5, 6, 7, 0, 1, 2])
    n=len(d)
    t=int(input("N: "))
    low=0
    high=n-1
    while low<=high:
        mid=(low+high)//2
        if d[mid]==t:
            return mid
        # check which side of array is sorted 
        else:
            if d[low]<=d[mid]:
                if t>=d[low] and t<=d[mid]:
                    high=mid-1
                else:
                    low=mid+1
            elif t>=d[mid] and t<=d[high]:
                low=mid+1
            else:
                high=mid-1
    return -1
main()
        
