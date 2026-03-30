class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        goal: find longest substring without duplicates
        strat:
        - L = 0
        length = 0
        for R in range(len(str)):
            if nums[R] == nums[L]:
                L = R
            R += 1
            length = max(length, R-L+1)
        """


        L = 0
        length = 0
        visited = {}
        for R in range(len(s)):
            if s[R] in visited.keys() and visited[s[R]] >= L:
                index = visited[s[R]]
                L = index + 1
            visited[s[R]] = R
            length = max(length, R-L+1)

        return length











