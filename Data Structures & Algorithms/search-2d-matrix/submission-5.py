class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #binary search on the first elems of every row to find target row
        row = self.findRow(matrix, target)
        l = matrix[row]
        print(row)
        L, R = 0, len(l) - 1
        while L <= R:
            mid = (L + R) // 2
            if l[mid] > target:
                R = mid - 1
            elif l[mid] < target:
                L = mid + 1
            else:
                return True
        return False
                
        #binary search on elems in that row to find elem of interest
    def findRow(self, matrix:List[List[int]], target:int) -> int:
        L, R = 0, len(matrix) - 1
        prevIndex = (L + R) // 2
        while L <= R:
            mid = (L + R) // 2
            if matrix[mid][0] > target:
                if matrix[prevIndex][0] < target:
                    print(prevIndex)
                    return prevIndex
                else:
                    prevIndex = mid
                    R = mid - 1
            elif matrix[mid][0] < target:
                prevIndex = mid
                print(prevIndex)
                L = mid + 1
            else:
                return mid
        if matrix[len(matrix) - 1][0] < target:
            return len(matrix) - 1
        else:
            return 0
