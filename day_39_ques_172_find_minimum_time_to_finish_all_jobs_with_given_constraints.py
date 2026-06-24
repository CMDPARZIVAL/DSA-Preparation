# ============================================================
# Day   : 39
# Ques  : 172
# Topic : Greedy
# Title : Find minimum time to finish all jobs with given constraints
# Time Complexity  : O(N log N + K log max_time)
# Space Complexity : O(K)
# ============================================================

class Solution:
    def minimumTimeRequired(self, jobs: list[int], k: int) -> int:
        # Binary search on answer; greedy check with backtracking
        jobs.sort(reverse=True)

        def canFinish(max_time: int) -> bool:
            workers = [0] * k
            def backtrack(idx: int) -> bool:
                if idx == len(jobs): return True
                seen = set()
                for i in range(k):
                    if workers[i] in seen: continue
                    if workers[i] + jobs[idx] <= max_time:
                        seen.add(workers[i])
                        workers[i] += jobs[idx]
                        if backtrack(idx + 1): return True
                        workers[i] -= jobs[idx]
                return False
            return backtrack(0)

        lo, hi = max(jobs), sum(jobs)
        while lo < hi:
            mid = (lo + hi) // 2
            if canFinish(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Find minimum time to finish all jobs with given constraints' executed.")
    print(sol.minimumTimeRequired([3, 2, 3], 3))
