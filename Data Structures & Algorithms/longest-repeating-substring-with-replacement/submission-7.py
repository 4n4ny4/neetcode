class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxLength = 0
        freqMap = {}
        l = 0
        for r in range(len(s)):
            freqMap[s[r]] = freqMap.get(s[r],0) + 1
            maxFreq = max(freqMap.values())
            while ((r - l + 1) - maxFreq) > k:
                freqMap[s[l]] -= 1
                l += 1
            maxLength = max(maxLength, r - l + 1)
        return maxLength
