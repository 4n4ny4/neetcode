class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        """
        - return min number of coins to make exact target amount
        """
        cache = {}
        def dfs(i, total, count):
            if (i, total, count) in cache:
                return cache[(i, total, count)]
            if i == len(coins):
                return float('inf')
            if total > amount:
                return float('inf')
            if total == amount:
                return count
            cnt = min(dfs(i, total + coins[i], count + 1), dfs(i + 1, total, count))
            cache[(i, total, count)] = cnt
            return cnt
        res = dfs(0,0,0) 
        return res if res != float('inf') else -1

