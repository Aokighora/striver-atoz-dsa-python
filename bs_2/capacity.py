import numpy as np 
def main():
    ws=np.sort(np.array([2,4,5,3,8,9,11]))
    print(y(ws))

def k(ws,c):
    days, load = 1, 0
    for w in ws:
        x=load+w
        if x>c:
            load=w
            days+=1
        else:
            load+=w
    return days

def y(ws):
    d=int(input("N: "))
    l=int(np.max(ws))
    h=int(np.sum(ws))
    for c in range(l,h+1):
        if k(ws,c)<=d:
            return c
# # O(N*(sum(ws) - max(ws) + 1))

def z(ws):
     d=int(input("N: "))
     l=int(np.max(ws))
     h=int(np.sum(ws))
     while l<=h:
         mid=(l+h)//2
         if k(ws,mid)<=d:
             h=mid-1
         else:
             l=mid+1
     return l
# O(Nlog(sum(ws) - max(ws) + 1))
main()
