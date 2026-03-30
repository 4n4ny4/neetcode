class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        curr = init
        for i in range(iterations):
            curr = curr - learning_rate * 2 * curr
        return round(curr,5)
