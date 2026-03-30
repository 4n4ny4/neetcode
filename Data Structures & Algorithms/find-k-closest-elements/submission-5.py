class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        l, r = 0, len(arr) - k
        while l != r:
            leftBound = (l + r) // 2
            if abs(arr[leftBound] - x) > abs(arr[leftBound + k] - x):
                l = leftBound + 1
            else:
                r = leftBound
        return arr[l:l + k]
