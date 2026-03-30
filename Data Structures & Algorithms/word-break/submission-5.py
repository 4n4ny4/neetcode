class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        """
        dp[i] = wether we can segment the string starting at i into words in wordDict
        recurrence relation:
        """
        dp = defaultdict(bool)
        dp[len(s)] = True
        for i in range(len(s) - 1, -1, -1):
            for word in wordDict:
                if s[i:i + len(word)] == word and dp[i + len(word)]:
                    dp[i] = True
        return dp[0]


        # cache = {}
        # def dfs(i):
        #     if i == len(s):
        #         return True
        #     if i in cache:
        #         return cache[i]
        #     for word in wordDict:
        #         if s[i:i + len(word)] == word:
        #             if dfs(i + len(word)):
        #                 cache[i] = True
        #                 return True
        #     cache[i] = False
        #     return False
        # return dfs(0)