from functools import reduce
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        return reduce(lambda subset, toBeAdded: subset + [arr + [toBeAdded] for arr in subset], nums, [[]])