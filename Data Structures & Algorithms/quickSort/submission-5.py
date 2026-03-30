# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        self.quickSortHelper(pairs, 0, len(pairs) - 1)
        return pairs

    def quickSortHelper(self, pairs: List[Pair], s:int, e:int):
        if e - s + 1 <= 1:
            return
        left = s
        pivot = pairs[e]
        for ptr in range(s, e):
            if pairs[ptr].key < pivot.key:
                temp = pairs[ptr]
                pairs[ptr] = pairs[left]
                pairs[left] = temp
                left += 1
                

        pairs[e], pairs[left] = pairs[left], pairs[e]
        self.quickSortHelper(pairs, s, left - 1)
        self.quickSortHelper(pairs, left + 1, e)


       
