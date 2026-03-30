class DynamicArray:
    
    def __init__(self, capacity: int):
        self.arr = [0] * capacity
        self.length = 0
        self.capacity = capacity

    def get(self, i: int) -> int:
        if i < self.length and i >= 0:
            return self.arr[i]

    def set(self, i: int, n: int) -> None:
        if i < self.length and i >= 0:
            self.arr[i] = n

    def pushback(self, n: int) -> None:
        if(self.length == self.capacity):
            self.resize()
        self.arr[self.length] = n
        self.length +=1

    def popback(self) -> int:
        lastElem = self.arr[self.length - 1]
        if self.length > 0:
            self.length -=1
        return lastElem

    def resize(self) -> None:
        newArr = [0] * (self.capacity * 2)
        for i in range(self.length):
            newArr[i] = self.arr[i]
        self.arr = newArr
        self.capacity *= 2


    def getSize(self) -> int:
        return self.length
    
    def getCapacity(self) -> int:
        return self.capacity