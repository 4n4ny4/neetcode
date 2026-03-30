class Solution:
    def isHappy(self, n: int) -> bool:
        
        visited = set()
        def helper(n):
            sum = 0
            for i in range(len(str(n)) - 1, -1, -1):
                digit = n // (10** (i))
                n %= (10 **i)
                print(digit, n)
                sum += digit ** 2
            return sum
        
        while helper(n) != 1:
            n = helper(n)
            if n in visited:
                return False
            visited.add(n)
        return True
            



