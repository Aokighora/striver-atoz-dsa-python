import numpy as np 
def main():
    a=np.array([2,5,7,1,2,8,9])
    b=np.array([2,5,7,1,2,8,9])
    print(z(a,0,len(a)-1))
    print(f(b,0))

def z(x,l,r):
    if l>=r:
        return x
    x[l],x[r]=x[r],x[l]
    return z(x,l+1,r-1)

def f(x,i):
    n=len(x)
    if i>=(n/2):
        return x
    x[i],x[n-i-1]=x[n-i-1],x[i]
    return f(x,i+1)

main()
    
    
                
