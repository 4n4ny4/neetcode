class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res, perm = [], []
        counts = Counter(nums)
        def dfs():
            if len(perm) == len(nums):
                res.append(perm.copy())
                return
            for n in counts:
                if counts[n] > 0:
                    perm.append(n)
                    counts[n] -= 1
                    dfs()
                    perm.pop()
                    counts[n] += 1
        dfs()
        return res
            
