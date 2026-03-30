class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}
        sol = []
        for i in range(len(nums)):
            if map and (target - nums[i]) in map.keys():
                sol = [map[target - nums[i]], i]
                return sol
            else:
                map[nums[i]] = i
            
