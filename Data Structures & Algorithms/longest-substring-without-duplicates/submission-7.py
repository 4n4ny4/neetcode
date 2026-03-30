class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        two ptrs: l and r

        """
        l, r  = 0, 1 
        maxLength = 0
        letters = set()
        for r in range(len(s)):
            while s[r] in letters:
                letters.remove(s[l])
                l += 1
            letters.add(s[r])
            r += 1
            maxLength = max(maxLength, r - l)
        return maxLength



            