from functools import reduce
class Solution:

    [1, 4, 5, 7, 8]
    [[], [1], [4], [1,4]]
    def subsets(self, nums: List[int]) -> List[List[int]]:
        subsets = reduce(lambda arr, num: arr + [subset + [num] for subset in arr], nums, [[]])
        return subsets




        # subset = []
        # arr = []
        # def subsetHelper(i):
        #     if i == len(nums):
        #         arr.append(subset.copy())
        #         return
        #     else:
        #         subset.append(nums[i])
        #         subsetHelper(i+1)
        #         subset.pop()
        #         subsetHelper(i+1)
        # subsetHelper(0)
        # return arr




                

            
        