class StockSpanner:

    def __init__(self):
        self.stack = []
        

    def next(self, price: int) -> int:
        if not self.stack:
            self.stack.append(price)
            return 1
        else:
            copy = self.stack.copy()
            count = 0
            while copy and copy[-1] <= price:
                copy.pop()
                count += 1
        self.stack.append(price)
        return count + 1
        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)