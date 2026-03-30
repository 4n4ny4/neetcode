class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        chars = {}
        maxL = 0
        l, r = 0, 0
        if len(s) <= 0:
            return len(s)
        while r < len(s):
            print(chars)
            if s[r] in chars:
                if l <= chars[s[r]]:
                    l = chars[s[r]] + 1
            chars[s[r]] = r
            print(l, r)
            maxL = max(maxL, r - l + 1)
            r += 1
        return maxL
        
