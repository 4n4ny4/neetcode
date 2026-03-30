class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        """
        - sliding window of size k 
        - 
        """
        if len(nums) <= 1 or k == 0:
            return False
        l, r = 0, 1
        while r < len(nums):
            while r - l <= k:
                if nums[l] == nums[r]:
                    return True
                r += 1
            l += 1
        return False