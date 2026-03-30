class Solution:
    # quicksort
    # heap sort
    # insertion sort

    def quickSort(self, nums, l, r):
        if l >= r:
            return 
        mid = (l + r) >> 1
        if nums[l] > nums[r]:
            nums[l], nums[r] = nums[r], nums[l]
        if nums[mid] > nums[r]:
            nums[mid], nums[r] = nums[r], nums[mid]
        if nums[mid] < nums[l]:
            nums[l], nums[mid] = nums[mid], nums[l]
        
        nums[mid], nums[r] = nums[r], nums[mid]
        pivot = nums[r]
        toreplace = l
        i = l
        while i < r:
            if nums[i] < pivot:
                nums[toreplace], nums[i] = nums[i], nums[toreplace]
                toreplace += 1
            i += 1
        
        nums[toreplace], nums[r] = nums[r], nums[toreplace]

        self.quickSort(nums, l, toreplace - 1)
        self.quickSort(nums, toreplace + 1, r)


    def sortArray(self, nums: List[int]) -> List[int]:
        # ordering the array for quicksort
        self.quickSort(nums, 0, len(nums) - 1)
        return nums
        
        

        