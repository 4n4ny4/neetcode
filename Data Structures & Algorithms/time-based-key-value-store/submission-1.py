# store key with value at given timestamp
# get - return the most recent value of key if set was prev 
# called on it and the most recent timestamp for that key is 
# less than or equal to the given timestamp. if no values reutrn ""
class TimeMap:

    def __init__(self):
        self.hashmap = defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.hashmap[key].append((timestamp, value))
        

    def get(self, key: str, timestamp: int) -> str:
        l = self.hashmap[key]
        l.sort()
        L, R = 0, len(l) - 1
# 1 3 5 6
        while L <= R:
            mid = (L + R) // 2
            if l[mid][0] < timestamp:
                L = mid + 1
            if l[mid][0] > timestamp:
                R = mid - 1
            if l[mid][0] == timestamp:
                return l[mid][1]
        if R >= 0:
            return l[R][1]
        else:
            return ""
        
"""
["TimeMap", "set", ["key1", "value1", 10], "get", ["key1", 1], "get", ["key1", 10], "get", ["key1", 11]]
"""     


        
