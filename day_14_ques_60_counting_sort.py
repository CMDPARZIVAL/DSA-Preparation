# ============================================================
# Day   : 14
# Ques  : 60
# Topic : Searching & Sorting
# Title : counting sort
# Time Complexity  : O(N + K)
# Space Complexity : O(K)
# ============================================================

class Solution:
    def countingSort(self, arr: list[int]) -> list[int]:
        # Count occurrences, then rebuild sorted array
        if not arr:
            return []
        max_val = max(arr)
        count = [0] * (max_val + 1)
        for num in arr:
            count[num] += 1
        result = []
        for i, c in enumerate(count):
            result.extend([i] * c)
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'counting sort' executed.")
    print(sol.countingSort([4, 2, 2, 8, 3, 3, 1]))
