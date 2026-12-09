import numpy as np 
def main():
    print(f())
def f():
    d=np.array([4, 5, 6, 7, 0, 1, 2, 3])
    n=len(d)
    ans=float('+inf')
    low , high = 0 , n-1
    while low<=high:
        mid=(low+high)//2
        # which half is sorted
        if d[low]<=d[high]:
            ans=min(ans,d[low])
            break
        elif d[low]<=d[mid]:
            ans=min(ans,d[low])
            low=mid+1
        else:
            ans=min(ans,d[mid])
            high=mid-1
    return ans
main()