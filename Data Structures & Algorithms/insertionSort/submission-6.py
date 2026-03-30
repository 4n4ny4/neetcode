# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        if not pairs:
            return pairs
        if len(pairs) == 1:
            return [pairs]
        lst = []
        j = 1
        lst.append(pairs.copy())
        for i in range(0, len(pairs) - 1):
            j = i + 1
            while i >= 0 and pairs[j].key < pairs[i].key:
                temp = pairs[i]
                pairs[i] = pairs[j]
                pairs[j] = temp
                j -= 1
                i -= 1
            lst.append(pairs.copy())
        return lst
        
            
                    







