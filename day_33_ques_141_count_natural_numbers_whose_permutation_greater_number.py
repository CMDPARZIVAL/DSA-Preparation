# ============================================================
# Day   : 33
# Ques  : 141
# Topic : Stacks & Queues
# Title : Count natural numbers whose permutation greater number
# Time Complexity  : O(D^D) where D = digits
# Space Complexity : O(D)
# ============================================================

class Solution:
    def countSmallerPermutations(self, n: int) -> int:
        # Count numbers from 1..n that have at least one larger permutation
        # A number has a larger permutation iff its digits are not in descending order
        count = 0
        for i in range(1, n + 1):
            digits = list(str(i))
            if digits != sorted(digits, reverse=True):
                count += 1
        return count

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Count natural numbers whose permutation greater number' executed.")
    print(sol.countSmallerPermutations(15))
