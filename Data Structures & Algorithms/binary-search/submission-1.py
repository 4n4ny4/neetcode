class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def searchHelper(nums, target, left, right):
            if left > right:
                return -1
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] > target:
                return searchHelper(nums, target, left, mid-1)
            if nums[mid] < target:
                return searchHelper(nums, target, mid+1, right)
            return -1
        return searchHelper(nums, target, 0, len(nums) -1)