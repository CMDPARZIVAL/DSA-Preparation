# ============================================================
# Day   : 17
# Ques  : 74
# Topic : Searching & Sorting
# Title : Check if Reversing a Sub Array Make the Array Sorted
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def checkSorted(self, arr: list[int]) -> bool:
        # Find the unsorted segment; check if reversing it sorts the array
        n = len(arr)
        left = right = -1
        for i in range(n - 1):
            if arr[i] > arr[i + 1]:
                if left == -1:
                    left = i
                right = i + 1
        if left == -1:
            return True
        arr[left:right + 1] = arr[left:right + 1][::-1]
        return arr == sorted(arr)

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Check if Reversing a Sub Array Make the Array Sorted' executed.")
    print(sol.checkSorted([3, 2, 1, 4, 5]))
