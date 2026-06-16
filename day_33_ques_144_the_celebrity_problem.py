# ============================================================
# Day   : 33
# Ques  : 144
# Topic : Stacks & Queues
# Title : The Celebrity Problem
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def findCelebrity(self, n: int, knows) -> int:
        # Two-pointer elimination: celebrity neither knows others nor is unknown
        candidate = 0
        for i in range(1, n):
            if knows(candidate, i):
                candidate = i
        for i in range(n):
            if i != candidate:
                if knows(candidate, i) or not knows(i, candidate):
                    return -1
        return candidate

if __name__ == "__main__":
    sol = Solution()
    mat = [[0,1,0],[0,0,0],[0,1,0]]
    knows = lambda a, b: mat[a][b] == 1
    print(f"Optimal solution for 'The Celebrity Problem' executed.")
    print(sol.findCelebrity(3, knows))
