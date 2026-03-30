class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        cache = defaultdict(int)
        for i in range(len(profit)):
            for cap in range(capacity+1):
                # exclude
                opt1 = cache[(i - 1, cap)]
                opt2 = 0
                if cap - weight[i] >= 0:
                    opt2 = profit[i] + cache[(i-1, cap - weight[i])]
                cache[(i, cap)] = max(opt2, opt1)
        return cache[(len(profit) - 1, cap)]