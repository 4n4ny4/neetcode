class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        - given:
        - string consisiting of upper case english letters and int k
        - choose up to k chars of string and replace them with any other uppercase char
        - return length of longest substringw which contains only 1 distinct char

        strat:
        - sliding window
        - create hashmap frequency table of chars
        - each time you move R pointer:
            - while length of string - highest freq char > k:
                move the left ptr by 1
                update the frequency chart
        return R - L + 1
        """

        freqTable = {}
        L = 0
        maxLength = 0
        for R in range(len(s)):
            if s[R] not in freqTable:
                freqTable[s[R]] = 1
            else:
                freqTable[s[R]] += 1
            
            highestFreq = max(freqTable.values())
            print(highestFreq)
            while ((R-L+1) - highestFreq) > k:
                freqTable[s[L]] -= 1
                L += 1
            maxLength = max(maxLength, R - L + 1)
        return maxLength

