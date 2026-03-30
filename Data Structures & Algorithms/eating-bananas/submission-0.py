import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        """
            array of number of bananas
            h = total hours to eat all bananas in earray
            k = bananas/hour eating rate
            number of bananas eaten = each num in array - k
            if each num in array < k:
                    number of bananas eaten. = each num in array
            maxEatingRate = max(piles)       
        """
        L = 1
        R = max(piles)
        res = R
        if len(piles) == 0:
            return 0
        while L <= R:
            mid = (L + R) // 2
            if self.calculateHours(piles, mid) > h:
                L = mid + 1
            elif self.calculateHours(piles, mid) < h:
                res = mid
                R = mid - 1
            else:
                return mid
        return res

    def calculateHours(self, piles: List[int], k: int) -> int:
        hoursToEat = 0
        for i in range(len(piles)):
            hoursToEat += int(math.ceil(piles[i] / k))
        return hoursToEat
            
        
        