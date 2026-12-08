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
    ans=[-1,-1]
    while(low<=high):
        mid=(low+high)//2
        if d[mid]==t:
            ans[0]=mid
            high=mid-1
        elif d[mid]<t:
            low=mid+1
        else:
            high=mid-1
    low, high = 0, n - 1
    while(low<=high):
        mid=(low+high)//2
        if d[mid]==t:
            ans[1]=mid
            low=mid+1
        elif d[mid]<t:
            low=mid+1
        else:
            high=mid-1
    if ans[0]!=-1:
        return ans[1]-ans[0]+1
    else:
        return 0
main()