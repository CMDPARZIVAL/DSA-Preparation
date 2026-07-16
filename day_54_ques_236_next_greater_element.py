# ============================================================
# Day   : 54
# Ques  : 236
# Topic : Heaps & Hashing
# Title : Next Greater Element
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        # Build next-greater map for nums2 using monotonic stack
        nge_map = {}
        stack = []
        for num in nums2:
            while stack and stack[-1] < num:
                nge_map[stack.pop()] = num
            stack.append(num)
        return [nge_map.get(n, -1) for n in nums1]

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Next Greater Element' executed.")
    print(sol.nextGreaterElement([4, 1, 2], [1, 3, 4, 2]))
