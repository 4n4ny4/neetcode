class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        # we gonna try thte recursive sol first O(2^n)
        cache = {}
        def dfs(i, cap):
            if i == len(profit):
                return 0
            if (i, cap) in cache:
                return cache[(i, cap)]
            cache[(i, cap)] = dfs(i + 1, cap) #exclude
            if cap - weight[i] >= 0:
                p = profit[i] + dfs(i + 1, cap - weight[i]) # include
                cache[(i, cap)] = max(cache[(i, cap)], p)
            return cache[(i, cap)]
        return dfs(0, capacity)