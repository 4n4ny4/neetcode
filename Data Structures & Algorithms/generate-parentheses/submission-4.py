class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        def par(res, openCount, closedCount):
            if openCount == n and closedCount == n:
                return result.append("".join(res))
            if openCount < n:
                res.append('(')
                par(res, openCount + 1, closedCount)
                res.pop()
            if closedCount < openCount:
                res.append(')')
                par(res, openCount, closedCount + 1)
                res.pop()
        par([], 0, 0)
        return result
        