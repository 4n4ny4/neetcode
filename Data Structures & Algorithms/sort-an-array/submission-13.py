class Solution:
    def heapSort(self, nums, j, end):
        largestNode = j
        if 2 * j + 2 <= end:
            if nums[2*j + 2] > nums[largestNode]:
                largestNode = 2*j + 2
        if 2 * j + 1 <= end and nums[2*j + 1] > nums[largestNode]:
            largestNode = 2*j + 1
        if largestNode == j:
            return
        else:
            nums[largestNode], nums[j] = nums[j], nums[largestNode]
        self.heapSort(nums, largestNode, end)

    def sortArray(self, nums: List[int]) -> List[int]:
        # heapify
        for i in range(len(nums) //2 - 1, -1, -1):
            self.heapSort(nums, i, len(nums) - 1)
        for i in range(len(nums) - 1, -1, -1):
            nums[0], nums[i] = nums[i], nums[0]
            self.heapSort(nums, 0, i - 1) # need to shrink heap to avoid heapifying the sorted portion
        return nums
        