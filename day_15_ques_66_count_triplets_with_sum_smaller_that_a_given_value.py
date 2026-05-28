# ============================================================
# Day   : 15
# Ques  : 66
# Topic : Searching & Sorting
# Title : count triplets with sum smaller that a given value
# Time Complexity  : O(N^2)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def countTriplets(self, arr: list[int], target: int) -> int:
        # Sort, fix first element, two-pointer for rest
        arr.sort()
        count = 0
        for i in range(len(arr) - 2):
            left, right = i + 1, len(arr) - 1
            while left < right:
                if arr[i] + arr[left] + arr[right] < target:
                    count += right - left
                    left += 1
                else:
                    right -= 1
        return count

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'count triplets with sum smaller that a given value' executed.")
    print(sol.countTriplets([5, 1, 3, 4, 7], 12))
