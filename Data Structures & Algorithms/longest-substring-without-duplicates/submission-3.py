class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        L, length = 0, 0
        visited = set()
        for R in range(len(s)):
            while s[R] in visited:
                visited.remove(s[L])
                L += 1
            length = max(length, R - L + 1)
            visited.add(s[R])
        return length

