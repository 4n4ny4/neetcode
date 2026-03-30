class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # permutation = has to be consecutive but diff order
        L, R = 0, 0
        freqMap = {}
        for i in range(len(s1)):
            freqMap[s1[i]] = freqMap.get(s1[i], 0) + 1

        while R < len(s2):
            map = freqMap.copy()
            while R < len(s2) and s2[R] in s1:
                print(map)
                map[s2[R]] -= 1
                if map[s2[R]] < 0:
                    R = L
                    break
                if all(value == 0 for value in map.values()):
                    return True  
                R += 1   
            R += 1
            L += 1
        return False




            
