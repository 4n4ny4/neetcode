class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res = []
        def dfs(curr, i):
            if len(curr) == k or i == n+1:
                if len(curr) == k:
                    res.append(curr.copy())
                return
            curr.append(i)
            dfs(curr, i + 1)
            curr.pop()
            dfs(curr, i + 1)
        dfs([], 1)
        return res