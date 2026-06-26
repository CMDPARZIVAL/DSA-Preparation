# ============================================================
# Day   : 40
# Ques  : 175
# Topic : Greedy
# Title : Minimum edges to reverse to make path from a source to a destination
# Time Complexity  : O(V + E)
# Space Complexity : O(V + E)
# ============================================================

from collections import deque

class Solution:
    def minEdgesToReverse(self, n: int, edges: list[tuple[int,int]], src: int, dst: int) -> int:
        # 0-1 BFS: original edges have weight 0, reversed have weight 1
        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append((v, 0))
            graph[v].append((u, 1))
        dist = [float("inf")] * n
        dist[src] = 0
        dq = deque([src])
        while dq:
            u = dq.popleft()
            for v, w in graph[u]:
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    if w == 0:
                        dq.appendleft(v)
                    else:
                        dq.append(v)
        return dist[dst]

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Minimum edges to reverse to make path from a source to a destination' executed.")
    print(sol.minEdgesToReverse(5, [(0,1),(0,2),(1,3),(2,3),(3,4)], 0, 4))
