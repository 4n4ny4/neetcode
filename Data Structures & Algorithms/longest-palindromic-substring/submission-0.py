class Solution:
    def longestPalindrome(self, s: str) -> str:
        def helper(l, r):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l, r = l -1, r + 1
            return s[l+1:r]
        
        maxP = ""
        for i in range(len(s)):
            p1 = helper(i,i)
            p2 = helper(i, i+1)

            print(p1, p2)
            if len(p1) > len(maxP):
                maxP = p1
            if len(p2) > len(maxP):
                maxP = p2

        return maxP
