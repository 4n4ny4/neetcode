class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        def getSum(n):
            res = 0
            for i in range(n+1):
                res += i
            return res

        res = 0
        for n in nums:
            res += n
        return getSum(len(nums)) - res

        

        