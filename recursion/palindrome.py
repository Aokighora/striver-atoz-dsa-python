import numpy as np 
def main():
    a=input().lower().strip()
    print(f(a,0))

def f(x,i):
    n=len(x)
    if i>=(n/2):
        return True
    if x[i]!=x[n-i-1]:
        return False
    return f(x,i+1)

main()
    
    
                
