class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l, r = max(weights), sum(weights)
        res = r
        while l <= r:
            maxCapacity = (l + r) // 2
            time = 1
            curr = 0
            for w in weights:
                if curr + w > maxCapacity:
                    time += 1
                    curr = 0
                curr += w
            print(time, maxCapacity)
            
            if time <= days:
                res = min(res, maxCapacity)
                r = maxCapacity - 1
            else:
                l = maxCapacity + 1
        return res

