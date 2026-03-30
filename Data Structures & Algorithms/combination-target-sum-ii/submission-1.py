class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []
        def dfs(i, curr, total):
            if i >= len(candidates) or total >= target:
                if total == target:
                    res.append(curr.copy())
                return
            toAdd = candidates[i]
            curr.append(toAdd)
            dfs(i + 1, curr, total + toAdd)
            curr.pop()
            while i < len(candidates) and toAdd == candidates[i]:
                i += 1
            dfs(i, curr, total)
        dfs(0, [], 0)
        return res
            
            