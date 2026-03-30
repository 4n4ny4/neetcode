class Solution:
    def isPalindrome(self, s: str) -> bool:
        i = 0
        j = len(s) - 1
        while i < j:
            while (i < len(s) and j < len(s)) and not (s[i].isalpha() or s[i].isdigit()):
                i += 1
            while (i < len(s) and j < len(s)) and not (s[j].isalpha() or s[j].isdigit()):
                j -= 1
            if (i < len(s) and j < len(s)) and s[i].lower() != s[j].lower():
                return False
            i += 1
            j -= 1
        return True