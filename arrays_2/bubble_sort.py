import numpy as np
def main():
    d=np.array([79,34,23,56,45,98,44])
    n=len(d)
    for i in range(n-1,0,-1):
        did_swap=0
        for j in range(0,i):
            if d[j]>d[j+1]:
                d[j],d[j+1]=d[j+1],d[j]
                did_swap=1
        
        if did_swap==0:
            break
        print("runs")
    print(d)
main()
# TC=O(N*2)