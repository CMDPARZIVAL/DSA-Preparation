# ============================================================
# Day   : 5
# Ques  : 23
# Topic : Arrays
# Title : Space Optimization Using Bit Manipulations
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def findTwoNonRepeating(self, arr: list[int]) -> tuple[int, int]:
        # XOR all elements to get xor of two unique numbers
        xor = 0
        for num in arr:
            xor ^= num
        # Get rightmost set bit
        set_bit = xor & (-xor)
        x = y = 0
        for num in arr:
            if num & set_bit:
                x ^= num
            else:
                y ^= num
        return x, y

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Space Optimization Using Bit Manipulations' executed.")
    print(sol.findTwoNonRepeating([2, 3, 7, 9, 11, 2, 3, 11]))
