class Solution:
    def intervalIntersection(self, firstList: List[List[int]], secondList: List[List[int]]) -> List[List[int]]:
        if not secondList or not firstList:
            return []
        i, j = 0, 0
        res = []
        while i < len(firstList) and j < len(secondList):
            f1, s1 = firstList[i]
            f2, s2 = secondList[j]
            if min(s1, s2) >= max(f1, f2):
                res.append([max(f1, f2), min(s1, s2)])
            if s1 < s2:
                i += 1
            else:
                j += 1
        return res
        
        