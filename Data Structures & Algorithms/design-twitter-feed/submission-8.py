class Twitter:

    def __init__(self):
        self.tweet_no=0
        self.following=defaultdict(set)
        self.user_to_tweet=defaultdict(list)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweet_no+=1
        self.user_to_tweet[userId].append((self.tweet_no,tweetId))
        while len(self.user_to_tweet[userId])>10:
            self.user_to_tweet[userId].pop(0)

    def getNewsFeed(self, userId: int) -> List[int]:
        min_heap=[]
        self.following[userId].add(userId)
        for user in self.following[userId]:
            if user in self.user_to_tweet:
                last_idx=len(self.user_to_tweet[user])-1
                #tweet_no,tweet_id,user,idx
                heapq.heappush(min_heap,(self.user_to_tweet[user][last_idx][0],self.user_to_tweet[user][last_idx][1],user,last_idx))
                while len(min_heap)>10:
                    heapq.heappop(min_heap)
        max_heap=[]
        while min_heap:
            tweet_no,tweet_id,user,idx=heapq.heappop(min_heap)
            heapq.heappush(max_heap,(-tweet_no,tweet_id,user,idx))
        res=[]
        while max_heap and len(res)<10:
            tweet_no,tweet_id,user,idx=heapq.heappop(max_heap)
            res.append(tweet_id)
            if idx>0:
                heapq.heappush(max_heap,(-self.user_to_tweet[user][idx-1][0],self.user_to_tweet[user][idx-1][1],user,idx-1))
        return res


    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.following[followerId]:
            self.following[followerId].remove(followeeId)
