class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
        """
        """
        min1, min2 = float('inf'), float('inf')
        for n in prices:
            if n < min1:
                min2 = min(min1, min2)
                min1 = n
            elif n < min2:
                min2 = n
        
        return money - (min1 + min2) if money - (min1 + min2) >= 0 else money