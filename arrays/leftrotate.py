import numpy as np
def main():
    # print(rotate())
    print(rotateK())

def rotate():
    d=np.array([-1,3,-5,6,8,9,-5,0,7,-3])
    v=d[0]
    n=len(d)
    for i in range(1,len(d)):
        d[i-1]=d[i]
    d[n-1]=v
    return d

def rotateK():
    d=np.array([-1,3,-5,6,8,9,-5,0,7,-3])
    k=int(input("K: "))
    n=len(d)
    temp = np.zeros(k,dtype=int)

    for i in range(0,k):
        temp[i] = d[i]
    for i in range(k,n):
        d[i-k]=d[i]
    for i in range(n-k,n):
        d[i]=temp[i-n+k]
    return d
    

main()