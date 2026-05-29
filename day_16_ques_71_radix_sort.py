# ============================================================
# Day   : 16
# Ques  : 71
# Topic : Searching & Sorting
# Title : Radix Sort
# Time Complexity  : O(D * (N + K)) where D=digits, K=10
# Space Complexity : O(N + K)
# ============================================================

class Solution:
    def radixSort(self, arr: list[int]) -> list[int]:
        # Counting sort on each digit from least to most significant
        def counting_sort_by_digit(a, exp):
            output = [0] * len(a)
            count = [0] * 10
            for num in a:
                count[(num // exp) % 10] += 1
            for i in range(1, 10):
                count[i] += count[i - 1]
            for num in reversed(a):
                idx = (num // exp) % 10
                output[count[idx] - 1] = num
                count[idx] -= 1
            return output

        if not arr:
            return arr
        max_val = max(arr)
        exp = 1
        while max_val // exp > 0:
            arr = counting_sort_by_digit(arr, exp)
            exp *= 10
        return arr

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Radix Sort' executed.")
    print(sol.radixSort([170, 45, 75, 90, 802, 24, 2, 66]))
