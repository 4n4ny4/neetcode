class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        x = init
        for i in range(iterations):
            derivative = 2 * x
            x = x - derivative * learning_rate
        return round(x, 5)