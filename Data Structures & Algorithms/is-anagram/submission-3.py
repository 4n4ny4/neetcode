class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freqMap = {}
        for char in s:
            if char not in freqMap:
                freqMap[char] = 0
            freqMap[char] += 1
        freqMap2 = {}
        for char in t:
            if char not in freqMap2:
                freqMap2[char] = 0
            freqMap2[char] += 1
        for char in freqMap:
            if char not in freqMap2:
                return False
            if freqMap2[char] != freqMap[char]:
                return False

        return len(freqMap2) == len(freqMap)
       