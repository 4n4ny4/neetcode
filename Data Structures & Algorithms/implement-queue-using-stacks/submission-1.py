class MyQueue:

    def __init__(self):
        """
        s1 = [1,2,3]
        s2 = [3, 2]
        s1 = [2, 3]

        """
        self.s1 = []
        self.s2 = []
        self.size = 0
        

    def push(self, x: int) -> None:
        self.s1.append(x)
        self.size += 1
        

    def pop(self) -> int:
        for _ in range(self.size):
            char = self.s1.pop()
            self.s2.append(char)

        popped = self.s2.pop()
        self.size -= 1

        for _ in range(self.size):
            self.s1.append(self.s2.pop())
        
        return popped

        

    def peek(self) -> int:
        return self.s1[0]
        

    def empty(self) -> bool:
        return self.size == 0
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()