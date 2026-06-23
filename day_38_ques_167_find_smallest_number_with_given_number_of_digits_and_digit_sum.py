# ============================================================
# Day   : 38
# Ques  : 167
# Topic : Greedy
# Title : Find smallest number with given number of digits and digit sum
# Time Complexity  : O(digits)
# Space Complexity : O(digits)
# ============================================================

class Solution:
    def smallestNumber(self, digits: int, digit_sum: int) -> str:
        # Greedy: put smallest possible digit at each position
        if digit_sum == 0 or digit_sum > 9 * digits:
            return "-1"
        result = []
        for i in range(digits - 1, -1, -1):
            # Min digit at this position
            rem = digit_sum - 9 * i
            d = max(1 if i == digits - 1 else 0, rem)
            result.append(str(d))
            digit_sum -= d
        return "".join(result)

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Find smallest number with given number of digits and digit sum' executed.")
    print(sol.smallestNumber(2, 9))
