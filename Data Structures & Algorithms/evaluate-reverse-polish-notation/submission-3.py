class Solution:
    def calculateResult(self, f, s, op):
        if op == '+':
            return f + s
        if op == '-':
            return f - s
        if op == '*':
            return f * s
        else:
            return int(f/s)
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for n in tokens:
            print(stack)
            if n not in {"+", "-", "*", "/"}:
                stack.append(n)
            else:
                secondNum = stack.pop()
                firstNum = stack.pop()
                result = self.calculateResult(int(firstNum), int(secondNum), n)
                stack.append(result)
        res = stack.pop()
        return int(res)


    

