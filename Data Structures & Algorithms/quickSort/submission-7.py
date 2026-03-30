# # Definition for a pair.
# # class Pair:
# #     def __init__(self, key: int, value: str):
# #         self.key = key
# #         self.value = value

class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        """
        given:
        - use right most elem as pivot
        - elems less than pivot should be placed on left and elems greater on right

        strat:
        - pivot = pairs[len(pairs) - 1]
        - l = 0, r = len(pairs) - 1
        - left = l
        - for i in range(r - l):
            if pairs[i] <= pivot:
                left += 1
            else:
                temp = pairs[left]
                pairs[left] = pairs[i]
                pairs[i] = temp
                left += 1
        pairs[left], pairs[r] = pivot, pairs[left]
        quickSortHelper(l, left)
        quickSortHelper(left+1, r)


        """
        
        def quickSortHelper(l, r):
            if r - l + 1 <= 1:
                return 
            left = l
            pivot = pairs[r]
            for i in range(l, r):
                if pairs[i].key < pivot.key:
                    temp = pairs[left]
                    pairs[left] = pairs[i]
                    pairs[i] = temp
                    left += 1
            pairs[left], pairs[r] = pivot, pairs[left]
            quickSortHelper(l, left-1)
            quickSortHelper(left+1, r)


        quickSortHelper(0, len(pairs)-1)
        return pairs





        

