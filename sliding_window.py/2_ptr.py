import numpy as np
def main():
    d = np.array([2, 5, 1, 3, 14, 21, 0, 11, 1])
    print(f(d))

def f(d):
    k = int(input("n: "))
    n = len(d)
    ms = float("-inf")
    ls = 0
    left = 0
    right = 0
    while right < n:
        ls += d[right]
        if right - left + 1 == k:
            ms = max(ms, ls)
            ls -= d[left]
            left += 1
        right += 1
    return ms

main()