class Solution:
    def addBinary(self, a: str, b: str) -> str:
        def getNum(n):
            power = 0
            res = 0
            for c in n:
                res = res * 2 + int(c)
            return res
        def getBinary(n):
            res = []
            while n > 0:
                res.append(str(n % 2))
                n //= 2
            return "".join(reversed(res))

        res = getNum(a) + getNum(b)
        if not res:
            return "0"
        return getBinary(res)