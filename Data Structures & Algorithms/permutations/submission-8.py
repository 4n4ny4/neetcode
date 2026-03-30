class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        counter = Counter(nums)
        res = []
        def dfs(i, curr):
            if i == len(nums):
                res.append(curr.copy())
                return
            for num in counter:
                if counter[num] > 0:
                    curr.append(num)
                    counter[num] -= 1
                    dfs(i + 1, curr)
                    curr.pop()
                    counter[num] += 1
        dfs(0, [])
        return res