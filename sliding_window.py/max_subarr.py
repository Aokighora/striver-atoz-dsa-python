import numpy as np 
def main():
    x=np.array([2,5,1,3,14,21,0,11,1])
    print(f(x))
    print(r(x))

# by single subtraction
def f(d):
    k=int(input("n: "))
    n=len(d)
    ls=sum(d[:k])
    ms=ls
    for i in range(k,n-1):
        ls=ls+d[i]-d[i-k]
        ms=max(ms,ls)
    return ms 

# O(N)
def r(d):
    k=int(input("n: "))
    n=len(d)
    ms=float('-inf')
    for i in range(n-k+1):
        ls=0
        for j in range(i,i+k):
            ls+=d[j]
        ms=max(ms,ls)
    return ms


main()