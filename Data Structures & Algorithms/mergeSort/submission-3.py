# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        if len(pairs) <= 1:
            return pairs
        else:
            s = 0
            e = len(pairs)
            m = (s + e) // 2
            l = self.mergeSort(pairs[:m])
            r = self.mergeSort(pairs[m:])
            return self.merge(l, r)

    def merge(self, left: List[Pair], right:List[Pair]):
        i, j = 0, 0
        newList = []
        while i < len(left) and j < len(right):
                if left[i].key <= right[j].key:
                    newList.append(left[i])
                    i += 1
                else:
                    newList.append(right[j])
                    j += 1
        while i < len(left):
            newList.append(left[i])
            i += 1
        while j < len(right):
            newList.append(right[j])
            j += 1
        return newList


