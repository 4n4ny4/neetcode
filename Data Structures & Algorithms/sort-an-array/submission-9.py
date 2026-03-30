class Solution:
    def partition(self, nums, left, right):
        # pick pivot that is middle in value of 3
        mid = (left + right) >> 1
        nums[mid], nums[left+1] = nums[left+1], nums[mid]

        if nums[left] > nums[right]:
            nums[left], nums[right] = nums[right], nums[left]
        if nums[left + 1] > nums[right]:
            nums[left + 1], nums[right] = nums[right], nums[left + 1]
        if nums[left] > nums[left + 1]:
            nums[left + 1], nums[left] = nums[left], nums[left + 1]
        
        pivot = nums[left + 1]

        # partition on chosen pivot
        i, j = left + 1, right
        while True:
            while True:
                i += 1
                if nums[i] >= pivot:
                    break
            while True:
                j -= 1
                if nums[j] <= pivot:
                    break
            if i >= j:
                break
            nums[i], nums[j] = nums[j], nums[i]
        
        # put the pivot in correct place
        nums[j], nums[left + 1] = nums[left + 1], nums[j]
        return j
    
    def quickSort(self, nums, left, right):
        if right <= left + 1:
            if right == left + 1 and nums[right] < nums[left]:
                nums[right], nums[left] = nums[left], nums[right]
            return nums
        pivot = self.partition(nums, left, right)
        self.quickSort(nums, left, pivot - 1)
        self.quickSort(nums, pivot + 1, right)
        return nums

    def sortArray(self, nums: List[int]) -> List[int]:
        return self.quickSort(nums, 0, len(nums) - 1)
        