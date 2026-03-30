from collections import deque
class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity
        self.queue = deque()

    def get(self, key: int) -> int:
        if key in self.cache:
            self.queue.remove(key)
            self.queue.append(key)
            return self.cache[key]
        else:
            return -1
        
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.queue.remove(key)
            self.queue.append(key)
            self.cache[key] = value
        else:
            if self.capacity <= len(self.cache) and self.queue: 
                toRemove = self.queue.popleft() 
                self.cache.pop(toRemove) 
                self.cache[key] = value
                self.queue.append(key)
            else:
                self.cache[key] = value
                self.queue.append(key)




        
