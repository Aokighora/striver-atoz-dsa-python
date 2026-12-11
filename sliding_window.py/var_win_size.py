import numpy as np
def main():
    d = np.array([2, 3, 1, 2, 4, 3])
    S = 7
    print(smallest_subarray(d, S))  # Expected: [4, 3]

def smallest_subarray(d, S):
    n = len(d)
    min_len = float("inf")
    best_left = 0
    ls = 0
    left = 0
    right = 0
    while right < n:
        ls += d[right]

        while ls>=S:
            curr_len = right- left+1
            if curr_len < min_len:
                min_len = curr_len
                best_left = left

            ls -= d[left]
            left += 1

        right += 1

    if min_len == float("inf"):
        return np.array([])
    return d[best_left : best_left + min_len]

main()