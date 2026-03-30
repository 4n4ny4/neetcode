class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        """
        [10, 2, -5]
        """
        stack = []
        for ast in asteroids:
            while stack and (ast < 0 and stack[len(stack) - 1] > 0):
                curr = stack[len(stack) - 1]
                if abs(curr) < abs(ast):
                    stack.pop()
                    continue
                elif abs(curr) == abs(ast):
                    stack.pop()
                    break
                else:
                    break
            else:
                stack.append(ast)
        return stack



        