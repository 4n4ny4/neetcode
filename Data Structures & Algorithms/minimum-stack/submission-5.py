class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = []


    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.minStack:
            if val <= self.minStack[-1]:
                self.minStack.append(min(self.minStack[-1], val))
        else:
            self.minStack.append(val)
        

    def pop(self) -> None:
        print(self.stack)
        print(self.minStack)
        char = self.stack.pop()
        if char == self.minStack[-1]:
            if self.minStack and char == self.minStack[-1]:
                self.minStack.pop()
            return char
    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.minStack[-1]
        
