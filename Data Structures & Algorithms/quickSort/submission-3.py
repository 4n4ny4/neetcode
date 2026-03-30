# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        result = self.quickSortHelper(pairs, 0, len(pairs) - 1)
        return result
    def quickSortHelper(self, pairs:List[Pair], s, e):
        if e - s + 1 <= 1:
            return pairs
        left = s
        pivot = pairs[e].key
        for i in range(s, e):
            if pairs[i].key < pivot:
                temp = pairs[i] 
                pairs[i] = pairs[left]
                pairs[left] = temp
                left += 1
        temp = pairs[e]
        pairs[e] = pairs[left]
        pairs[left] = temp
        self.quickSortHelper(pairs, s, left-1)
        self.quickSortHelper(pairs, left + 1, e)
        return pairs
