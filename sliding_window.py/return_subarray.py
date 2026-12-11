import numpy as np
def main():
    d = np.array([2, 5, 1, 3, 14, 21, 0, 11, 1])
    print(f(d))

def f(d):
    k = int(input("n: "))
    n = len(d)
    ms = float("-inf")
    best_left = 0
    ls = 0
    left = 0
    right = 0
    while right < n:
        ls += d[right]
        if right - left + 1 == k:
            if ls > ms:
                ms = ls
                best_left = left
            ls -= d[left]
            left += 1
        right += 1

    return d[best_left : best_left+k]

main()