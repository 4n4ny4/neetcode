class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        L, R = 0, len(numbers) - 1
        while L < R:
            if numbers[L] + numbers[R] < target:
                L += 1
                print("left", numbers[L])
            if numbers[L] + numbers[R] > target:
                R -= 1
                print("right", numbers[R])
            if numbers[L] + numbers[R] == target:
                return [L+1, R+1]