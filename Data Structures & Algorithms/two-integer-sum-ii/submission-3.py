class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        map = {}
        for i in range(len(numbers)):
            if target - numbers[i] in map.keys():
                return [map[target-numbers[i]] + 1, i + 1]
            if numbers[i] not in map:
                map[numbers[i]] = i
            
