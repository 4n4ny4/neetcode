class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res, l, maxF = 0, 0, 0
        letters = defaultdict(int)
        for r in range(len(s)):
            letters[s[r]] += 1
            maxF = max(letters.values())
            while k - ((r - l + 1) - maxF) < 0:
                letters[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
        return res



