class Twitter:

    def __init__(self):
        self.followers = defaultdict(set) # list of ppl userId follows
        self.tweets = defaultdict(list)
        self.time = 1

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.time *-1, tweetId, userId))
        self.followers[userId].add(userId)
        self.time += 1
        

    def getNewsFeed(self, userId: int) -> List[int]:
        heap = []
        for user in self.followers[userId]:
            heap.extend(self.tweets[user][-10:])
        heapq.heapify(heap)
        i = 0
        res = []
        while heap and i < 10:
            res.append(heapq.heappop(heap)[1])
            i += 1
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followers[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.followers[followerId].discard(followeeId)
        
