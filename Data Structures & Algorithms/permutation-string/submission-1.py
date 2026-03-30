class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        """
        sliding window:
        construct a freq map of s1
        l, r:
            if s2[r] is not in freqMap, move r by 1 and slide l to r
            if it is in freqMap and val is > 0:
                reduce freqMap val by 1 and continue
            else:
                slide l to r
                rebuild freqp map
                reduce 1 from the value at r
        if freqMap empty return true else return false
        """
        freqMap = {}
        for c in s1:
            freqMap[c] = freqMap.get(c, 0) + 1
        l, r = 0, len(s1) - 1
        while r < len(s2):
            windowFreq = {}
            for c in s2[l:r + 1]:
                windowFreq[c] = windowFreq.get(c,0) + 1
            if windowFreq != freqMap:
                windowFreq.clear()
                r += 1
                l += 1
            if windowFreq == freqMap:
                return True
        return False

            

