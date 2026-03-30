class Solution:
    def longestPalindrome(self, s: str) -> str:
        def isPalindrome(i, j):
            start, end = i, j
            while start >= 0 and end < len(s):
                if s[start] == s[end]:
                    start -= 1
                    end += 1
                else:
                    return s[start + 1:end]
            return s[start + 1:end]
        
        maxLen = 0
        maxString = ""
        for i in range(len(s)):
            string = isPalindrome(i, i)
            if len(string) > maxLen:
                maxLen = len(string)
                maxString = string

        for i in range(len(s) - 1):
            if s[i] == s[i + 1]:
                string = isPalindrome(i, i + 1)
                if len(string) > maxLen:
                    maxLen = len(string)
                    maxString = string
        return maxString
