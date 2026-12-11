import numpy as np 
def main():
    x=np.array([2,5,1,3,14,21,0,11,1])
    print(f(x))

def f(d):
    k = int(input("n: "))
    n = len(d)
    ms = float("-inf")
    ls = 0
    left = 0

    for right in range(n):
        ls += d[right]

        if right-left+1 == k:
            ms = max(ms, ls)
            ls -= d[left]
            left += 1

    return ms

main()