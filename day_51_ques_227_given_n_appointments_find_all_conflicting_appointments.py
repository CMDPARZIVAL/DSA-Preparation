# ============================================================
# Day   : 51
# Ques  : 227
# Topic : Binary Search Trees
# Title : Given n appointments, find all conflicting appointments
# Time Complexity  : O(N log N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def findConflicting(self, appointments: list[tuple[int, int]]) -> list[tuple[tuple[int,int], tuple[int,int]]]:
        # Sort by start; check for overlaps using a sorted structure
        appointments.sort()
        conflicts = []
        for i in range(len(appointments)):
            for j in range(i + 1, len(appointments)):
                a, b = appointments[i], appointments[j]
                if b[0] < a[1]:  # overlap
                    conflicts.append((a, b))
                else:
                    break
        return conflicts

if __name__ == "__main__":
    sol = Solution()
    appts = [(1,5),(3,7),(2,6),(10,15),(5,6),(4,100)]
    print(f"Optimal solution for 'Given n appointments, find all conflicting appointments' executed.")
    print(sol.findConflicting(appts))
