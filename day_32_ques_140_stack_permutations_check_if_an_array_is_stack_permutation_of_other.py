# ============================================================
# Day   : 32
# Ques  : 140
# Topic : Stacks & Queues
# Title : Stack permutations check if an array is stack permutation of other
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def isStackPermutation(self, inp: list[int], out: list[int]) -> bool:
        # Simulate push/pop operations
        stack = []
        j = 0
        for val in inp:
            stack.append(val)
            while stack and j < len(out) and stack[-1] == out[j]:
                stack.pop(); j += 1
        return j == len(out)

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Stack permutations check if an array is stack permutation of other' executed.")
    print(sol.isStackPermutation([1, 2, 3], [2, 1, 3]))
