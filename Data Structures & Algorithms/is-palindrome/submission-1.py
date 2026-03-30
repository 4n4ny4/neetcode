class Solution:
    def isPalindrome(self, s: str) -> bool:
        L, R = 0, len(s) - 1
        while L < R:
            if not s[L].isalnum():
                L += 1
                print('j')
                continue
            if not s[R].isalnum():
                R -= 1
                print('k')
                continue
            print(s[L])
            print(s[R])
            if s[L].lower() == s[R].lower():
                L += 1
                R -= 1
                print("in here")
            else:
                return False
        return True