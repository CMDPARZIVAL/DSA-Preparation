# ============================================================
# Day   : 17
# Ques  : 78
# Topic : Searching & Sorting
# Title : Print Subarrays with 0 Sum
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

from collections import defaultdict

class Solution:
    def findSubArrays(self, arr: list[int]) -> list[tuple[int, int]]:
        # Prefix sum: if same sum appears twice, subarray between has sum 0
        prefix_map = defaultdict(list)
        prefix_map[0].append(-1)
        prefix_sum = 0
        result = []
        for i, num in enumerate(arr):
            prefix_sum += num
            for prev in prefix_map[prefix_sum]:
                result.append((prev + 1, i))
            prefix_map[prefix_sum].append(i)
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Print Subarrays with 0 Sum' executed.")
    print(sol.findSubArrays([6, 3, -1, -3, 4, -2, 2, 4, 6, -12, -7]))
