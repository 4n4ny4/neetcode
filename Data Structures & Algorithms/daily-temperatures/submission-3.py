class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        """
        [6, 3, 5]

        if its lower than or equal to the top of stack, add it to top of stack

        if its higher than top of stack, pop each num off the stack till its empty or is no longer greater than top of stack. then add that num to top of stack
        """
        stack = []
        res = [0 for _ in range(len(temperatures))]
        for i in range(len(temperatures)):
            while stack and temperatures[i] > stack[-1][0]:
                num = stack.pop()
                res[num[1]] = i - num[1]
            stack.append([temperatures[i], i])
        return res
            
