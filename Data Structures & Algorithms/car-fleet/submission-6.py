class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        """
        (target - position) // speed 
        but position matters as well; if it reaches the car ahead it can't pass it to reach dest at its og speed

        monotonic decreasing stack solution: 
        - sort the speed array by position low to high
        - we initialize a stack
        - add cars one by one and calculate the time to reach target
        - if time to reach target < top of stack, do nothing
        - while time to reach target > top of stack and stack not empty, 
        pop each one of the stack and then append this car
        - reutrn length of the stack
        """

        arr = sorted(zip(position, speed))
        stack = []
        for pos, speed in arr:
            while stack and (target - pos) / speed >= stack[-1]:
                stack.pop()
            stack.append((target - pos) / speed)
        return len(stack)



        