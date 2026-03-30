class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        """
        find greatest sum subset less than sum//2
        """
        dp = {}
        def dfs(i, curSum):
            if i == len(stones):
                return curSum
            if (i, curSum) in dp:
                return dp[(i, curSum)]
            
            dp[(i, curSum)] = dfs(i + 1, curSum)
            if stones[i] + curSum <= target:
                dp[(i, curSum)] = max(dfs(i + 1, curSum + stones[i]), dp[(i, curSum)])
            return dp[(i, curSum)]
        
        target = sum(stones) // 2
        print(target)
        return sum(stones) - (2 * dfs(0, 0))
            


                





            
        