class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        """
        [1, 1, 8, 3, 9, 0]

        """
        stack = []
        res = [0] * len(temperatures)
        i = 0
        while i < len(temperatures):
            print(stack)
            while stack and temperatures[i] > stack[len(stack) - 1][0]:
                num, pos = stack.pop()
                res[pos] = i - pos
            stack.append([temperatures[i], i])
            i += 1
        return res


