class Node:
    def __init__(self, val, next=None, prev=None):
        self.val = val
        self.next = next
        self.prev = prev
class Deque:
    
    def __init__(self):
        self.left = Node(0)
        self.right = Node(0)
        self.left.next = self.right
        self.right.prev = self.left

    def isEmpty(self) -> bool:
        return self.left.next == self.right and self.right.prev == self.left

    def append(self, value: int) -> None:
        node = Node(value)
        last_node = self.right.prev
        last_node.next = node
        node.prev = last_node
        node.next = self.right
        self.right.prev = node

    def appendleft(self, value: int) -> None:
        node = Node(value)
        first_node = self.left.next
        first_node.prev = node
        node.prev = self.left
        node.next = first_node
        self.left.next = node


    def pop(self) -> int:
        if self.isEmpty():
            return -1
        else:
            popped = self.right.prev
            val = popped.val
            self.right.prev = popped.prev
            popped.prev.next = self.right
            return val
    


    def popleft(self) -> int:
        if self.isEmpty():
            return -1
        else:
            popped = self.left.next
            val = popped.val
            self.left.next = popped.next
            popped.next.prev = self.left
            return val
    
        
