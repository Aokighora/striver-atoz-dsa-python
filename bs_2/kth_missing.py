import numpy as np
def main():
    d=np.array([3, 5, 7, 10])
    print(f(d))
    print(x(d))
    
# O(n)
def f(d):
    k=int(input(" "))
    for i in range(len(d)):
        if d[i]<=k:
            k+=1
        else:
            break
    return k

# O(logN)
def x(d):
    k=int(input("k: "))
    l=0
    h=len(d)-1
    while l<=h:
        m=(l+h)//2
        missing=d[m]-(m+1)
        if missing>=k:
            h=m-1
        else:
            l=m+1
    return l+k


main()