# ============================================================
# Day   : 37
# Ques  : 163
# Topic : Greedy
# Title : Job sequencing problem
# Time Complexity  : O(N^2)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def jobSequencing(self, jobs: list[tuple[int, int, int]]) -> tuple[int, int]:
        # Sort by profit desc; assign each job to latest free slot
        jobs.sort(key=lambda x: -x[2])
        max_deadline = max(j[1] for j in jobs)
        slot = [-1] * (max_deadline + 1)
        count = profit = 0
        for job_id, deadline, job_profit in jobs:
            for t in range(min(deadline, max_deadline), 0, -1):
                if slot[t] == -1:
                    slot[t] = job_id
                    count += 1
                    profit += job_profit
                    break
        return count, profit

if __name__ == "__main__":
    sol = Solution()
    jobs = [(1,4,20),(2,1,10),(3,1,40),(4,1,30)]
    print(f"Optimal solution for 'Job sequencing problem' executed.")
    print(sol.jobSequencing(jobs))
