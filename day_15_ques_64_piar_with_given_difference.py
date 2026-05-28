# ============================================================
# Day   : 15
# Ques  : 64
# Topic : Searching & Sorting
# Title : Piar with given difference
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def findPair(self, arr: list[int], n: int, diff: int) -> bool:
        # Hash set: check if (x + diff) or (x - diff) exists
        seen = set(arr)
        for num in arr:
            if diff == 0:
                if arr.count(num) > 1:
                    return True
            else:
                if num + diff in seen or num - diff in seen:
                    return True
        return False

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Piar with given difference' executed.")
    print(sol.findPair([5, 20, 3, 2, 50, 80], 6, 78))
