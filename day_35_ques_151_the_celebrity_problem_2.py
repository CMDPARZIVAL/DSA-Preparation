# ============================================================
# Day   : 35
# Ques  : 151
# Topic : Stacks & Queues
# Title : The celebrity problem
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def celebrity(self, matrix: list[list[int]]) -> int:
        # Stack-based elimination
        n = len(matrix)
        stack = list(range(n))
        while len(stack) > 1:
            a = stack.pop(); b = stack.pop()
            if matrix[a][b]:
                stack.append(b)
            else:
                stack.append(a)
        candidate = stack[0]
        row_sum = sum(matrix[candidate])
        col_sum = sum(matrix[r][candidate] for r in range(n))
        if row_sum == 0 and col_sum == n - 1:
            return candidate
        return -1

if __name__ == "__main__":
    sol = Solution()
    mat = [[0,1,1,0],[0,0,0,0],[0,0,0,0],[0,1,1,0]]
    print(f"Optimal solution for 'The celebrity problem' executed.")
    print(sol.celebrity(mat))
