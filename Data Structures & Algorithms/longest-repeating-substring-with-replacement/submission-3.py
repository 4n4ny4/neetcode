class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        sliding window: everything in it should maintain a consistent state
        in sliding window. if inconsistent, we slide the l pointer
         l: contains letter that you're trying to maintain
         r: iterate through the entire string
        """
        maxLength = 0
        l = 0
        freqMap = defaultdict(int)
        for r in range(len(s)):
            freqMap[s[r]] += 1
            while ((r - l + 1) - max(freqMap.values())) > k:
                freqMap[s[l]] -= 1
                l += 1
            maxLength = max(maxLength, r - l + 1)
        return maxLength
