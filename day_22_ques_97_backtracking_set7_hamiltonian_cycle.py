# ============================================================
# Day   : 22
# Ques  : 97
# Topic : Backtracking
# Title : Backtracking set-7 hamiltonian cycle
# Time Complexity  : O(N!)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def hamiltonianCycle(self, graph: list[list[int]], v: int) -> list[int]:
        path = [-1] * v
        path[0] = 0

        def isSafe(vertex: int, pos: int) -> bool:
            if graph[path[pos - 1]][vertex] == 0:
                return False
            return vertex not in path

        def solve(pos: int) -> bool:
            if pos == v:
                return graph[path[pos - 1]][path[0]] == 1
            for vertex in range(1, v):
                if isSafe(vertex, pos):
                    path[pos] = vertex
                    if solve(pos + 1):
                        return True
                    path[pos] = -1
            return False

        if not solve(1):
            return []
        return path + [path[0]]

if __name__ == "__main__":
    sol = Solution()
    graph = [[0,1,0,1,0],[1,0,1,1,1],[0,1,0,0,1],[1,1,0,0,1],[0,1,1,1,0]]
    print(f"Optimal solution for 'Backtracking set-7 hamiltonian cycle' executed.")
    print(sol.hamiltonianCycle(graph, 5))
