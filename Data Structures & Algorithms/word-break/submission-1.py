class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        """
        two decisions: cut at that letter if it creates a word in wordDict or continue the word

        let's keep i as a pointer to start of word and j as pointer to where we are

        """
        res = []
        dp = {}
        def dfs(i, j):
            if i >= len(s):
                return True
            if j >= len(s) and s[i:] not in wordDict:
                return False
            if j >= len(s) and s[i:] in wordDict:
                return True
            if (i, j) in dp:
                return dp[(i,j)]
            
            res = dfs(i, j+1) or (s[i:j+1] in wordDict and dfs(j+1, j+1))
            dp[(i, j)] = res
            return res
            
        return dfs(0, 0)
