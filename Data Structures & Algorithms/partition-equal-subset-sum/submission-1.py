class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        """
        - return true if can partition array into subsets of equal sum
        - looking at all combiniations -> DP
        - 2d array with:
            - row = index in subset
            - col = 

                0 1 2 3
            0.  -
            1
            2
            3
        - brute force approach:
            - O(2^n) time compelxity
            - include the number or don't include number and claculate sum
        """
        if sum(nums) % 2:
            return False
        dp = set()
        dp.add(0)
        target = sum(nums) // 2
        for n in nums:
            dpCopy = dp.copy()
            for j in dpCopy:
                dp.add(n+j)
                if target in dp:
                    return True
        return False