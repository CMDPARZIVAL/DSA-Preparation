# ============================================================
# Day   : 22
# Ques  : 96
# Topic : Backtracking
# Title : Partition of Set into K Subsets with Equal Sum
# Time Complexity  : O(K * 2^N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def canPartitionKSubsets(self, nums: list[int], k: int) -> bool:
        total = sum(nums)
        if total % k:
            return False
        target = total // k
        nums.sort(reverse=True)
        if nums[0] > target:
            return False
        buckets = [0] * k

        def backtrack(idx: int) -> bool:
            if idx == len(nums):
                return all(b == target for b in buckets)
            seen = set()
            for i in range(k):
                if buckets[i] in seen:
                    continue
                if buckets[i] + nums[idx] <= target:
                    seen.add(buckets[i])
                    buckets[i] += nums[idx]
                    if backtrack(idx + 1):
                        return True
                    buckets[i] -= nums[idx]
            return False

        return backtrack(0)

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Partition of Set into K Subsets with Equal Sum' executed.")
    print(sol.canPartitionKSubsets([4, 3, 2, 3, 5, 2, 1], 4))
