
class TimeMap:

    def __init__(self):
        self.sets = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.sets[key].append((timestamp, value))
        

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.sets.keys():
            return ""
        lst = self.sets[key]
        l, r = 0, len(lst) - 1
        res = ""
        while l <= r:
            mid = (l + r) // 2
            if lst[mid][0] > timestamp:
                r = mid - 1
            else:
                res = lst[mid][1]
                l = mid + 1
        return res
        
        
        
