import numpy as np
def main():
    print(cont())
    print(count())

def cont():
    d=np.array([1,1,0,0,0,1,1,1,0,0])
    maxi = 0
    cnt = 0
    i = 0
    while(i<len(d)):
        if(d[i]==1):
            cnt += 1
        else:
            cnt = 0
        maxi = max(maxi,cnt)
        i+=1
    return maxi

def count():
    d=np.array([1,1,0,0,0,1,1,1,0,0])
    m=0
    c=0
    for i in range(len(d)):
        if d[i]==1:
            c+=1
        else:
            c=0
        m=max(m,c)
    return m


main()