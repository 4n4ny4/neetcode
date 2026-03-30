class MyStack:
    def __init__(self):
        """
        [1,2,5,3]
        [3,5,2,1]
        """
        self.q1 = deque()
        self.queue = deque()
        self.size = 0

    def push(self, x: int) -> None:
        while self.q1:
            self.q1.popleft()
        for i in range(self.size - 1, -1, -1):
            self.q1.append(self.queue[i])
        self.q1.append(x)
        print(self.q1)


        while self.queue:
            self.queue.popleft()
        self.size += 1
        for i in range(self.size - 1, -1, -1):
            self.queue.append(self.q1[i])
        
        

    def pop(self) -> int:
        self.size -= 1
        return self.queue.popleft()
        
        

    def top(self) -> int:
        return self.queue[0]
        

    def empty(self) -> bool:
        return self.size == 0


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()