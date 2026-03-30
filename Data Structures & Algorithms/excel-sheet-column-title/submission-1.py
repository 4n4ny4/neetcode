class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        """
        - divide num by 26 if greater than 26
        - use the quotient each time 
        - take remainder as new num and divide that
        - if its less than 26 return that num
        """
        num = columnNumber
        res = ""
        while num > 26:
            toAdd = num % 26
            res += chr(toAdd + ord('A') - 1)
            num = num // 26
        if num != 0:
            return (res +  chr(num + ord('A') - 1))[::-1]
        else:
            return res[::-1]
        
