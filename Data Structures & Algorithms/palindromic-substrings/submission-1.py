class Solution:
    def countSubstrings(self, s: str) -> int:
        """
        - for i in range(len(s))
        """
        def isPalindrome(l, r):
            count = 0
            while l >= 0 and r < len(s):
                if s[l] == s[r]:
                    count += 1
                    l -= 1
                    r += 1
                else:
                    break
            return count
        
        count = 0
        for i in range(len(s)):
            opt1 = isPalindrome(i, i)
            opt2 = isPalindrome(i, i+1)
            count += (opt1 + opt2)
        return count

        