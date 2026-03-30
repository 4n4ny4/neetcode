class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        letters = {}
        L, maxLength = 0, 0
        for R in range(len(s)):
            if s[R] not in letters:
                letters[s[R]] = 0
            letters[s[R]] += 1
            print("Length", R - L + 1)
            while (R - L + 1) - max(letters.values()) > k:
                print(L)
                letters[s[L]] -= 1
                L += 1
            maxLength = max(maxLength, R-L+1)
        return maxLength
            
            
