class Solution:
    def numDecodings(self, s: str) -> int:
        """
        dp[i] - how many ways you can decode the string starting from i
        """
        dp = defaultdict(int)
        dp[len(s)] = 1
        for i in range(len(s) - 1, -1, -1):
            if s[i] != '0':
                dp[i] = dp[i + 1]
                if i + 1 < len(s):
                    number = s[i] + s[i+1]
                    if 10 <= int(number) <= 26:
                        dp[i] += dp[i+2]
            
        print(dp)
        return dp[0]
            

            
            





        # cache = {}
        # def dfs(i):
        #     if i == len(s):
        #         return 1
        #     if i in cache:
        #         return cache[i]

        #     number = s[i:i + 2]
        #     if number[0] == '0':
        #         return 0
        #     opt1 = dfs(i + 1)
        #     opt2 = 0
        #     if len(number) >= 2 and (0 <= int(number) <= 26):
        #         opt2 = dfs(i + 2)
        #     cache[i] = opt1 + opt2
        #     return opt1 + opt2
        # return dfs(0)


        