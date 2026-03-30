class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        res = []
        rounds = len(nums)
        for i in range(rounds):
            toInsert = min(nums)
            nums.remove(toInsert)
            res.append(toInsert)
        return res