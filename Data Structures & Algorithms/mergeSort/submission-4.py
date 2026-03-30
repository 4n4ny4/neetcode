# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
"""
1 4 5 3 2

1 4          5 3 2
1   4      5    3 2

14.       5.    23
            2 3 5
            1 2  3 4 5
"""
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        if len(pairs) <= 1:
            return pairs
        mid = len(pairs) // 2
        l = self.mergeSort(pairs[:mid])
        r = self.mergeSort(pairs[mid:])
        return self.mergeLists(l, r)
        

    def mergeLists(self, l: List[Pair], r:List[Pair]):
        mergedList = []
        i, j = 0,0
        while i < len(l) and j < len(r):
            if l[i].key > r[j].key:
                mergedList.append(r[j])
                j += 1
            else:
                mergedList.append(l[i])
                i += 1
        while i <= len(l) - 1:
            mergedList.append(l[i])
            i += 1
        while j <= len(r) - 1:
            mergedList.append(r[j])
            j += 1
        return mergedList
