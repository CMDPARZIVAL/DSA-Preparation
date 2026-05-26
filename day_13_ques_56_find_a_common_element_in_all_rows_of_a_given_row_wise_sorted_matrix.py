# ============================================================
# Day   : 13
# Ques  : 56
# Topic : 2D Arrays
# Title : Find a Common Element in all Rows of a Given Row-Wise Sorted Matrix
# Time Complexity  : O(N*M)
# Space Complexity : O(M)
# ============================================================

class Solution:
    def findCommonElement(self, matrix: list[list[int]]) -> int:
        # Intersect sets of each row
        if not matrix:
            return -1
        common = set(matrix[0])
        for row in matrix[1:]:
            common &= set(row)
            if not common:
                return -1
        return next(iter(common))

if __name__ == "__main__":
    sol = Solution()
    mat = [[1, 2, 3, 4, 5],[2, 4, 5, 8, 10],[3, 5, 7, 9, 11],[1, 3, 5, 7, 9]]
    print(f"Optimal solution for 'Find a Common Element in all Rows of a Given Row-Wise Sorted Matrix' executed.")
    print(sol.findCommonElement(mat))
