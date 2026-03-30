class heap:
    def __init__(self, nums):
        self.nums = nums
    
    def heapify(self, start, end):
        while True:
            if start * 2 + 1 > end:
                break
            child = start * 2 + 1
            largestNode = start
            if self.nums[child] > self.nums[largestNode]:
                largestNode = child
            if child + 1 <= end and self.nums[child + 1] > self.nums[largestNode]:
                largestNode = child + 1
            if largestNode == start:
                break
            else:
                self.nums[start], self.nums[largestNode] = self.nums[largestNode], self.nums[start]
                start = largestNode
            

class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        h = heap(nums)
        for i in range(len(nums) // 2 - 1, -1, -1):
            h.heapify(i, len(nums) - 1)

        for i in range(len(nums) - 1, -1, -1):
            nums[i], nums[0] = nums[0], nums[i]
            h.heapify(0, i-1)
        return nums

        