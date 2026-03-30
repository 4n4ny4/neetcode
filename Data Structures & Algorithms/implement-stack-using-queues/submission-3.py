class MyStack:
    def __init__(self):
        """
        [1,2,5,3]
        [3,5,2,1]
        """
        self.queue = deque()
        self.size = 0

    def push(self, x: int) -> None:
        self.queue.append(x)
        self.size += 1
        

    def pop(self) -> int:
        char = ''
        for i in range(self.size - 1):
            char = self.queue.popleft()
            self.queue.append(char)
        self.size -= 1
        return self.queue.popleft()
        
        

    def top(self) -> int:
        return self.queue[self.size - 1]
        

    def empty(self) -> bool:
        return self.size == 0


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()