class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = [[]]
        for i in range(len(nums)):
            new_res = []
            for p in res:
                for j in range(len(p)+1):
                    p_copy = p.copy()
                    p_copy.insert(j, nums[i])
                    new_res.append(p_copy)
                res = new_res
        return res