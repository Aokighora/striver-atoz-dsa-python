import numpy as np
def main():
    print(miss())

def miss():
    d1=[0,2,3,4,5]
    n=len(d1)
    total=0
    for i in range(n):
        total+=d1[i]
    
    expected_sum=n*(n+1)//2

    return int(expected_sum-total)

main()