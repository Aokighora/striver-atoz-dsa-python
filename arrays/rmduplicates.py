import numpy as np
def main():
    print(rm())

def rm():
    nums=np.array([1,2,3,1,5,4,7,3,4])
    d=np.sort(nums)
    n=len(d)
    i=0
    for j in range(1,n):
        if d[j]!=d[i]:
            d[i+1]=d[j]
            i+=1
    return i+1
main()