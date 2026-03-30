class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for j in range(len(nums) - 2):
            if j > 0 and nums[j] == nums[j-1]:
                continue
            target = -nums[j]
            l, r = j + 1, len(nums) - 1
            print(target)
            while l < r:
                if nums[l] + nums[r] > target:
                    r -= 1
                elif nums[l] + nums[r] < target:
                    l += 1
                else:
                    res.append([nums[j], nums[l], nums[r]])
                    l,r = l + 1, r-1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
                    while r > l and nums[r] == nums[r+1]:
                        r -= 1
        return res
                    
