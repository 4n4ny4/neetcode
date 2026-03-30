class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        nextbuy, curbuy = 0, 0
        nextsell, cursell = 0, 0

        for i in range(len(prices) - 1, -1, -1):
            curbuy = max(nextbuy, nextsell - prices[i])
            cursell = max(nextsell, nextbuy + prices[i])

            nextbuy = curbuy
            nextsell = cursell
        return nextbuy