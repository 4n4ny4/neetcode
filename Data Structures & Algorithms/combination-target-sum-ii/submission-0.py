class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        comb = []
        combinations = []
        def dfs(i, total):
            candidates.sort()
            if total == target:
                combinations.append(comb.copy())
                return
            if i >= len(candidates) or total > target:
                return
            # choose the elem
            comb.append(candidates[i])
            dfs(i+1, total + candidates[i])
            # skip the elem
            comb.pop()
            while i + 1 < len(candidates) and candidates[i] == candidates[i+1]:
                i += 1
            dfs(i+1, total)
        dfs(0, 0)
        return combinations
        