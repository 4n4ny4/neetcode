class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        2 decisions:
        - buy the stock (assuming we have zero stocks curr)
        - sell the stock
        - do nothing
        prices = [1, 2, 3, 4, 5]
        """
        dp = {}
        def calculate(i, bought):
            if i == len(prices):
                return 0
            if (i, bought) in dp:
                return dp[(i, bought)]
            if bought:
                hold = calculate(i + 1, True) # hold
                sell = prices[i] + calculate(i + 1, False) # sell
                res = max(hold, sell) 
            else:
                buy = - prices[i] + calculate(i + 1, True) # buy
                cont = calculate(i + 1, False) # cont
                res = max(buy, cont)

            dp[(i, bought)] = res
            return res
        

        return calculate(0, False)