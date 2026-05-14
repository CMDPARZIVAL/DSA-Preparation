# ============================================================
# Day   : 3
# Ques  : 15
# Topic : Arrays
# Title : Find Pair with Sum in Sorted & Rotated Array
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def pairInSortedRotated(self, arr: list[int], k: int) -> bool:
        # Find the pivot, then use two-pointer technique
        n = len(arr)
        pivot = 0
        for i in range(n - 1):
            if arr[i] > arr[i + 1]:
                pivot = i + 1
                break
        left = pivot
        right = (pivot - 1 + n) % n
        while left != right:
            total = arr[left] + arr[right]
            if total == k:
                return True
            elif total < k:
                left = (left + 1) % n
            else:
                right = (right - 1 + n) % n
        return False

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Find Pair with Sum in Sorted & Rotated Array' executed.")
    print(sol.pairInSortedRotated([11, 15, 6, 8, 9, 10], 16))
