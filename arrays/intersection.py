import numpy as np 
def main():
    print(intsec())
    print(intsec2())

def intsec():
    d1=np.sort(np.array([-1,3,-5,2,2,1,7,8]))
    n1=len(d1)
    d2=np.sort(np.array([-5,4,3,2,2,7,3,1,9]))
    n2=len(d2)

    ans=[]
    vis=np.zeros(n2,dtype=int)
# TC=O(n1*n2)
    for i in range(n1):
        for j in range(n2):
            if d2[j]>d1[i]:
                break
            elif d1[i]==d2[j] and vis[j]==0:
                ans.append(int(d1[i]))
                vis[j]=1
                break
    return ans

# TC=O(n1+n2)
def intsec2():
    d1=np.sort(np.array([-1,3,-5,2,2,1,7,8]))
    n1=len(d1)
    d2=np.sort(np.array([-5,4,3,2,2,7,3,1,9]))
    n2=len(d2)

    i=0
    j=0
    ans=[]

    while i<n1 and j<n2:
        if d1[i]<d2[j]:
            i+=1
        elif d1[i]>d2[j]:
            j+=1
        else:
            ans.append(int(d1[i]))
            i+=1
            j+=1

    return ans


main()