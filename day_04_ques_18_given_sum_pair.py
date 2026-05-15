# ============================================================
# Day   : 4
# Ques  : 18
# Topic : Arrays
# Title : Given Sum Pair
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def hasPairWithSum(self, arr: list[int], target: int) -> bool:
        # Hash set for complement lookup
        seen = set()
        for num in arr:
            if target - num in seen:
                return True
            seen.add(num)
        return False

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Given Sum Pair' executed.")
    print(sol.hasPairWithSum([1, 4, 45, 6, 10, 8], 16))
