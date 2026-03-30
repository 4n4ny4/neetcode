# # Definition for a pair.
# # class Pair:
# #     def __init__(self, key: int, value: str):
# #         self.key = key
# #         self.value = value

class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        """
        given: 
        - list of pairs
        - sort from low to high
        - right most elem = pivot
        - elems greater or equal should be placed to right of pivot

        ideas:
        - helper function
        - quickSortHelper(l, r)
        - left = l
        - pivot = pairs[r]
        - for loop i ranging from 0 to r:
            - if num is less than pivot, exchange pairs[i] and pairs[left]
            then incrememt left
        - exchange pivot with position where left it
        - recursion on partition
        """
        def quickSortHelper(l, r):
            if (r - l + 1) <= 1:
                return pairs
            left = l
            pivot = pairs[r]
            for i in range(l, r):
                if pairs[i].key < pivot.key:
                    pairs[i], pairs[left] = pairs[left], pairs[i]
                    left += 1
            pairs[r], pairs[left] = pairs[left], pivot
            quickSortHelper(l, left-1)
            quickSortHelper(left + 1, r)
        quickSortHelper(0, len(pairs) - 1)
        return pairs






        

