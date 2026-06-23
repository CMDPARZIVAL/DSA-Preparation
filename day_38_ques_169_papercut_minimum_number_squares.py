# ============================================================
# Day   : 38
# Ques  : 169
# Topic : Greedy
# Title : paper-cut minimum number squares
# Time Complexity  : O(log(min(p,q)))
# Space Complexity : O(1)
# ============================================================

class Solution:
    def minimumSquares(self, p: int, q: int) -> int:
        # Greedy: always cut the largest possible square (GCD approach)
        count = 0
        while p > 0 and q > 0:
            count += p // q
            p, q = q, p % q
        return count

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'paper-cut minimum number squares' executed.")
    print(sol.minimumSquares(36, 30))
