# ============================================================
# Day   : 40
# Ques  : 176
# Topic : Greedy
# Title : Minimize Cash Flow among a given set of friends who have borrowed money from each other
# Time Complexity  : O(N^2)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def minimizeCashFlow(self, graph: list[list[int]]) -> None:
        n = len(graph)
        amount = [0] * n
        for i in range(n):
            for j in range(n):
                amount[i] += graph[j][i] - graph[i][j]

        def minCashFlowRec(amount):
            max_credit = max(range(n), key=lambda x: amount[x])
            max_debit = min(range(n), key=lambda x: amount[x])
            if amount[max_credit] == 0 and amount[max_debit] == 0:
                return
            settle = min(amount[max_credit], -amount[max_debit])
            amount[max_credit] -= settle
            amount[max_debit] += settle
            print(f"Person {max_debit} pays {settle} to Person {max_credit}")
            minCashFlowRec(amount)

        minCashFlowRec(amount)

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Minimize Cash Flow among a given set of friends who have borrowed money from each other' executed.")
    graph = [[0,1000,2000],[0,0,5000],[0,0,0]]
    sol.minimizeCashFlow(graph)
