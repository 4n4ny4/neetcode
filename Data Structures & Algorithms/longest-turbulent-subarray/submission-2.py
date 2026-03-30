class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        prev, r = "", 0
        l = 0
        maxSub = 1
        while r < len(arr) - 1:
            if arr[r] < arr[r+1] and prev != '<':
                r += 1
                prev = "<"
            elif arr[r] > arr[r+1] and prev != '>':
                r += 1
                prev = ">"
            else:
                maxSub = max(maxSub, r - l + 1)
                if arr[r] == arr[r+1]:
                    r += 1
                l = r
                prev = ""
        maxSub = max(maxSub, r-l + 1)
        return maxSub


