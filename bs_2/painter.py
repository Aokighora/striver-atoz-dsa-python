import numpy as np
def main():
    d=np.array([1, 8, 11, 3])
    print(f(d))

def f(d):
    t=int(input("t: "))
    c=int(input("n: "))
    l=np.max(d)
    h=np.sum(d)
    while l<=h:
        m=(l+h)//2
        if x(d,m)<=c:
            h=m-1
        else:
            l=m+1
    return l*t

# book allocation, split array 
def x(d,c):
    a,b=0,1
    for i in d:
        r=a+i
        if r>c:
            a=i
            b+=1
        else:
            a+=i
    return b

main()