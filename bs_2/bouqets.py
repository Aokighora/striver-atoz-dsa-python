import numpy as np
def main():
    a=np.array([2,4,5,3,8,9,11])
    print(f(a))

def p(a,d,m,k):
    c=0
    b=0
    for i in a:
        if d>=i:
            c+=1
        else:
            b+=(c//k)
            c=0
    b+=(c//k)
    if b>=m:
        return True
    else:
        return False

def f(a):
    ans=0
    m=int(input("b: "))
    k=int(input("k: "))
    if m * k > len(a):
        return -1
    low=int(np.min(a))
    high=int(np.max(a))
    while low<=high:
        mid=(low+high)//2
        if p(a,mid,m,k)==True:
            high=mid-1
        else:
            low=mid+1
    return low 
main()
