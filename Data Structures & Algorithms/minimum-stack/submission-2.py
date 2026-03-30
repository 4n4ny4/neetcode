class MinStack:

    def __init__(self):
        self.stack = []
        self.min = float('inf')

    def push(self, val: int) -> None:
        if self.stack:
            minVal = min(self.stack[len(self.stack) - 1][1], val)
        else:
            minVal = val
        self.stack.append([val, minVal])

    def pop(self) -> None:
        if self.stack:
            self.stack.pop()
        

    def top(self) -> int:
        if self.stack:
            return self.stack[len(self.stack) -1][0]

    def getMin(self) -> int:
        if self.stack:
            return self.stack[len(self.stack) -1][1]
        
