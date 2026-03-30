# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value

import copy 

class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        history = []
        history.append(copy.deepcopy(pairs))
       
        if len(pairs) == 0:
            return []
        elif len(pairs) == 1:
            return history
        else:
            j = 1
            i = 0
            while j != len(pairs):
                if pairs[j].key > pairs[i].key:
                    j += 1
                    i = j-1
                    history.append(copy.deepcopy(pairs))
                   
                    
                else:
                    #swap
                    while j > 0 and pairs[j].key < pairs[j-1].key:
                        temp = pairs[j-1]
                        pairs[j-1] = pairs[j]
                        pairs[j] = temp
                        j -= 1
                    history.append(copy.deepcopy(pairs))  
                    i += 1
                    j = i + 1

            return history

