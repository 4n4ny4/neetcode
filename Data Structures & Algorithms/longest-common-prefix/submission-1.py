class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        lp = ""
        firstWord = strs[0]
        for i in range(len(firstWord)):
            for s in strs:
                if len(s) == i or firstWord[i] != s[i]:
                    return lp
            lp += firstWord[i]
        return lp
        

