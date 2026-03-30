class Solution:
    def isHappy(self, n: int) -> bool:
        def getNewNum(num):
            res = 0
            while num != 0:
                res += (num % 10) ** 2
                num //= 10
            return res
        

        visited = set()
        while n != 1:
            n = getNewNum(n)
            if n in visited:
                return False
            visited.add(n)
        return True