# TC=2*O(log base2N)
import numpy as np 
def main():
    print(find())
    
def find():
    d=np.sort(np.array([2,5,3,7,7,98,56,34,12]))
    print(d)
    n=len(d)
    t=int(input("no.: "))
    low=0
    high=n-1
    ans=[n,n]
    while(low<=high):
        mid=(low+high)//2
        if d[mid]>=t:
            ans[0]=mid
            high=mid-1
        else:
            low=mid+1
        if ans[0]==n or d[ans[0]]!=t:
            ans[0]=-1
    low, high = 0, n - 1
    while(low<=high):
        mid=(low+high)//2
        if d[mid]>t:
            ans[1]=mid-1
            high=mid-1
        else:
            low=mid+1
        if ans[1]==n:
            ans[1]=-1

    return ans
main()



