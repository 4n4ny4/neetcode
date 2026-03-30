class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        """
        ( ) ( ) ( )


        """
        stack = []
        res = []
        def backtrack(leftCount, rightCount):
            if leftCount == rightCount == n:
                res.append("".join(stack))
                return
            if leftCount < n:
                stack.append('(')
                backtrack(leftCount + 1, rightCount)
                stack.pop()
            if rightCount < n and rightCount < leftCount:
                stack.append(')')
                backtrack(leftCount, rightCount + 1)
                stack.pop()
        backtrack(0, 0)
        return res






             


