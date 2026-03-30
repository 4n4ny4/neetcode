class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefixMultiples = [nums[0]]
        suffixMultiples = [nums[len(nums)-1]]
        for i in range(1, len(nums)):
            prefixMultiples.append(nums[i] * prefixMultiples[i-1])
        for i in range(1, len(nums)):
            suffixMultiples.append(nums[len(nums)-i-1] * suffixMultiples[i-1])
        suffixMultiples.reverse()

        print(suffixMultiples)
        print(prefixMultiples)
        output = []
        for i in range(len(nums)):
            if i - 1 >= 0 and i + 1 < len(nums):
                output.append(prefixMultiples[i-1] * suffixMultiples[i+1])
            elif i - 1 < 0 and i + 1 < len(nums):
                output.append(suffixMultiples[i+1])
            elif i - 1 < 0 and i + 1 >= len(nums):
                output.append(0)
            else:
                output.append(prefixMultiples[i-1])
        return output
            
