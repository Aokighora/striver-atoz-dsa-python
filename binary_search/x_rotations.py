import numpy as np 
def main():
    print(f())
# the index at which the minimum appears will be the no of times the array has been rotated
def f():
    d=np.array([4, 5, 6, 7, 0, 1, 2, 3])
    n=len(d)
    ans,index=float('+inf'),-1
    low , high = 0 , n-1
    while low<=high:
        mid=(low+high)//2
        # which half is sorted
        if d[low]<=d[high]:
            if d[low]<ans:
                index=low
                ans=d[low]
            break
        elif d[low]<=d[mid]:
            if d[low]<ans:
                index=low
                ans=d[low]
                low=mid+1
        else:
            if d[mid]<ans:
                index=mid
                ans=d[mid]
                high=mid-1
    return index
main()
