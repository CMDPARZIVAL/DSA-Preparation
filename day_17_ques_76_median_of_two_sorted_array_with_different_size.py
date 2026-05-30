# ============================================================
# Day   : 17
# Ques  : 76
# Topic : Searching & Sorting
# Title : Median of Two Sorted Array with Different Size
# Time Complexity  : O(log(min(N, M)))
# Space Complexity : O(1)
# ============================================================

class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        # Binary search on smaller array for the correct partition
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        m, n = len(nums1), len(nums2)
        lo, hi = 0, m
        while lo <= hi:
            i = (lo + hi) // 2
            j = (m + n + 1) // 2 - i
            max_left1 = nums1[i - 1] if i > 0 else float('-inf')
            min_right1 = nums1[i] if i < m else float('inf')
            max_left2 = nums2[j - 1] if j > 0 else float('-inf')
            min_right2 = nums2[j] if j < n else float('inf')
            if max_left1 <= min_right2 and max_left2 <= min_right1:
                if (m + n) % 2:
                    return float(max(max_left1, max_left2))
                return (max(max_left1, max_left2) + min(min_right1, min_right2)) / 2.0
            elif max_left1 > min_right2:
                hi = i - 1
            else:
                lo = i + 1
        return 0.0

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Median of Two Sorted Array with Different Size' executed.")
    print(sol.findMedianSortedArrays([1, 3], [2]))
