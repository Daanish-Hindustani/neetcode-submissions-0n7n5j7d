class Twitter:

    def __init__(self):
        self.time = 0
        self.tweets = defaultdict(list)
        self.followers = defaultdict(set)        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append([self.time, tweetId])
        self.time -= 1

    def getNewsFeed(self, userId: int) -> List[int]:

        res = []
        heap = []

        self.followers[userId].add(userId)

        for follow in self.followers[userId]:
            if self.tweets[follow]:
                length = len(self.tweets[follow]) - 1
                cnt, uId = self.tweets[follow][length]

                heapq.heappush(heap, [cnt, uId, follow, length - 1])
        
        while heap and len(res) < 10:
            cnt, uId, follow, length = heapq.heappop(heap)
            res.append(uId)

            if length >= 0:
                cnt, uId = self.tweets[follow][length]
                heapq.heappush(heap, [cnt, uId, follow, length - 1])
        
        return res
        

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followers[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followers[followerId]:
            self.followers[followerId].remove(followeeId)

        
