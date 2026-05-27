# ============================================================
# Day   : 14
# Ques  : 59
# Topic : Searching & Sorting
# Title : Permute Two Arrays such that Sum of Every Pair is Greater or Equal to K
# Time Complexity  : O(N log N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def checkPairSum(self, a: list[int], b: list[int], k: int) -> bool:
        # Sort a ascending, b descending; check each pair
        a.sort()
        b.sort(reverse=True)
        return all(a[i] + b[i] >= k for i in range(len(a)))

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Permute Two Arrays such that Sum of Every Pair is Greater or Equal to K' executed.")
    print(sol.checkPairSum([3, 5, 7], [6, 2, 4], 9))
