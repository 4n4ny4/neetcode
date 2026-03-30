class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        arr.sort(key=lambda n: abs(n-x))
        print(arr)
        res = arr[:k]
        res.sort()
        return res