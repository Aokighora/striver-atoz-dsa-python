import numpy as np
def main():
    print(major())
    print(maj())
    print(m())

def major():
    d=np.array([1,1,1,3,2,3,3,3,3,1,1,1])
    n=len(d)
    ls=[]
    for i in range(len(d)):
        if len(ls)==0 or ls[0]!=d[i]:
            cnt=0
            for j in range(len(d)):
                if d[j]==d[i]:
                    cnt+=1
            if cnt>n//3:
                ls.append(int(d[i]))
            if len(ls)==2:
                break
    return ls

def maj():
    d=np.array([1,1,1,3,2,3,3,3,3,1,1,1])
    n=len(d)
    ls=[]
    mpp={}
    mm=(n//3)+1
    for i in d:
        mpp[i]=mpp.get(i,0)+1
        if mpp[i]==mm:
            ls.append(int(i))
        if len(ls)==2:
            break
    return ls

def m():
    d=np.array([1,1,1,3,2,3,3,3,3,1,1,1])
    n=len(d)
    cnt1=0
    el1=int()
    cnt2=0
    el2=int()
    for i in range(n):
        if cnt1==0 and el2!=d[i]:
            cnt1=1
            el1=d[i]
        elif cnt2==0 and el1!=d[i]:
            cnt2=1
            el2=d[i]
        elif el1==d[i]:
            cnt1+=1
        elif el2==d[i]:
            cnt2+=1
        else:
            cnt1-=1
            cnt1-=1
    cnt1==0
    cnt2==0
    ls=[] 
    for i in range(n):
        if el1==d[i]:
            cnt1+=1
        elif el2==d[i]:
            cnt2+=1
        if cnt1>(n//3):
            ls.append(int(el1))
        if cnt2>(n//3):
            ls.append(int(el2))
        if len(ls)==2:
            break
    return ls
        


main()