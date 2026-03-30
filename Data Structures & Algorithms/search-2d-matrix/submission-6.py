class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        """
        [1, 5, 7]
        """
        l, r = 0, len(matrix) - 1
        while l <= r:
            mid = (l + r) // 2
            if matrix[mid][0] < target:
                l = mid + 1
            elif matrix[mid][0] > target:
                r = mid - 1 
            else:
                return True
        if l > 0:
            l = l - 1
        
        l1, r1 = 1, len(matrix[l]) - 1
        mid1 = (l1 + r1) // 2
        while l1 <= r1:
            mid = (l1 + r1) // 2
            if matrix[l][mid] < target:
                l1 = mid + 1
            elif matrix[l][mid] > target:
                r1= mid - 1
            else:
                return True
        return False

        
