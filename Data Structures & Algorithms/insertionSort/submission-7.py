# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        """
        spec:
        - insertion sort on key-value pairs
        - goal: retun a list of lists showing array state after each insertion
        - stable!!: maintain relative order if same value

        strat:
        - if len of pairs is 1 return that elem
        reusult = []
        else:
            for i in range elems from 1 to array len - 1:
                j = i - 1
                while pairs[j] > pairs[i] and j >= 0:
                    temp = pairs[j]
                    pairs[j] = pairs[i]
                    pairs[i] = temp
                    j-= 1
                    i -= 1
                result.append(pairs.copy())
        """
        if not pairs:
            return []
        if len (pairs) == 1:
            return [pairs]
        result = []
        result.append(pairs.copy())
        for i in range (1, len(pairs)):
            j = i - 1
            while j >= 0 and pairs[j].key > pairs[i].key:
                temp = pairs[j]
                pairs[j] = pairs[i]
                pairs[i] = temp
                j-= 1
                i -= 1
            result.append(pairs.copy())
        return result
            
                    







