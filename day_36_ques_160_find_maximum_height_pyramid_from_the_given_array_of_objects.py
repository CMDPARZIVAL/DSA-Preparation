# ============================================================
# Day   : 36
# Ques  : 160
# Topic : Greedy
# Title : Find maximum height pyramid from the given array of objects
# Time Complexity  : O(N log N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def maxHeight(self, arr: list[int]) -> int:
        # Sort; greedily fill each level requiring 1, 2, 3... objects
        arr.sort()
        level = height = 0
        needed = 1
        for val in arr:
            level += val
            if level >= needed:
                height += 1
                level -= needed
                needed += 1
        return height

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Find maximum height pyramid from the given array of objects' executed.")
    print(sol.maxHeight([1, 2, 3, 4, 5, 6]))
