class Solution:
    def rob(self, nums: List[int]) -> int:
        """
        strat:
        - arr with two numbers 
            - 1st = money collected so far
            - 2nd = money 
        """
        beforeLastRobbed, lastRobbed = 0, 0
        for n in nums:
            temp = max(beforeLastRobbed + n, lastRobbed)
            beforeLastRobbed = lastRobbed
            lastRobbed = temp
        return lastRobbed