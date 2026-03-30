class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        dp = defaultdict(bool)
        dp[len(s) - 1] = True 
        for i in range(len(s) - 2, -1, -1):
            for j in range(i + minJump, min(i + maxJump, len(s) - 1) + 1):
                if s[j] == '0':
                    dp[i] = dp[j] or dp[i]
        print(dp)
        return dp[0]





        # cache = {}
        # def dfs(i):
        #     if i >= len(s):
        #         return False
        #     if i == len(s) - 1:
        #         return True
        #     if i in cache:
        #         return cache[i]
        #     for j in range(i + minJump, min(i + maxJump, len(s) - 1)+1):
        #         if s[j] == '0':
        #             if dfs(j):
        #                 cache[i] = True
        #                 return True
        #         else:
        #             continue
        #     cache[i] = False
        #     return False
        
        
        res = dfs(0)
        print(cache)
        return res