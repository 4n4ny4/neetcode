from functools import reduce
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        return reduce(lambda listSoFar, num: listSoFar + [[num] + prevLists for prevLists in listSoFar], nums, [[]])