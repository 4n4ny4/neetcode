class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        lp = ""
        firstWord = strs[0]
        for i in range(len(firstWord)):
            lp += firstWord[i]
            for j in range(1, len(strs)):
                if strs[j][:i+1] != lp:
                    return lp[:i]
        return lp
        

