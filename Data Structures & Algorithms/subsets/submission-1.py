class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        return self.subsetHelper(nums, [[]])

    def subsetHelper(self, nums: List[int], appendedList: List[int]):
        if len(nums) == 0:
            return appendedList
        else:
            num = nums[-1]
            for prevList in appendedList:
                toBeAdded = [prevList + [num] for prevList in appendedList]
            return self.subsetHelper(nums[:-1], appendedList + toBeAdded)

        