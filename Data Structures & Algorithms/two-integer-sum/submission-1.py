class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i in range(len(nums)):
            if hashmap and (target - nums[i]) in hashmap.keys():
                return [hashmap[target-nums[i]], i]
            hashmap[nums[i]] = i
        

        