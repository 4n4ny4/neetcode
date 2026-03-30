import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def bs(l, r):
            while l <= r:
                k = (l + r) // 2
                total_time = 0
                for p in piles:
                    total_time += math.ceil(p/k)
                if total_time > h:
                    l = k+1
                else:
                    r = k - 1
            return l
        
        return bs(1, sum(piles))

