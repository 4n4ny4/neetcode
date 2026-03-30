class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        """
        - easy way: store frequencies in hashmap and iterate
        through hashmap to find key with val > len(nums) // 2
        """
        count = 0
        maxNum = 0
        for n in nums:
            if count == 0:
                maxNum = n
            count += (1 if n == maxNum else -1)
        return maxNum
       