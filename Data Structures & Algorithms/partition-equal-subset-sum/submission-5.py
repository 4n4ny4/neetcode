class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2:
            return False
        target = sum(nums) //2
        visited = set([0])
        for i in range(len(nums) - 1, -1, -1):
            newSet = set()
            for n in visited:
                if n + nums[i] ==  target:
                    return True
                newSet.add(n + nums[i])
                newSet.add(n)
            visited = newSet
        return target in visited
                
