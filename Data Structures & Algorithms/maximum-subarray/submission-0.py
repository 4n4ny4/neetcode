class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        """
        goal: find the subarray with largest sum and return sum
        strat: kadane's algo
        - set maxSum to be first num and curSum = 0
        - iterate through each num and check if curSum is less than 0
            -if it is, reset it to 0
        - add n to curSum adn compare with maxSum
            - set maxSum to the max between these two
        - return maxSum
        """
        maxSum = nums[0]
        curSum = 0
        for n in nums:
            curSum = max(0, curSum)
            curSum += n
            maxSum = max(curSum, maxSum)
        return maxSum
