class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        # we gonna try thte recursive sol first O(2^n)
        def dfs(i, cap):
            if i == len(profit):
                return 0
            maxProfit = dfs(i + 1, cap) #exclude
            if cap - weight[i] >= 0:
                p = profit[i] + dfs(i + 1, cap - weight[i]) # include
                maxProfit = max(maxProfit, p)
            return maxProfit
        return dfs(0, capacity)