class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        if len(nums) <= 1:
            return nums
        i, j = 0, 1
        while j < len(nums):
            if nums[j] < nums[i]:
                curr = j
                while nums[curr] < nums[i] and i >= 0:
                    temp = nums[i]
                    nums[i] = nums[curr]
                    nums[curr] = temp
                    i -= 1
                    curr -= 1
            j += 1
            i = j - 1
        return nums
                