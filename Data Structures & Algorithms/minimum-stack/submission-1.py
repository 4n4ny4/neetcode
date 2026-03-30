import math
class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = []

    def push(self, val: int) -> None:
        if (self.minStack and val < self.minStack[-1]):
            self.minStack.append(val)
            self.stack.append(val)
        elif len(self.minStack) == 0:
            self.minStack.append(val)
            self.stack.append(val)
        else:
            self.minStack.append(self.minStack[-1])
            self.stack.append(val)

    def pop(self) -> None:
        if self.stack:
            self.stack.pop()
        if self.minStack:
            self.minStack.pop()

    def top(self) -> int:
        if self.stack:
            return self.stack[-1]

    def getMin(self) -> int:
        return self.minStack[-1]


