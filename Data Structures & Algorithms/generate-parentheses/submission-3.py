class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        """
        generate all combinations
        perform valid parantheses check

        things we missed:
            - base case should be when openCount == n and closedCount == n (don't introduce total)
                
            - the criteria for openCount should be < n not <= closedCount because 
            we can add as many open brackets till we hit the base case
        """
        result = []
        def parantheses(total, res, openCount, closedCount):
            if openCount == n and closedCount == n:
                result.append("".join(res))
                return
            if openCount < n:
                res.append('(')
                parantheses(total - 1, res, openCount + 1, closedCount)
                res.pop()
            if closedCount < openCount:
                res.append(')')
                parantheses(total - 1, res, openCount, closedCount + 1)
                res.pop()

        parantheses(n * 2, [], 0, 0)
        return result

            