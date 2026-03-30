class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        letters = set()
        maxLength = 0
        for r in range(len(s)):
            while s[r] in letters:
                letters.remove(s[l])
                l += 1
            letters.add(s[r])
            maxLength = max(maxLength, r - l + 1)

        return maxLength