class Solution:
    def validPalindrome(self, s: str) -> bool:
        def calculate(i, j, deleted):
            if i >= j:
                return True
            if s[i] == s[j]:
                return calculate(i + 1, j - 1, deleted)
            elif s[i] != s[j]:
                if deleted:
                    return False
                else:
                    return calculate(i + 1, j, True) or calculate(i, j - 1, True)

        return calculate(0, len(s) - 1, False)