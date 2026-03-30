class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        if len(s) == 1:
            return 1
        l, r  = 0, 1
        maxLength = 0
        letters = set()
        letters.add(s[l])
        while l < r and r < len(s):
            while s[r] in letters:
                letters.remove(s[l])
                l += 1
            letters.add(s[r])
            r += 1
            maxLength = max(maxLength, r - l)
        return maxLength
