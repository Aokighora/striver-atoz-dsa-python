import numpy as np
def main():
    print(m())
def m():
    d=np.array([2,2,3,4,5,1,0,6,7,4,8])
    n=len(d)
    maxi=float('-inf')
    prefix=1
    suffix=1
    for i in range(n):
        if prefix==0:
            prefix=1
        if suffix==0:
            suffix=1
        prefix=prefix*d[i]
        suffix=suffix*d[n-i-1]
        maxi=max(maxi,prefix,suffix)
    return maxi
main()
