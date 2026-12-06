import numpy as np
def main():
    print(major())
def major():
    d=np.array([7,7,5,5,4,0,0,0,0,1,0,0,0,0])
    n=len(d)
    # moore's voting algo
    el=int()
    count=0
    for i in range(n):
        if count==0:
            el=d[i]
            count=1
        elif el==d[i]:
            count+=1
        else:
            count-=1
    cnt=0
    for i in range(n):
        if el==d[i]:
            cnt+=1
    if cnt>n//2:
        return el
    return -1
main()