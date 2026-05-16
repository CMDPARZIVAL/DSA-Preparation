# ============================================================
# Day   : 5
# Ques  : 24
# Topic : Arrays
# Title : Subarray Sum Divisible K
# Time Complexity  : O(N)
# Space Complexity : O(K)
# ============================================================

class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        # Prefix sum mod k; two subarrays with same mod have diff divisible by k
        remainder_count = {0: 1}
        prefix_sum = count = 0
        for num in nums:
            prefix_sum += num
            mod = prefix_sum % k
            count += remainder_count.get(mod, 0)
            remainder_count[mod] = remainder_count.get(mod, 0) + 1
        return count

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Subarray Sum Divisible K' executed.")
    print(sol.subarraysDivByK([4, 5, 0, -2, -3, 1], 5))
