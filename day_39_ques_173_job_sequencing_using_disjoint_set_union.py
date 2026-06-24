# ============================================================
# Day   : 39
# Ques  : 173
# Topic : Greedy
# Title : Job sequencing using disjoint set union
# Time Complexity  : O(N log N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def jobSequencingDSU(self, jobs: list[tuple[int, int, int]]) -> int:
        # DSU to find latest available slot <= deadline
        jobs.sort(key=lambda x: -x[2])
        max_d = max(j[1] for j in jobs)
        parent = list(range(max_d + 1))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        total = 0
        for _, deadline, profit in jobs:
            slot = find(deadline)
            if slot > 0:
                parent[slot] = slot - 1
                total += profit
        return total

if __name__ == "__main__":
    sol = Solution()
    jobs = [(1,4,20),(2,1,10),(3,1,40),(4,1,30)]
    print(f"Optimal solution for 'Job sequencing using disjoint set union' executed.")
    print(sol.jobSequencingDSU(jobs))
