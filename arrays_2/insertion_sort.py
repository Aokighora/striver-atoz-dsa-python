import numpy as np
def main():
    d=np.array([34,12,67,23,45,98,10])
    n=len(d)
    for i in range(n):
        j=i
        while j>0 and d[j-1]>d[j]:
            d[j-1],d[j]=d[j],d[j-1]
            j-=1
    print(d)
main()

