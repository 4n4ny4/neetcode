class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        - window = valid string wiht at most k replacements
        ABBBBBB
        """
        orgk = k
        l, r = 0, 0
        maxL = 0
        freqMap = defaultdict(int)
        maxFreq = 0
        for r in range(len(s)):
            freqMap[s[r]] += 1
            maxFreq = max(maxFreq, freqMap[s[r]])
            while (r - l + 1) - (maxFreq) > k:
                freqMap[s[l]] -= 1
                l += 1
            maxL = max(maxL, r - l + 1)

        return maxL
