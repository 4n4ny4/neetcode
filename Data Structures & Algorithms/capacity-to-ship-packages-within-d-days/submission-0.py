class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l, r = max(weights), sum(weights)
        while l <= r:
            mid = (l + r) // 2


            time = 1
            cur = 0
            for i in range(len(weights)):
                if cur + weights[i] > mid:
                    time += 1
                    cur = weights[i]
                else:
                    cur += weights[i]
            print(mid, time)
            if time > days:
                l = mid + 1
            else:
                r = mid - 1
        return l
        