class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        permutations = [[]]
        for i in range(len(nums)):
            curperm = []
            for p in permutations:
                for j in range(len(p) + 1):
                    pcopy = p.copy()
                    pcopy.insert(j, nums[i])
                    curperm.append(pcopy)
            permutations = curperm
        return permutations
