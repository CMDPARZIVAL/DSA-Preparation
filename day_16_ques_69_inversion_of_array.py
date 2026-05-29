# ============================================================
# Day   : 16
# Ques  : 69
# Topic : Searching & Sorting
# Title : Inversion of Array
# Time Complexity  : O(N log N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def countInversions(self, arr: list[int]) -> int:
        # Modified merge sort counts inversions during merge
        def merge_sort(a):
            if len(a) <= 1:
                return a, 0
            mid = len(a) // 2
            left, l_inv = merge_sort(a[:mid])
            right, r_inv = merge_sort(a[mid:])
            merged = []
            inversions = l_inv + r_inv
            i = j = 0
            while i < len(left) and j < len(right):
                if left[i] <= right[j]:
                    merged.append(left[i]); i += 1
                else:
                    merged.append(right[j])
                    inversions += len(left) - i
                    j += 1
            merged.extend(left[i:]); merged.extend(right[j:])
            return merged, inversions
        _, count = merge_sort(arr)
        return count

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Inversion of Array' executed.")
    print(sol.countInversions([2, 4, 1, 3, 5]))
