class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        def getDigits(num):
            res = []
            while num:
                res.append(num % 10)
                num //= 10
            res.reverse()
            return res
        
        def getNum(arr):
            res = 0
            for digit in arr:
                res = res * 10 + digit
            return res
        
        return getDigits(getNum(digits) + 1)
     