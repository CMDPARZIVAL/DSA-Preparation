# ============================================================
# Day   : 6
# Ques  : 26
# Topic : Arrays
# Title : Mo's Algorithm
# Time Complexity  : O((N + Q) * sqrt(N))
# Space Complexity : O(N + Q)
# ============================================================

import math
from collections import defaultdict

class Solution:
    def mosAlgorithm(self, arr: list[int], queries: list[tuple[int, int]]) -> list[int]:
        # Mo's algorithm for range sum queries
        n = len(arr)
        block = int(math.sqrt(n))
        indexed = sorted(enumerate(queries), key=lambda x: (x[1][0] // block, x[1][1]))
        answers = [0] * len(queries)
        cur_sum = cur_l = cur_r = 0

        def add(idx):
            nonlocal cur_sum
            cur_sum += arr[idx]

        def remove(idx):
            nonlocal cur_sum
            cur_sum -= arr[idx]

        cur_l, cur_r = 0, -1
        for qi, (l, r) in indexed:
            while cur_r < r:
                cur_r += 1; add(cur_r)
            while cur_l > l:
                cur_l -= 1; add(cur_l)
            while cur_r > r:
                remove(cur_r); cur_r -= 1
            while cur_l < l:
                remove(cur_l); cur_l += 1
            answers[qi] = cur_sum
        return answers

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Mo's Algorithm' executed.")
    arr = [1, 2, 3, 4, 5]
    queries = [(0, 2), (1, 4), (2, 4)]
    print(sol.mosAlgorithm(arr, queries))
