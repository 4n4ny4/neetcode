class Solution:
    def numDecodings(self, s: str) -> int:
        """
        1012
        if len(s) == 1:
            return 1
        if len(s) == 2:
            if s[0] is 1, then we return 1 + dp[i + 1]
        """
        dp = {len(s): 1}
        for i in range(len(s) - 1, -1, -1):
            if s[i] == "0":
                dp[i] = 0
                continue  
            if i+1 in dp:
                dp[i] = dp[i+1]
            if i + 1 < len(s) and ((s[i] == "2" and s[i+1] in "0123456") or s[i] == '1'):
                dp[i] += dp[i+2]
        return dp[0]