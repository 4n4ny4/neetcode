class Solution:
    """
    learnings:
    - keep the window containing those that satisfy reqs
    - slide l if reqs fail
    - general strat: find highest freq in each window and check that
    length of window - maxF < k
    - don't have to ensure maxF is accurate in the loop unless we add
    to freq of chars in letters bc that would actually result in 
    res increasing (optimal sol)
    - keep freq map of each char in the window
    """
    def characterReplacement(self, s: str, k: int) -> int:
        charSet = set(s)
        res = 0
        for c in charSet:
            l, maxF = 0, 0
            for r in range(len(s)):
                if s[r] == c:
                    maxF += 1
                while (r - l + 1) - maxF > k:
                    if s[l] == c:
                        maxF -= 1
                    l += 1
                res = max(res, r - l + 1)
        return res



