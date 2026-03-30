class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        counts = Counter(nums)
        res, curr = [], []
        def dfs():
            if len(curr) == len(nums):
                res.append(curr.copy())
            for num in counts:
                if counts[num] > 0:
                    curr.append(num)
                    counts[num] -= 1
                    dfs()
                    curr.pop()
                    counts[num] += 1

        dfs()
        return res
                
