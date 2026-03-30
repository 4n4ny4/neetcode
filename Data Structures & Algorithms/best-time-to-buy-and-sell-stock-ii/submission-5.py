class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        def calculate(i, bought):
            res1, res2 = 0, 0
            if i == len(prices):
                return 0
            if (i, bought) in dp:
                return dp[(i, bought)]
            if bought:
                hold = calculate(i + 1, True)
                sell = calculate(i + 1, False) + prices[i]
                res1 = max(hold, sell)
            else:
                buy = calculate(i + 1, True) - prices[i]
                cont = calculate(i + 1, False)
                res2 = max(buy, cont)

            res = max(res1, res2)
            dp[(i, bought)] = res
            return res
        dp = {}
        return calculate(0, False)