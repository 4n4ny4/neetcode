class Solution:
    def romanToInt(self, s: str) -> int:
        romanInt = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
        res = 0
        i = 0
        while i < len(s):
            if (s[i] == 'I' and i + 1 < len(s) and s[i+1] in "VX") or (s[i] == 'X' and i + 1 < len(s) and s[i+1] in "LC") or (s[i] == 'C' and i + 1 < len(s) and s[i + 1] in "DM"):
                res += (romanInt[s[i + 1]] - romanInt[s[i]])
                i += 2
            else:
                res += romanInt[s[i]]
                i += 1
        return res

