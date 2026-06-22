# ============================================================
# Day   : 37
# Ques  : 164
# Topic : Greedy
# Title : Greedy algorithm egyptian fraction
# Time Complexity  : O(log(a/b) * log(a/b))
# Space Complexity : O(log(a/b))
# ============================================================

import math

class Solution:
    def egyptianFraction(self, numerator: int, denominator: int) -> list[str]:
        # Greedy: always pick 1/ceil(d/n)
        result = []
        while numerator > 0:
            x = math.ceil(denominator / numerator)
            result.append(f"1/{x}")
            numerator = numerator * x - denominator
            denominator = denominator * x
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Greedy algorithm egyptian fraction' executed.")
    print(sol.egyptianFraction(6, 14))
