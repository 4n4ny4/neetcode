class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        counts = Counter(nums)
        res = []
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
            return res
        return dfs(0, [])
