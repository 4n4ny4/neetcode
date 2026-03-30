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
            mergedArray = []
            m = len(pairs) // 2
            left = self.mergeSort(pairs[:m])
            right = self.mergeSort(pairs[m:])
            return self.merge(left, right)
    def merge(self, left: List[Pair], right:List[Pair]):
        mergedArray = []
        i, j = 0,0
        while i < len(left) and j < len(right):
            if left[i].key <= right[j].key:
                mergedArray.append(left[i])
                i += 1
            else:
                mergedArray.append(right[j])
                j+=1
        while i < len(left):
            mergedArray.append(left[i])
            i += 1
        while j < len(right):
            mergedArray.append(right[j])
            j += 1
        return mergedArray
