class Solution:
    def longestPalindrome(self, s: str) -> str:
        """
        - even vs odd palindrome
        """
        def Palindrome(l, r):
            while l >= 0 and r < len(s):
                if s[l] == s[r]:
                    l -= 1
                    r += 1
                else:
                    break
            return s[l+1:r]


        maxS = ""
        for mid in range(len(s)):
            opt1 = Palindrome(mid, mid)
            opt2 = Palindrome(mid, mid+1)
            if len(opt1) > len(maxS):
                maxS = opt1
            if len(opt2) > len(maxS):
                maxS = opt2
        return maxS
