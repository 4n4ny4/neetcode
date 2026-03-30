class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        def helper(j, typ):
            count, maxCount = 1, 1
            while j < len(arr) - 1:
                if typ:
                    if arr[j] < arr[j+1]:
                        count += 1
                        typ = not typ
                    else:
                        maxCount = max(count, maxCount)
                        if arr[j] != arr[j+1]:
                            count = 2
                            if arr[j] < arr[j+1]:
                                typ = not typ
                        else:
                            count = 1
                else:
                    if arr[j] > arr[j + 1]:
                        count += 1
                        typ = not typ
                    else:
                        maxCount = max(maxCount, count)
                        if arr[j] != arr[j+1]:
                            count = 2
                            if arr[j] > arr[j+1]:
                                typ = not typ
                                
                        else:
                            count = 1
                j += 1
            maxCount = max(count, maxCount)
            return maxCount
        opt1 = helper(0, True)
        opt2 = helper(0, False)
        return max(opt1, opt2)

