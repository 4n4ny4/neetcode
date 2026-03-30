class Solution:
    def findMin(self, nums: List[int]) -> int:
        # can find min when array at index of first elem that's less than the one before
        L, R = 0, len(nums) - 1
        while L < R:
            mid = (L + R) // 2
            if nums[mid] > nums[R]:
                L = mid + 1
            else:
                R = mid
        return nums[L]