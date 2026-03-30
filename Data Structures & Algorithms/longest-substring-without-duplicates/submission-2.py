class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        L = 0
        length = 0
        visited = set()
        for R in range(len(s)):
            while s[R] in visited:
                visited.remove(s[L])
                L += 1
            visited.add(s[R])
            length = max(length, R - L + 1)
        return length

