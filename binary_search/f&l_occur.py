import numpy as np 
def main():
    print(find())
def find():
    d=np.sort(np.array([20,50,30,70,98,5]))
    print(d)
    n=len(d)
    t=int(input("no.: "))
    low=0
    high=n-1
    ans=[-1,-1]
    while(low<=high):
            mid=(low+high)//2
            if d[mid]>=t:
                ans[0]=mid
                high=mid-1
            else:
                low=mid+1
    low, high = 0, n - 1
    while(low<=high):
            mid=(low+high)//2
            if d[mid]>t:
                ans[1]=mid-1
                high=mid-1
            else:
                low=mid+1
    return ans
main()
