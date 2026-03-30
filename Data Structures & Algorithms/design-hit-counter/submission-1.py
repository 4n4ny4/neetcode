import bisect
class HitCounter:

    def __init__(self):
       self.timestamps = []
       self.hits = [] 
       self.count = 0

    def hit(self, timestamp: int) -> None:
        self.count += 1
        if not self.timestamps or self.timestamps[-1] != timestamp:
            self.timestamps.append(timestamp)
            self.hits.append(self.count)
        else:
            self.hits[-1] = self.count
        
    def getHits(self, timestamp: int) -> int:
        low = timestamp - 300
        high = timestamp
        high = bisect.bisect_right(self.timestamps, high) - 1
        low = bisect.bisect_right(self.timestamps, low) - 1
        print(low, high, self.timestamps, self.hits)
        return self.hits[high] - (self.hits[low] if low >= 0 else 0)


# Your HitCounter object will be instantiated and called as such:
# obj = HitCounter()
# obj.hit(timestamp)
# param_2 = obj.getHits(timestamp)
