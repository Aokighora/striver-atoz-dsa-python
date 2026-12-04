import numpy as np
def main():
    d=np.array([22,67,34,7,14])
    n=len(d)
    for i in range(n-1):
        mini=i
        for j in range(i,n):
            if d[j]<d[mini]:
                mini=j
        d[mini],d[i]=d[i],d[mini]
    print(d)
main()
# TC=O(N*2)