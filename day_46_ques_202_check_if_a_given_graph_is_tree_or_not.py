# ============================================================
# Day   : 46
# Ques  : 202
# Topic : Binary Trees
# Title : Check if a given graph is tree or not
# Time Complexity  : O(V + E)
# Space Complexity : O(V)
# ============================================================

class Solution:
    def isTree(self, v: int, adj: list[list[int]]) -> bool:
        # A graph is a tree if it has V-1 edges and is connected
        visited = [False] * v

        def dfs(node, parent):
            visited[node] = True
            for neighbor in adj[node]:
                if not visited[neighbor]:
                    if not dfs(neighbor, node):
                        return False
                elif neighbor != parent:
                    return False
            return True

        if not dfs(0, -1):
            return False
        return all(visited)

if __name__ == "__main__":
    sol = Solution()
    adj = [[1, 2], [0, 2], [0, 1]]
    print(f"Optimal solution for 'Check if a given graph is tree or not' executed.")
    print(sol.isTree(3, adj))
