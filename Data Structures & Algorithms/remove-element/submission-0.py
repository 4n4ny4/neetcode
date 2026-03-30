class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        nextChar = 0
        for i in range(len(nums)):
            if val == nums[i]:
                if nextChar > i:
                    nextChar = i
                    continue
            else:
                nums[nextChar] = nums[i]
                nextChar +=1
            print(nums)
        return nextChar
            
