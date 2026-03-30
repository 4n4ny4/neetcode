class Solution:
    def climbStairs(self, n: int) -> int:
        
        cache = {}
        def climbStairsHelper(n, cache):
            if n == 2:
                return 2
            if n == 1:
                return 1
            if n in cache:
                return cache[n]
            cache[n] = self.climbStairs(n - 1) + self.climbStairs(n - 2)
            return cache[n]
        return climbStairsHelper(n, cache)
        
