import numpy as np 
def main():
    d=np.array([0,0,0,7,8,9])
    n=len(d)
    i=0
    j=n-1
    while i<j:
        d[i],d[j]=d[j],d[i]
        i+=1
        j-=1
    print(d) 
main()

    