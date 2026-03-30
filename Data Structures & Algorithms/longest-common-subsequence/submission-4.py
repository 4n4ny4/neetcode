class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        """
        - return length of LCS of text1 and text2
        - 
        """
        prev = [0] * (len(text2) + 1)
        for r in range(len(text1) - 1, -1, -1):
            curr = [0] * (len(text2) + 1)
            for c in range(len(text2) - 1, -1, -1):
                if text1[r] == text2[c]:
                    curr[c] = 1 + prev[c + 1]
                else:
                    curr[c] = max(curr[c+1], prev[c])
            prev = curr
        return curr[0]

            