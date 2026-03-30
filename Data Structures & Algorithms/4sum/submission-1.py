class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        """
        nest three sum in another for loop with index i tracking the fourth num

        -1 -1 0 2 3 4 4 5
        """
        res = []
        nums.sort()
        for i in range(len(nums)):
            first = True
            if i > 0 and nums[i] == nums[i-1]:
                continue
            for j in range(i+1, len(nums)):
                if not first and nums[j] == nums[j-1]:
                    continue
                first = False
                val = target - (nums[i] + nums[j])
                l, r = j + 1, len(nums) - 1
                while l < r:
                    if nums[l] + nums[r] < val:
                        l += 1
                    elif nums[l] + nums[r] > val:
                        r-= 1
                    else:
                        print(i, j, l, r)
                        res.append([nums[i], nums[j], nums[l], nums[r]])
                        l += 1
                        while l < r and nums[l] == nums[l-1]:
                            l += 1
        return res
                        

                