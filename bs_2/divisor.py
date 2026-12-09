import numpy as np 
def main():
    d=np.array([2,4,5,3,8,9,11])
    print(f(d))
# koko eating bananas also has the same logic the only difference is that the limit is always greater than n
# so the edge case is eliminated 
def f(d):
    limit=int(input("x: "))
    ans=-1
    low=0
    high=int(np.max(d))
    n=len(d)
    if limit<n:
        return -1
    while low<=high:
        mid=(low+high)//2
        if s(d,mid)<=limit:
            ans=mid
            high=mid-1
        else:
            low=mid+1
    return ans

def s(d,div):
    total=0
    for num in d :
        total+=(num+div-1)//div
    return total 

main()

