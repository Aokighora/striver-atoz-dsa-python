import numpy as np 
def main():
    print(f())
def f():
    d=np.array([7, 8, 1, 2, 3, 3, 3, 4, 5, 6])
    n=len(d)
    t=int(input("N: "))
    low=0
    high=n-1
    while low<=high:
        mid=(low+high)//2
        if d[mid]==t:
            return True
        elif d[low]==d[mid]==d[high]:
            low+=1
            high-=1
            continue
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
    return False
main()
        
