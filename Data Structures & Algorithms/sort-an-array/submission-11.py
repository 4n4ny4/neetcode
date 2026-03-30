class Solution:
    def merge(self, nums, start, end, mid):
        i, j = start, mid + 1
        res = [] 
        while i <= mid and j <= end:
            if nums[i] < nums[j]:
                res.append(nums[i])
                i += 1
            else:
                res.append(nums[j])
                j += 1
        while i <= mid:
            res.append(nums[i])
            i += 1
        while j <= end:
            res.append(nums[j])
            j += 1
        nums[start:end+1] = res
        return 

    def mergeSort(self, nums, l, r):
        if r - l + 1 <= 1:
            return nums
        mid = (l + r) >> 1
        self.mergeSort(nums, l, mid)
        self.mergeSort(nums, mid + 1, r)
        self.merge(nums, l, r, mid)

    def sortArray(self, nums: List[int]) -> List[int]:
        self.mergeSort(nums, 0, len(nums)-1)
        return nums
    
        
        
        