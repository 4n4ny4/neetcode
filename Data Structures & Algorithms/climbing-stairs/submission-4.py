class Solution:
    def climbStairs(self, n: int) -> int:
        
        arr = [1,1]
        i = n
        while i > 1:
            temp = arr[0]
            arr[0] += arr[1]
            arr[1] = temp
            i -= 1
        return arr[0]
        
