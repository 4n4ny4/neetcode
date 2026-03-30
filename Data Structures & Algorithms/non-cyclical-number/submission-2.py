class Solution:
    def isHappy(self, n: int) -> bool:
        def getNum(num):
            res = 0
            while num != 0:
                res += (num % 10) ** 2
                num //= 10
            return res
        slow, fast = n, getNum(n)
        while slow != fast:
            fast = getNum(getNum(fast))
            slow = getNum(slow)
        return slow == fast == 1