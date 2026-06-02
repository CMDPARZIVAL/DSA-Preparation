# ============================================================
# Day   : 20
# Ques  : 89
# Topic : Backtracking
# Title : M Coloring Problem
# Time Complexity  : O(M^V) where V = vertices
# Space Complexity : O(V)
# ============================================================

class Solution:
    def graphColoring(self, graph: list[list[int]], m: int, v: int) -> bool:
        color = [0] * v

        def isSafe(node: int, c: int) -> bool:
            for adj in range(v):
                if graph[node][adj] and color[adj] == c:
                    return False
            return True

        def solve(node: int) -> bool:
            if node == v:
                return True
            for c in range(1, m + 1):
                if isSafe(node, c):
                    color[node] = c
                    if solve(node + 1):
                        return True
                    color[node] = 0
            return False

        return solve(0)

if __name__ == "__main__":
    sol = Solution()
    graph = [[0,1,1,1],[1,0,1,0],[1,1,0,1],[1,0,1,0]]
    print(f"Optimal solution for 'M Coloring Problem' executed.")
    print(sol.graphColoring(graph, 3, 4))
