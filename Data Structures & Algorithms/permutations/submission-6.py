class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        counts = Counter(nums)
        def dfs(i, curr):
            if i == len(nums):
                res.append(curr.copy())
                return
            for n in counts:
                if counts[n] > 0:
                    curr.append(n)
                    counts[n] -= 1
                    dfs(i + 1, curr)
                    counts[n] += 1
                    curr.pop()
        dfs(0, [])
        return res
            
