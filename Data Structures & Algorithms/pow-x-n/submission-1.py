class Solution:
    def myPow(self, x: float, n: int) -> float:
        """
        
        """
        res = 1
        exp = n * -1 if n < 0 else n
        turns = exp// 2
        for i in range(turns):
            res *= (x * x)

        if n % 2:
            res = res * x
        
        return 1/res if n < 0 else res