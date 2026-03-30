class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        l, r = 0, 1
        maxLength = 1
        chars = set()
        length = 1
        while l < r and r < len(s):
            chars.add(s[l])
            if s[r] in chars:
                l += 1
                r = l + 1
                length = 1
                chars = set()
            else:
                chars.add(s[r])
                r += 1
                length += 1
            maxLength = max(length, maxLength)
        return maxLength