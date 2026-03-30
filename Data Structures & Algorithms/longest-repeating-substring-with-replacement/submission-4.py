class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxCount = 0
        for i in range(len(s)):
            count, maxF = {}, 0
            for j in range(i, len(s)):
                count[s[j]] = count.get(s[j], 0) + 1
                maxF = max(maxF, count[s[j]])
                if (j - i + 1) - maxF <= k:
                    maxCount = max(maxCount, j - i + 1)
        return maxCount


