class Twitter:
    def __init__(self):
        self.tweet_no = 0
        self.user_to_tweet = defaultdict(list)
        self.follower_to_followee = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweet_no += 1
        self.user_to_tweet[userId].append((self.tweet_no, tweetId))
        while len(self.user_to_tweet[userId]) > 10:
            self.user_to_tweet[userId].pop(0)

    def getNewsFeed(self, userId: int) -> List[int]:
        heap1, heap2 = [], []
        res = []
        self.follower_to_followee[userId].add(userId)
        for followeeId in self.follower_to_followee[userId]:
            if followeeId in self.user_to_tweet:
                last_idx = len(self.user_to_tweet[followeeId]) - 1
                heapq.heappush(
                    heap2,
                    (
                        self.user_to_tweet[followeeId][last_idx][0],
                        self.user_to_tweet[followeeId][last_idx][1],
                        last_idx,
                        followeeId,
                    ),
                )
                while len(heap2) > 10:
                    heapq.heappop(heap2)
        while heap2:
            tweet_no, tweetId, last_idx, posted_by = heapq.heappop(heap2)
            heapq.heappush(heap1, (-tweet_no, tweetId, last_idx, posted_by))
        while heap1 and len(res) < 10:
            tweet_no, tweetId, last_idx, posted_by = heapq.heappop(heap1)
            res.append(tweetId)
            if last_idx > 0:
                heapq.heappush(
                    heap1,
                    (
                        -self.user_to_tweet[posted_by][last_idx - 1][0],
                        self.user_to_tweet[posted_by][last_idx - 1][1],
                        last_idx - 1,
                        posted_by,
                    ),
                )
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follower_to_followee[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId not in self.follower_to_followee[followerId]:
            return
        self.follower_to_followee[followerId].remove(followeeId)
